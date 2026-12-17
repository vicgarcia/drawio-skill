#!/usr/bin/env python3
"""Validate a .drawio file, then export it so it can be looked at.

  render.py FILE.drawio [-o OUT] [-f png|svg|pdf] [-s SCALE] [-p PAGE] [--dark]

Defaults: PNG at scale 1 next to the input, 20px border, --normalize.
A multi-page file renders every page (FILE-1.png, FILE-2.png, ...)
unless -p picks one. Prints each output path.
"""
import argparse
import os
import sys

sys.dont_write_bytecode = True  # keep __pycache__ out of the skill directory
import drawio  # noqa: E402
import validate  # noqa: E402


def export(args, out, page=None, all_pages=False):
    """Export one page (or all pages, for PDF) to out. Prints out on success."""
    cmd = ["-x", "-f", args.f, "-s", args.s, "-b", "20", "--normalize", "--theme", "dark" if args.dark else "light"]
    if args.f == "pdf":
        cmd.append("--crop")
    cmd += ["-a"] if all_pages else ["-p", str(page)]
    if os.path.exists(out):
        os.remove(out)
    result = drawio.run(cmd + ["-o", out, args.file], capture_output=True, encoding="utf-8", errors="replace")
    if result.returncode != 0 or not os.path.exists(out):
        what = "all pages" if all_pages else "page %s" % page
        print("render.py: export failed for %s:" % what, file=sys.stderr)
        print((result.stderr or result.stdout or "draw.io wrote no file").strip(), file=sys.stderr)
        return False
    print(out)
    return True


def main(argv):
    p = argparse.ArgumentParser(prog="render.py", description="Validate a .drawio file, then export it.")
    p.add_argument("file")
    p.add_argument("-o", help="output path")
    p.add_argument("-f", default="png", choices=["png", "svg", "pdf"], help="format (default png)")
    p.add_argument("-s", default="1", help="scale (default 1)")
    p.add_argument("-p", type=int, help="export only this page")
    p.add_argument("--dark", action="store_true", help="dark theme")
    args = p.parse_args(argv)

    if not os.path.isfile(args.file):
        print("render.py: no such file: %s" % args.file, file=sys.stderr)
        return 2
    ok, pages = validate.report(args.file)
    sys.stdout.flush()
    if not ok:
        return 1

    base = args.file[:-len(".drawio")] if args.file.endswith(".drawio") else args.file
    if args.p:
        return 0 if export(args, args.o or "%s-%d.%s" % (base, args.p, args.f), page=args.p) else 1
    if args.f == "pdf" and pages > 1:
        return 0 if export(args, args.o or base + ".pdf", all_pages=True) else 1
    if pages <= 1:
        return 0 if export(args, args.o or "%s.%s" % (base, args.f), page=1) else 1
    if args.o:
        base = os.path.splitext(args.o)[0]
    for n in range(1, pages + 1):
        if not export(args, "%s-%d.%s" % (base, n, args.f), page=n):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
