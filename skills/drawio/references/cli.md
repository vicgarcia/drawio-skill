# draw.io CLI

`scripts/render.py` covers the usual case: validate, then PNG with a 20px border and `--normalize`. For anything else, call `scripts/drawio.py` with the flags below. It finds the binary on macOS, Linux, and Windows, and uses `xvfb-run` on a Linux machine with no display. Tested with draw.io desktop 31.7.0.

## render.py

```bash
python3 scripts/render.py FILE.drawio                # FILE.png (or FILE-N.png per page)
python3 scripts/render.py FILE.drawio -s 2           # 2x scale, for docs and slides
python3 scripts/render.py FILE.drawio -f svg         # SVG
python3 scripts/render.py FILE.drawio -f pdf         # PDF, all pages in one file
python3 scripts/render.py FILE.drawio -p 2 -o p2.png # one page
python3 scripts/render.py FILE.drawio --dark         # dark theme
```

## Direct export

```bash
python3 scripts/drawio.py -x -f png -o out.png in.drawio                  # PNG
python3 scripts/drawio.py -x -f png -e -o out.png in.drawio               # PNG with the diagram embedded: reopens in draw.io
python3 scripts/drawio.py -x -f svg -e -o out.svg in.drawio               # editable SVG, good for READMEs
python3 scripts/drawio.py -x -f png -t -o out.png in.drawio               # transparent background
python3 scripts/drawio.py -x -f pdf -a -o out.pdf in.drawio               # every page in one PDF
python3 scripts/drawio.py -x -f xml -u -o plain.drawio compressed.drawio  # decompress
```

| Flag | Meaning |
|---|---|
| `-x`, `--export` | export mode |
| `-f`, `--format` | `png`, `svg`, `pdf`, `jpg`, `xml`, `html` |
| `-o`, `--output` | output path |
| `-s`, `--scale` | scale factor |
| `-b`, `--border` | padding in px (default 0) |
| `-p`, `--page-index` | page, **1-based** (`0` is an error in current versions) |
| `-a`, `--all-pages` | all pages; **PDF and HTML only**. PNG still exports only page 1, so loop over `-p` instead (render.py does). |
| `-e`, `--embed-diagram` | embed the source in PNG, SVG, or PDF so it can be reopened and edited |
| `-t`, `--transparent` | transparent background (PNG) |
| `-u`, `--uncompressed` | uncompressed XML output |
| `--width` / `--height` | fit to a pixel size |
| `--size page` | export the whole page instead of cropping to the content |
| `--theme` | `light`, `dark`, `auto` |
| `--layout <preset or JSON>` | run an auto-layout first (see layout.md) |
| `--normalize` | repair on load: give geometry to edges missing it, file edges at the right parent, grow containers that clip their children. It never moves nodes. |
| `-k`, `--check` | do not overwrite existing output |
| `--timeout <s>` | give up on a slow export |

`--normalize` fixes the **export**. The source file changes only when you export to `xml`. Treat it as a safety net: validate.py still reports the underlying mistakes, so fix them in the source.

## For docs and repos

- **Markdown README:** export an SVG with `-e`. It renders on GitHub and reopens in draw.io for editing, so the image is the source. Name it `diagram.drawio.svg`.
- **Slides and docs:** PNG at `-s 2`.
- **Committing:** commit the `.drawio` (plain XML diffs reasonably well) next to its render.
