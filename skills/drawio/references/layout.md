# Layout, spacing, and routing

Most broken diagrams are layout problems that only show up in the render. These rules come from rendering real diagrams and fixing what went wrong.

## Grid

Place nodes on a grid and write coordinates straight into the XML. Do not narrate the arithmetic.

- **Column 0** (`x=20`) holds people and externals that call in, outside any boundary.
- **Columns** are 260px apart for nodes up to 200px wide, leaving 60px gaps; widen a gap to fit its edge label (Spacing). With a 200px column 0: `x = 20, 280, 540, 800, …`.
- **A boundary's left wall** sits between column 0 and the first column inside it, with room on its outer side for the incoming edge's label: the label's width plus 20px. Its first column starts 40px inside the wall. A pill at x=20–170 and a wall at x=220 fit `HTTPS`; `HTTP · WebSocket :8081` needs the wall at about 330, or the pill moved left (negative coordinates are fine).
- **Rows:** `y = 40 + row × 120` for 60–70px-tall nodes. Under a boundary with a two-line title, the first row starts 80px below the boundary's top.
- Center nodes of different heights on the row's centerline. A 90px cylinder next to a 70px service sits 10px higher.
- Bare icons with labels below them (the deployment format) need more room: columns 220px apart, rows 150px.

## Spacing

| Gap between nodes | Use |
|---|---|
| label width + 40px, at least 100px | any edge with a label: the label needs room on its own. At fontSize 10 a label is about 6px per character, so `SQL INSERT / UPDATE` (19 characters) needs about 155px |
| 60–80px | unlabeled edges, crow's-foot ER edges |
| 40px | siblings with no edge between them |
| 20px | container wall to child |

A 60px gap with a label like `JSON/HTTPS` crushes the label against both nodes. Widen the gap instead of shrinking the font.

## Flow direction

- **Left to right:** request flow through a system (client → edge → services → data). Best for architecture.
- **Top to bottom:** steps over time, hierarchies, layered stacks (public → app → data subnets).

Pick one direction per diagram and keep it.

## Edge routing

Use `edgeStyle=orthogonalEdgeStyle;rounded=1;` for architecture, flowcharts, and cloud diagrams. The router picks sides on its own, which is right for most edges. Set the sides yourself in three cases:

**1. Several edges leave the same side of a node.** They share a trunk, and their labels land on the same spot at the fork. Give each its own exit point:

```
exitX=1;exitY=0.3;exitDx=0;exitDy=0;   (upper edge)
exitX=1;exitY=0.7;exitDx=0;exitDy=0;   (lower edge)
```

**Fan-out and fan-in.** When one node feeds several stacked nodes (a trigger starting parallel jobs) or several feed one (jobs joining into a build), fix **both** ends: `exitX=1;exitY=0.5;` on the source and `entryX=0;entryY=0.5;` on each target. Without fixed entries, the router enters the outer nodes from the top and bottom and runs through the middle one. Leave at least 24px between the stacked nodes. Fanned-out edges share a trunk until they split, so put their labels near the targets (`x=0.6` on the geometry) and leave 140px or more between source and targets.

**An edge that skips a column** (column 1 to column 3) is routed through the middle column's nodes unless told otherwise. Add a waypoint in the empty corridor just right of the source, so the edge turns there and runs along the gap.

**Two callers with the same targets** (a frontend and a checkout service both calling cart, currency and shipping) merge into shared trunks, and the reader cannot tell who calls what. Give each caller its own entry point on the targets (one at `entryY=0.3`, the other at `entryY=0.7`), or, past about four shared targets, draw each caller's calls on its own page.

**2. The default side runs into something:** a label, another node, or a busy area. Pick the side that has clear space:

| Side | exit | entry |
|---|---|---|
| right | `exitX=1;exitY=0.5;` | `entryX=1;entryY=0.5;` |
| left | `exitX=0;exitY=0.5;` | `entryX=0;entryY=0.5;` |
| bottom | `exitX=0.5;exitY=1;` | `entryX=0.5;entryY=1;` |
| top | `exitX=0.5;exitY=0;` | `entryX=0.5;entryY=0;` |

Always add `exitDx=0;exitDy=0;` and `entryDx=0;entryDy=0;` alongside them.

Bottom-to-bottom (`exitY=1` and `entryY=1`) routes an edge underneath two nodes in the same row. Use it for links between peers such as primary → standby replication.

**3. Two nodes in the same row or column connect around a third one between them.** Route around the middle node with waypoints, in the edge parent's coordinates (canvas coordinates when `parent="1"`):

```xml
<mxGeometry relative="1" as="geometry">
  <Array as="points">
    <mxPoint x="120" y="400" />
    <mxPoint x="120" y="520" />
  </Array>
</mxGeometry>
```

**Rotated shapes:** on a shape with `direction=south` (the lying-down queue cylinder), `exitX/Y` and `entryX/Y` are read in the shape's **unrotated** frame. Translate the side you want:

| Side you see | Write |
|---|---|
| left | `X=0.5;Y=1` |
| right | `X=0.5;Y=0` |
| top, at fraction f from the left | `X=0;Y=1-f` |
| bottom, at fraction f from the left | `X=1;Y=1-f` |

So an edge entering the queue's left side uses `entryX=0.5;entryY=1;`, and one leaving its top near the right end uses `exitX=0;exitY=0.3;`. `templates/data-pipeline.drawio` uses all of these. Check the render: an edge on the wrong side means the translation is off.

**Perimeter routes:** an edge that must reach a far corner without crossing the middle of the diagram, such as a browser loading media straight from a bucket on the other side, can run around the outside with waypoints: up from the source, along the top, and down to the target's far side. It's long but crossing-free, and its label sits on the long empty segment.

**Paired edges** between the same two nodes in opposite directions (retry loops, cancel and resume) need separate exit and entry points (`0.3` and `0.7`). Push their labels apart with an offset point inside the geometry, sideways for vertical edges and up or down for horizontal ones:

```xml
<mxGeometry relative="1" as="geometry">
  <mxPoint x="-60" y="0" as="offset" />
</mxGeometry>
```

**When a crossing cannot be avoided,** for example an edge that has to cross a line splitting the diagram, keep the crossing at a right angle and move both labels away from it (`x` on the geometry, see Labels). One clean crossing is better than a long detour.

Routing corridors: leave an empty column or row between groups and the router uses it for cross-group edges. The gap between two availability zones is a natural one.

## Labels

- An edge label sits at the middle of the edge's path by default. Move it along the edge with `x` on the geometry, from `-1` (source end) to `1` (target end): `<mxGeometry x="-0.4" relative="1" as="geometry" />`. Do this when the middle lands on a boundary line, a junction, or another label.
- When two edges merge into the same entry point, label only one of them.
- Icon labels go on the side **no edge touches**. With edges entering from the top and leaving from the bottom, put the label on the right (`labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;`). When edges attach left and right, put it below (`verticalLabelPosition=bottom;verticalAlign=top;align=center;`).
- Keep edge labels short: protocol or verb (`SQL`, `publish OrderPlaced`). Put explanations in a note shape, not on an edge.

## Fitting zones

A zone wraps **its own** contents with about 40px of padding. Two stacked zones do not need to line up: a CD zone that starts halfway across, under the artifact that feeds it, is better than one stretched to match the CI zone above with half of it empty. Leave a 60px gap between zones that an edge crosses, so the edge's label can sit in the gap rather than on a border. Side-by-side zones whose edges carry labels longer than a word (`8080 · sg-app`) need 120px.

Coordinates may be negative. When a node needs more room on the left, move it to `x="-60"` rather than shifting everything else. Exports crop to the content.

## Containers vs zones

**Zone (the default for boundaries):** a plain rectangle declared **before** the nodes it covers, with `parent="1"`. The nodes are siblings that happen to sit inside it, so everything uses canvas coordinates and edges cross the boundary freely. XML order is z-order, so declaring the zone first keeps it behind.

**Container:** a cell the nodes are children of (`parent="zone-id"`), with child coordinates relative to it. Use containers when the nesting is the point of the diagram (VPC → AZ → subnet in `deployment.md`), or when the group should move as one unit in the editor. Edges between children of different containers still go at `parent="1"`.

**Swimlane:** a band with a header (`swimlane;startSize=30;`). Use for lanes by actor or phase, stacked at the same x with increasing y. Keep the steps at `parent="1"` over the lanes rather than inside them, so edges between lanes route cleanly (`swimlanes.md`).

## Letting draw.io lay it out

When placement does not matter (flowcharts, trees, dependency graphs), write every vertex at `x="0" y="0"` with its real width and height, add the edges, and run:

```bash
python3 scripts/layout.py flow.drawio verticalFlow
```

This writes `flow.layout.drawio` with nodes placed and edges routed. Render it, check it, then replace the original with it.

| Preset | Result |
|---|---|
| `verticalFlow` / `horizontalFlow` | layered, top-down or left-right; branches sit side by side |
| `verticalTree` / `horizontalTree` | compact trees |
| `radialTree` | nodes spread around the root |
| `organic` | force-directed, irregular |
| `'[{"layout":"elkLayered","config":{"elk.direction":"RIGHT"}}]'` | ELK layered, left to right; tidy for dependency graphs |

Tested on small flat graphs, including the ELK example. Containers and zones are not handled reliably, so lay those out by hand.
