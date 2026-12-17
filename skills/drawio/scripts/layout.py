#!/usr/bin/env python3
"""Let draw.io place the nodes and route the edges, saving a new .drawio file.

  layout.py FILE.drawio PRESET [-o OUT.drawio]

PRESET: verticalFlow, horizontalFlow, verticalTree, horizontalTree,
radialTree, organic, or a layout JSON array such as
'[{"layout":"elkLayered","config":{"elk.direction":"RIGHT"}}]'.
Default output: FILE.layout.drawio (the input is never overwritten).
"""
import argparse
import os
import sys
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True  # keep __pycache__ out of the skill directory
import drawio  # noqa: E402


def strip_label_offsets(path):
    """The layout gives edge labels offsets computed before the nodes moved, which
    piles every label in a corner. Drop the offsets so labels sit on their edges."""
    tree = ET.parse(path)
    for cell in tree.getroot().iter("mxCell"):
        geometry = cell.find("mxGeometry")
        if cell.get("edge") != "1" or geometry is None:
            continue
        for point in geometry.findall("mxPoint"):
            if point.get("as") == "offset":
                geometry.remove(point)
    tree.write(path, encoding="unicode")


def main(argv):
    p = argparse.ArgumentParser(prog="layout.py", description="Let draw.io lay out a .drawio file.")
    p.add_argument("file")
    p.add_argument("preset")
    p.add_argument("-o", help="output path (default FILE.layout.drawio)")
    args = p.parse_args(argv)

    if not os.path.isfile(args.file):
        print("layout.py: no such file: %s" % args.file, file=sys.stderr)
        return 2
    base = args.file[:-len(".drawio")] if args.file.endswith(".drawio") else args.file
    out = args.o or base + ".layout.drawio"
    if os.path.abspath(out) == os.path.abspath(args.file):
        print("layout.py: write to a new file, then replace the original once checked", file=sys.stderr)
        return 2

    result = drawio.run(["-x", "-f", "xml", "-u", "--normalize", "--layout", args.preset, "-o", out, args.file],
                        capture_output=True, encoding="utf-8", errors="replace")
    if result.returncode != 0 or not os.path.exists(out):
        print("layout.py: layout failed:", file=sys.stderr)
        print((result.stderr or result.stdout or "draw.io wrote no file").strip(), file=sys.stderr)
        return 1
    strip_label_offsets(out)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
