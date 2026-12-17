#!/usr/bin/env python3
"""Check .drawio files for mistakes that draw.io accepts without complaint
but renders wrong: duplicate ids, edges with no geometry, dangling
source/target/parent references, compressed pages.

  validate.py FILE.drawio...

Exit 0: no errors (warnings may print). 1: errors. 2: usage.
"""
import sys
import xml.etree.ElementTree as ET
from collections import Counter


def parse(path):
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    return ET.parse(path, parser).getroot()


def pages(root):
    """[(where, mxGraphModel or None if compressed)], or None for a root that is not a diagram."""
    if root.tag == "mxfile":
        out = []
        for i, diagram in enumerate(root.findall("diagram"), 1):
            name = diagram.get("name")
            out.append(("page %d%s" % (i, " (%s)" % name if name else ""), diagram.find("mxGraphModel")))
        return out
    if root.tag == "mxGraphModel":
        return [("diagram", root)]
    return None


def cells(model):
    """[(id, mxCell)] for one page. <object> and <UserObject> wrap an mxCell and hold its id."""
    root = model.find("root")
    if root is None:
        return []
    out = []
    for child in root:
        if child.tag == "mxCell":
            out.append((child.get("id"), child))
        elif isinstance(child.tag, str):
            inner = child.find("mxCell")
            if inner is not None:
                out.append((child.get("id"), inner))
    return out


def check(path):
    """(errors, warnings, page count, vertex count, edge count) for one file."""
    try:
        root = parse(path)
    except FileNotFoundError:
        return ["no such file"], [], 0, 0, 0
    except ET.ParseError as e:
        return ["not well-formed XML: %s" % e], [], 0, 0, 0
    found = pages(root)
    if found is None:
        return ["root element is <%s>, expected <mxfile> or <mxGraphModel>" % root.tag], [], 0, 0, 0

    errors, warnings = [], []
    compressed = sum(1 for _, model in found if model is None)
    if compressed:
        errors.append("%d page(s) are compressed; decompress first: drawio.py -x -f xml -u -o OUT.drawio %s"
                      % (compressed, path))

    vertices = edges = 0
    for where, model in found:
        if model is None:
            continue
        page = cells(model)
        ids = [cid for cid, _ in page if cid is not None]
        known = set(ids)
        is_edge = lambda c: c.get("edge") == "1"
        is_vertex = lambda c: c.get("vertex") == "1"
        listed = lambda items: " ".join(str(i) for i in items)

        dups = sorted(i for i, n in Counter(ids).items() if n > 1)
        if dups:
            errors.append("%s: duplicate ids: %s" % (where, listed(dups)))
        roots = sum(1 for _, c in page if c.get("parent") is None)
        if roots != 1:
            errors.append('%s: needs exactly one root cell with no parent (id="0"), found %d' % (where, roots))
        both = [cid for cid, c in page if is_edge(c) and is_vertex(c)]
        if both:
            errors.append("%s: cells marked both vertex and edge: %s" % (where, listed(both)))
        bare = [cid for cid, c in page if is_edge(c) and c.find("mxGeometry") is None]
        if bare:
            errors.append('%s: edges with no <mxGeometry relative="1" as="geometry"/> render invisible: %s'
                          % (where, listed(bare)))
        nogeo = [cid for cid, c in page if is_vertex(c) and c.find("mxGeometry") is None]
        if nogeo:
            errors.append("%s: vertices with no <mxGeometry>: %s" % (where, listed(nogeo)))
        for attr in ("source", "target", "parent"):
            missing = sorted({c.get(attr) for _, c in page if c.get(attr) is not None} - known)
            if missing:
                errors.append("%s: %s refers to ids that do not exist: %s" % (where, attr, listed(missing)))
        loose = [cid for cid, c in page if is_edge(c) and (c.get("source") is None or c.get("target") is None)
                 and c.find("mxGeometry") is not None and c.find("mxGeometry/mxPoint") is None]
        if loose:
            warnings.append("%s: edges missing source or target and with no end points: %s" % (where, listed(loose)))

        vertices += sum(1 for _, c in page if is_vertex(c))
        edges += sum(1 for _, c in page if is_edge(c))

    comments = sum(1 for e in root.iter() if e.tag is ET.Comment)
    if comments:
        warnings.append("%d XML comment(s); draw.io drops them on save" % comments)
    return errors, warnings, len(found), vertices, edges


def report(path):
    """Print the result for one file; return (ok, page count)."""
    errors, warnings, pages_, vertices, edges = check(path)
    for e in errors:
        print("%s: error: %s" % (path, e))
    for w in warnings:
        print("%s: warning: %s" % (path, w))
    if not errors:
        note = ", %d warning(s)" % len(warnings) if warnings else ""
        print("%s: ok (%d page(s), %d vertices, %d edges%s)" % (path, pages_, vertices, edges, note))
    return not errors, pages_


def main(argv):
    if not argv:
        print("usage: validate.py FILE.drawio...", file=sys.stderr)
        return 2
    results = [report(path)[0] for path in argv]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
