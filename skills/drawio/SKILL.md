---
name: drawio
description: Create, edit, and render draw.io diagrams (.drawio) for software and infrastructure work — system, service and cloud architecture with service icons (AWS, Azure, GCP, Kubernetes and every other draw.io icon library), C4 models, cloud deployments in the vendor's look, Kubernetes, networks and VPCs, data pipelines, CI/CD pipelines, swimlane processes, timelines and roadmaps, layered tech stacks, sequence diagrams, ER diagrams and database schemas, state machines, and flowcharts. Writes the XML directly, then renders it to PNG with the draw.io CLI to check the result. Use whenever the user asks for a diagram, chart of a system, or a .drawio file, or to export one to PNG, SVG, or PDF.
compatibility: Requires draw.io desktop (its CLI renders and checks every diagram) and Python 3.8+ (standard library only). Linux without a display needs xvfb.
allowed-tools: Bash(python3 *skills/drawio/scripts/*)
---

# draw.io diagrams

Write `.drawio` XML by hand, render it with the draw.io CLI, look at the PNG, and fix what you see. A diagram is not done until you have viewed its render.

All paths below are relative to this skill's directory. Run the scripts by their full path. They are Python with no dependencies: run them with `python3`, or on Windows with `python` or `py` when `python3` is not found.

## Before the first diagram

Run `python3 scripts/check.py` once per session. If it reports draw.io missing, stop and give the user the install command for their platform from `references/install.md`. Do not hand over an unrendered diagram as finished.

## Workflow

1. **Pick the format** and read its reference. Each format has templates in `templates/`: finished, tested diagrams to look at, not to copy. Open the closest one when you need to see how the reference's rules fit together (spacing, label positions, a tricky shape), then build your own diagram from the user's system. Never start from a template and rename its boxes: its layout fits its own example, and its invented names leak into yours.

   | Format | The user wants | Read | Templates |
   |---|---|---|---|
   | Architecture: house boxes with service icons | system, service and cloud architecture, C4 | `references/architecture.md`, `references/icon-catalog.md` | `system-architecture`, `architecture-aws`, `architecture-patterns`, `c4-model` |
   | Flow: boxes, arrows, zones | CI/CD, data pipelines, networks and VPCs, Kubernetes, flowcharts, state machines, anything else with nodes and edges | `references/flow.md`, then the recipe for the kind | `ci-cd-pipeline`, `data-pipeline`, `network-vpc`, `kubernetes`, `state-machine` |
   | Swimlanes: steps in one lane per actor | a process across teams, roles or systems: who does each step, and the handoffs | `references/swimlanes.md` | `swimlanes` |
   | Sequence: lifelines over time | a request or protocol exchange between participants | `references/sequence.md` | `sequence-place-order` |
   | Tables: entities with rows | ER diagrams, database schemas, class diagrams | `references/tables.md` | `erd-orders` |
   | Deployment: provider icons in nested cloud groups | where an AWS, Azure or GCP system runs, in the provider's own look | `references/deployment.md`, then the provider's page: `references/cloud-aws.md`, `cloud-azure.md` or `cloud-gcp.md` | `aws-deployment`, `azure-deployment`, `gcp-deployment` |
   | Timeline: bars on a date grid | a roadmap, migration or launch plan, release history | `references/timeline.md` | `timeline` |
   | Layer stack: bands of tiles | a platform or tech stack, application layers, a capability map | `references/layers.md` | `layer-stack` |

   **Architecture or deployment?** Architecture is the default for any request about a system's architecture, on a cloud or not, with icons or not: it shows what talks to what. Use deployment only when the user asks for the provider's own look ("an AWS diagram", "in the AWS style") or for the network layout itself (regions, availability zones, subnets).

   When no recipe matches, use the flow format as it stands: roles from `style.md`, one main direction, zones for what belongs together.

   Always read `references/style.md` (the house style) and `references/layout.md` (spacing, routing, labels). Read `references/format.md` when you need a shape, connector, or container you have not used yet.

2. **Plan before writing.** For a real system, read its docs, compose files, and code first, and use its real names. List the nodes with their role (person, frontend, service, store, queue, external), give each a descriptive id (`orders-api`, `orders-db`), and place them on the grid from `layout.md`. List edges as `source → target : label`. Mark the edges that need explicit exit/entry sides: fan-outs, two edges leaving the same side of a node, edges between nodes in the same row or column, and edges that would pass an icon's label. When a system needs more than one view (containers and a sequence, a deployment and a lifecycle), make them pages of one file.

3. **Write the file** with a descriptive name (`checkout-sequence.drawio`). Use uncompressed XML and never Base64.

4. **Render and look:**
   ```bash
   python3 scripts/render.py diagram.drawio -s 1.5
   ```
   This validates the XML (duplicate ids, edges without geometry, dangling references) and writes `diagram.png`, or `diagram-N.png` for each page of a multi-page file. Open the PNG and check for:
   - labels sitting on lines, borders, or other labels
   - edges crossing nodes, or two edges sharing a trunk so their labels pile up
   - plain squares, empty spots, or broken images where an icon should be (a wrong icon name)
   - cramped gaps: labeled edges need about 100px between nodes
   - text overflowing its shape

   Fix, re-render, and look again. Two or three passes is normal.

5. **Report** what you drew and the file paths of the `.drawio` and the render. Delete the PNG only if the user wants just the `.drawio`.

## Rules that break diagrams silently

- Keep the two structural cells: `<mxCell id="0"/>` and `<mxCell id="1" parent="0"/>`. Every other cell has a parent.
- Every edge has a `<mxGeometry relative="1" as="geometry"/>` child. A self-closing edge renders invisible.
- Ids are unique within a page. `source`, `target`, and `parent` must name ids that exist.
- Children of containers use coordinates relative to the container.
- Escape HTML in `value`: `&lt;b&gt;` for `<b>`, `&amp;` for `&`, `&quot;` for quotes. A literal `<` meant to show as text in an HTML label is escaped twice (`&amp;lt;`), or it vanishes as a tag.
- Icon and shape names are not checked. A wrong name renders as a plain box. Take every icon name from `references/icon-index.txt` (search it with grep; it lists every icon draw.io ships), and use no icon rather than a guessed one.
- Leave XML comments out. draw.io drops them on save, so they only waste tokens.

## Other tools

- `python3 scripts/validate.py FILE...`: the checks render.py runs, without exporting.
- `python3 scripts/layout.py FILE PRESET`: draw.io places the nodes and routes the edges, and writes `FILE.layout.drawio`. Good for flowcharts and trees where exact placement does not matter. See `references/layout.md`.
- `python3 scripts/drawio.py ARGS`: the draw.io CLI, found wherever it is installed. Use it for exports render.py does not cover (SVG with an embedded diagram, transparent PNG, and so on). Flags are in `references/cli.md`.

## Editing an existing file

1. Validate it first. A page saved compressed by the editor must be decompressed before editing: `python3 scripts/drawio.py -x -f xml -u -o plain.drawio original.drawio`. Never replace a file you cannot read with a new diagram.
2. Render it before changing anything, so you know what it looks like.
3. Keep existing ids and positions. Add nodes on the file's own grid and spacing, and remove a node's edges along with the node.
4. Render again and compare against the first render.
