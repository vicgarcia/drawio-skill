# The .drawio format

## File structure

A single-page diagram is a bare `<mxGraphModel>`:

```xml
<mxGraphModel>
  <root>
    <mxCell id="0" />
    <mxCell id="1" parent="0" />
  </root>
</mxGraphModel>
```

`id="0"` is the root and `id="1"` is the default layer. Every other cell has `parent="1"`, or the id of its container.

### Multiple pages

Wrap pages in `<mxfile>`. Each `<diagram>` holds one uncompressed `<mxGraphModel>`. Ids only need to be unique within a page.

```xml
<mxfile>
  <diagram id="context" name="Context">
    <mxGraphModel> ... </mxGraphModel>
  </diagram>
  <diagram id="containers" name="Containers">
    <mxGraphModel> ... </mxGraphModel>
  </diagram>
</mxfile>
```

Use pages to split a large system into levels or areas, rather than cramming everything into one canvas. `scripts/render.py` renders each page to its own PNG.

### Files saved by the editor

The editor may save a `<diagram>` as compressed Base64 text instead of an `<mxGraphModel>`. `scripts/validate.py` reports this. Decompress before editing:

```bash
python3 scripts/drawio.py -x -f xml -u -o plain.drawio original.drawio
```

Cells with custom properties or links are wrapped in `<object>` or `<UserObject>`. The wrapper carries the `id` and `label`, and the `mxCell` inside has no id. Keep that structure when editing:

```xml
<object id="api" label="Orders API" link="https://github.com/acme/orders">
  <mxCell style="rounded=1;whiteSpace=wrap;html=1;" vertex="1" parent="1">
    <mxGeometry x="40" y="40" width="160" height="70" as="geometry" />
  </mxCell>
</object>
```

## Labels

With `html=1` the `value` is HTML stored inside an XML attribute, so it is escaped once for XML: `&lt;b&gt;Orders&lt;/b&gt;` renders **Orders**. Text that should show a literal `<` or `>`, such as `<sha>` or `attempts < 3` in an HTML label, must be escaped twice: `&amp;lt;sha&amp;gt;`. Escaped once, it is read as a tag and disappears.

## Vertices

`vertex="1"` with a geometry child. `html=1` enables HTML labels and `whiteSpace=wrap` wraps text.

```xml
<mxCell id="svc" value="Orders" style="rounded=1;whiteSpace=wrap;html=1;" vertex="1" parent="1">
  <mxGeometry x="40" y="40" width="160" height="70" as="geometry" />
</mxCell>
```

| Shape | Style start | Typical use |
|---|---|---|
| Rounded rectangle | `rounded=1;` | service, process step |
| Diamond | `rhombus;` | decision |
| Ellipse | `ellipse;` | start/end, state |
| Cylinder | `shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=12;` | database, cache, bucket |
| Lying cylinder | `shape=cylinder3;direction=south;boundedLbl=1;size=12;` | queue, topic, stream |
| Document | `shape=document;` | file, report |
| Parallelogram | `shape=parallelogram;perimeter=parallelogramPerimeter;` | input/output |
| Hexagon | `shape=hexagon;perimeter=hexagonPerimeter2;` | gateway, adapter |
| Cloud | `shape=cloud;` | internet, external network |
| Person | the person pill from `style.md` (not `umlActor`) | user, role |
| Silhouette | `shape=actor;` | the glyph inside the person pill |
| Note | `shape=note;size=15;` | annotation |
| Text | `text;align=left;verticalAlign=middle;` | free text, guards, titles |
| State start | `ellipse;fillColor=#000000;` at 20×20 | state machine initial state |
| State end | `ellipse;shape=endState;fillColor=#000000;` at 24×24 | state machine final state |

## Edges

`edge="1"` with `source`, `target`, and a geometry child, which is **never self-closing**:

```xml
<mxCell id="e1" value="REST" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;" edge="1" parent="1" source="gw" target="svc">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
```

An edge with no endpoints, such as a sequence message, a legend sample, or a divider, uses fixed points instead:

```xml
<mxGeometry relative="1" as="geometry">
  <mxPoint x="100" y="200" as="sourcePoint" />
  <mxPoint x="300" y="200" as="targetPoint" />
</mxGeometry>
```

| `edgeStyle=` | Use |
|---|---|
| `orthogonalEdgeStyle` | architecture, flowcharts, cloud |
| `entityRelationEdgeStyle` | ER relationships between table rows |
| none (straight line) | UML class diagrams, sequence messages |
| `orthogonalEdgeStyle;curved=1` | mind maps, informal |

| `endArrow=` | Look |
|---|---|
| `block` (+`endFill=1`) | filled triangle: sync call, flow |
| `open` | open arrowhead: async, return |
| `classic` | draw.io's default arrow |
| `diamond` / `diamondThin` (+`endFill=0`) | UML aggregation (hollow) / composition (filled) |
| `none` | plain line |

`startArrow=` takes the same values. `dashed=1;dashPattern=6 4;` makes a dashed line.

## Containers

- **Group** (invisible): `group;`, with children relative to it.
- **Swimlane** (header band): `swimlane;startSize=30;html=1;`. Add `horizontal=0;` to put the header on the left.
- Any vertex becomes a container with `container=1;`.

Children use coordinates relative to the container's top-left corner. Edges between different containers go at `parent="1"`. `--normalize`, which render.py passes, files edges at the right parent when they are misplaced.

## Style reference

| Key | Values |
|---|---|
| `fillColor`, `strokeColor`, `fontColor` | `#rrggbb` or `none` |
| `strokeWidth` | `1` default; `3` to highlight |
| `fontStyle` | bitmask: `1` bold, `2` italic, `4` underline (`3` = bold italic) |
| `fontSize` | px |
| `align` / `verticalAlign` | `left center right` / `top middle bottom` |
| `labelPosition` / `verticalLabelPosition` | put the label outside the shape: `left right` / `top bottom` |
| `spacingLeft`, `spacingTop` | label padding |
| `opacity` | 0–100 |
| `dashed`, `dashPattern` | `1`, `6 4` |
| `rounded`, `arcSize` | `1`, corner radius as a % |
| `shadow` | `1` (avoid in engineering diagrams) |
| `aspect=fixed` | keep icon proportions |
