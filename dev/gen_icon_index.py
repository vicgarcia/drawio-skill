# Write references/icon-index.txt: every icon draw.io desktop ships, one per line.
#   python3 dev/gen_icon_index.py /Applications/draw.io.app/Contents/Resources/app.asar skills/drawio/references/icon-index.txt
# Stencils are read from js/stencils.min.js (base64, raw deflate, URL-encoded XML);
# image icons are the SVG and PNG files under img/lib/.
import base64
import json
import re
import struct
import sys
import urllib.parse
import zlib


def read_asar(path):
    f = open(path, "rb")
    _, header_size, _, json_size = struct.unpack("<IIII", f.read(16))
    header = json.loads(f.read(json_size))
    base = 8 + header_size

    def walk(node, prefix=""):
        for name, child in node.get("files", {}).items():
            p = prefix + "/" + name
            if "files" in child:
                yield from walk(child, p)
            elif "unpacked" not in child:
                yield p, child

    files = dict(walk(header))

    def read(p):
        f.seek(base + int(files[p]["offset"]))
        return f.read(files[p]["size"])

    return files, read


def main(asar, out):
    files, read = read_asar(asar)
    webapp = "/drawio/src/main/webapp/"
    version = json.loads(read("/package.json"))["version"]

    stencils = set()
    js = read(webapp + "js/stencils.min.js").decode()
    for _, data in re.findall(r"f\['([^']+)'\] = '([^']*)'", js):
        xml = urllib.parse.unquote(zlib.decompress(base64.b64decode(data), -15).decode("utf-8", "replace"))
        for lib, body in re.findall(r'<shapes name="([^"]+)"(.*?)</shapes>', xml, re.S):
            for name in re.findall(r'<shape [^>]*name="([^"]+)"', body):
                stencils.add("%s.%s" % (lib.lower(), name.lower().replace(" ", "_")))

    images = sorted(p[len(webapp):] for p in files
                    if p.startswith(webapp + "img/lib/") and p.lower().endswith((".svg", ".png")))

    with open(out, "w") as f:
        f.write("# Every icon in draw.io desktop %s: %d stencils, then %d images.\n" % (version, len(stencils), len(images)))
        f.write("# Search it, do not read it whole: grep -i 'lambda' references/icon-index.txt\n")
        f.write("# A stencil line is used as shape=LINE; an image line as image;image=LINE; (see icon-catalog.md).\n")
        for name in sorted(stencils):
            f.write(name + "\n")
        for path in images:
            f.write(path + "\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
