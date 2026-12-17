# drawio-skill

An agent skill for software and infrastructure diagrams in [draw.io](https://www.drawio.com). The agent writes `.drawio` XML, renders it with the draw.io CLI, looks at the PNG, and fixes what it sees before handing the diagram over. Works the same in [Claude Code](https://claude.com/claude-code) and [pi](https://pi.dev).

| System architecture | Sequence |
|---|---|
| ![System architecture](examples/system-architecture.png) | ![Sequence diagram](examples/sequence-place-order.png) |
| **ER diagram** | **AWS deployment** |
| ![ER diagram](examples/erd-orders.png) | ![AWS deployment](examples/aws-deployment.png) |
| **CI/CD pipeline** | **State machine** |
| ![CI/CD pipeline](examples/ci-cd-pipeline.png) | ![State machine](examples/state-machine.png) |
| **Network / VPC** | **Kubernetes** |
| ![Network diagram](examples/network-vpc.png) | ![Kubernetes diagram](examples/kubernetes.png) |
| **Data pipeline** | **C4 system context** |
| ![Data pipeline](examples/data-pipeline.png) | ![C4 system context](examples/c4-model-1.png) |
| **C4 containers** | **C4 components** |
| ![C4 containers](examples/c4-model-2.png) | ![C4 components](examples/c4-model-3.png) |
| **Swimlanes** | **Timeline** |
| ![Swimlanes](examples/swimlanes.png) | ![Timeline](examples/timeline.png) |
| **Layer stack** | |
| ![Layer stack](examples/layer-stack.png) | |

## What's in it

- **A house style** for engineering diagrams. Color means role (person, frontend, service, data store, queue, external, failure, network device, config) in a crisp tinted palette, people are pills rather than stick figures, every node has a name plus a technology line, and sync and async edges look different.
- **Six formats**, each with its own reference loaded only when needed: flow (boxes, arrows and zones, with recipes for architecture and C4, CI/CD, data pipelines, networks, Kubernetes, flowcharts, swimlanes and state machines), sequence, tables (ER diagrams), vendor icons (AWS, Azure, GCP, plus verified Kubernetes icons), timelines, and layer stacks. Shared style, layout, format and CLI references sit alongside.
- **Templates** for each type, tested by rendering, which the agent copies instead of starting from an empty file.
- **Scripts** (Python 3.8+, standard library only, so they run the same on macOS, Linux and Windows):
  - `render.py`: validate, then export a PNG/SVG/PDF to look at
  - `validate.py`: find the mistakes draw.io accepts silently (edges with no geometry, duplicate ids, dangling references, compressed pages)
  - `layout.py`: let draw.io place the nodes
  - `check.py`: confirm the tools are installed
  - `drawio.py`: find the draw.io binary on macOS, Linux, or Windows

## Requirements

- [draw.io desktop](https://github.com/jgraph/drawio-desktop/releases/latest) (`brew install --cask drawio`, `winget install JGraph.Draw`, or see [install.md](skills/drawio/references/install.md))
- Python 3.8 or later
- On Linux with no display: `xvfb`

## Install

```bash
git clone https://github.com/vicgarcia/drawio-skill.git
cd drawio-skill
./install.sh all      # or: ./install.sh claude, ./install.sh pi
```

On Windows, run it from Git Bash. This copies `skills/drawio` to `~/.claude/skills/drawio` and/or `~/.pi/agent/skills/drawio`, replacing any existing copy, then checks for draw.io. `CLAUDE_CONFIG_DIR` and `PI_CODING_AGENT_DIR` override the targets. To update, `git pull` and run it again.

## Use

Ask for a diagram: "draw the architecture of this repo", "sequence diagram for the login flow", "ERD from schema.sql", "AWS diagram for this Terraform". The agent picks the reference and template for the type, writes the file, and renders it next to the `.drawio`.

You can also run the scripts yourself:

```bash
python3 skills/drawio/scripts/render.py diagram.drawio -s 2      # diagram.png at 2x
python3 skills/drawio/scripts/validate.py *.drawio
```
