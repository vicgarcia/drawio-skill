# drawio-skill

An agent skill for draw.io diagrams, installed by copying `skills/drawio/` into Claude Code's or pi's skills directory (`install.sh`). There is no plugin or package manifest. The same files must work unchanged in both harnesses.

## Layout

```
skills/drawio/
├── SKILL.md          # short: workflow, silent-failure rules, index of references
├── references/       # loaded on demand: one per format (architecture, flow, swimlanes, sequence, tables, deployment, timeline, layers), the provider pages used by deployment and architecture (cloud-aws, cloud-azure, cloud-gcp), plus style, layout, format, cli, install, and the icon catalogue (icon-catalog.md, icon-index.txt)
├── templates/        # one tested .drawio per diagram type
└── scripts/          # python 3.8+, standard library only: drawio.py, check.py, validate.py, render.py, layout.py
examples/             # the README gallery: one render per format
dev/                  # python generators for the templates (not installed)
install.sh            # all | claude | pi
```

## Rules

- **Portability.** Write paths in SKILL.md and the references relative to the skill directory, never `${CLAUDE_SKILL_DIR}`: pi does not substitute it. Frontmatter fields Claude Code knows and pi ignores (`allowed-tools`) are fine. Keep `description` under 1024 characters.
- **Context.** SKILL.md stays short and routes to references. References are organized by visual format, not by technology: a new kind of diagram in an existing format is a recipe in that format's reference (usually `flow.md`) plus a template, not a new file. A new reference is only for a new format.
- **Everything is tested by rendering.** Add an icon name, shape, or style to a reference only after rendering it and looking at the PNG. Note the draw.io version it was checked on (currently 31.7.0).
- **Generators are the source.** Templates other than `system-architecture.drawio` are written by `dev/gen_*.py` (shared helpers and the palette in `dev/lib.py`). Change the generator and regenerate rather than hand-editing the `.drawio`: `python3 dev/gen_state.py skills/drawio/templates/state-machine.drawio`. Every generator must reproduce its committed file byte for byte.
- **The icon index is generated** from the installed draw.io: `python3 dev/gen_icon_index.py /Applications/draw.io.app/Contents/Resources/app.asar skills/drawio/references/icon-index.txt`. Regenerate it when draw.io is upgraded, and update the version in `icon-catalog.md`. Never hand-edit it: a name in it must exist in draw.io.
- **One example per format.** `examples/` holds the README gallery: one render per format, named for the format, from one template each. After changing one of these templates, re-render its example:
  ```bash
  python3 skills/drawio/scripts/render.py skills/drawio/templates/ci-cd-pipeline.drawio -s 1.5 -o examples/flow.png
  ```
  | Example | Template |
  |---|---|
  | `architecture.png` | `architecture-aws` |
  | `flow.png` | `ci-cd-pipeline` |
  | `swimlanes.png` | `swimlanes` |
  | `sequence.png` | `sequence-place-order` |
  | `tables.png` | `erd-orders` |
  | `deployment.png` | `aws-deployment` |
  | `timeline.png` | `timeline` |
  | `layers.png` | `layer-stack` |
- **Templates validate clean.** Every template must pass `validate.py` with no warnings.
- **Scripts:** Python 3.8+ (macOS ships 3.9), standard library only, so they run unchanged on macOS, Linux and Windows. `drawio.py` finds and runs the draw.io binary; the others import it. Pass paths to draw.io as arguments, never through a shell. `install.sh` stays bash (Git Bash on Windows); `.gitattributes` keeps it LF.
- **Examples are fictional.** Templates and examples use an invented system (orders, payments, Acme). Never put diagrams of the owner's real projects in this repo.

## Checks

```bash
python3 skills/drawio/scripts/check.py
python3 skills/drawio/scripts/validate.py skills/drawio/templates/*.drawio
for f in skills/drawio/templates/*.drawio; do python3 skills/drawio/scripts/render.py "$f" -o /tmp/$(basename "$f" .drawio).png; done
CLAUDE_CONFIG_DIR=/tmp/c PI_CODING_AGENT_DIR=/tmp/p ./install.sh all
```

## Commits

- One logical change per commit. The message is a single line: lowercase, imperative, terse, no trailing period, no body.
- Never credit a coding agent, model, or harness: no `Co-Authored-By`, no "Generated with".
- Don't commit or push unless asked.
