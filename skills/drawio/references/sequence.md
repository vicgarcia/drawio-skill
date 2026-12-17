# Sequence diagrams

Template: `templates/sequence-place-order.drawio`. It shows participants, activation bars, sync calls, returns, an async publish, and an `alt` frame.

## How it is built

A sequence diagram here is three kinds of cell, all with absolute coordinates you compute from a few numbers:

1. **Lifelines**, one per participant: a header box plus a dashed line down.
2. **Activation bars**, the narrow boxes showing when a participant is busy. They are children of their lifeline.
3. **Messages**: edges drawn between two fixed points, with no `source` or `target`.

Messages are fixed points rather than connections because connected messages route unpredictably. Fixed points always render as straight horizontal lines. The tradeoff is that moving a lifeline in the editor does not drag its messages, which is fine for diagrams generated from a description.

## Coordinates

Choose these numbers first, then everything follows:

- Lifeline centers 170px apart: `cx = 100, 270, 440, 610, …`. Lifeline `x = cx - 60`, `width = 120`.
- Lifelines start at `y=40` with a 40px header (`size=40`). Height runs to 30px below the last message.
- Messages 25–40px apart vertically. Leave about 20px between a call and its return.

**Lifeline:**
```xml
<mxCell id="orders" value="&lt;b&gt;Orders Service&lt;/b&gt;" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;dropTarget=0;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;size=40;fontSize=12;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;" vertex="1" parent="1">
  <mxGeometry x="380" y="40" width="120" height="490" as="geometry" />
</mxCell>
```
Header colors follow the roles in `style.md`: a person violet, a frontend cyan, a service blue, a database green, a queue amber, an external slate. People get a plain header box in person colors. Don't use `participant=umlActor`: it stretches a stick figure to the full header width. The lifeline's dashed line takes the stroke color, which ties each column to its role.

**Activation bar** (child of the lifeline, so its coordinates are relative to it): `x=55`, `width=10` centers it on the line, and `y = absolute_y - 40`.
```xml
<mxCell id="act-orders-1" value="" style="html=1;points=[];perimeter=orthogonalPerimeter;outlineConnect=0;targetShapes=umlLifeline;portConstraint=eastwest;fillColor=#ffffff;strokeColor=#2563EB;" vertex="1" parent="orders">
  <mxGeometry x="55" y="95" width="10" height="330" as="geometry" />
</mxCell>
```

**Message** (`parent="1"`): from the edge of the source's bar to the edge of the target's bar. Going right that is `cx_source + 5` → `cx_target - 5`; going left, `cx_source - 5` → `cx_target + 5`.
```xml
<mxCell id="m2" value="CreateOrder(cart)" style="html=1;verticalAlign=bottom;endArrow=block;endFill=1;endSize=6;fontSize=10;strokeColor=#334155;fontColor=#1E293B;" edge="1" parent="1">
  <mxGeometry relative="1" as="geometry">
    <mxPoint x="275" y="140" as="sourcePoint" />
    <mxPoint x="435" y="140" as="targetPoint" />
  </mxGeometry>
</mxCell>
```

| Message | Style |
|---|---|
| Synchronous call | `endArrow=block;endFill=1;endSize=6;` solid |
| Return | `endArrow=open;endSize=8;dashed=1;dashPattern=6 4;` |
| Asynchronous (publish, fire-and-forget) | `endArrow=open;endSize=8;` solid |

`verticalAlign=bottom` puts the label above the line. Name calls like code (`authorize(amount)`, `POST /orders`) and returns by what comes back (`order_id`, `201 Created`). Write alternatives with `/`, not `|`, which renders like a lowercase L.

## Frames: alt, opt, loop, par

A frame is a `umlFrame` declared **before** the lifelines so it sits behind them. Its left edge must be **left of the leftmost lifeline it covers** (about `cx - 70`). Otherwise the frame line runs through that lifeline's activation bar and hides the guard text.

```xml
<mxCell id="frame-alt" value="alt" style="shape=umlFrame;whiteSpace=wrap;html=1;width=44;height=22;fontSize=11;fontStyle=1;strokeColor=#94A3B8;fillColor=none;" vertex="1" parent="1">
  <mxGeometry x="370" y="300" width="640" height="135" as="geometry" />
</mxCell>
```

- **Guards** (`[authorized]`, `[each file]`) are `text` cells at the top of each section, placed **right of the first covered lifeline** (`cx + 12`), not right after the frame's tab. Placed after the tab, they sit under the first lifeline's activation bar.
- **Frames other than alt:** `loop` with a guard such as `[each file]`, `opt` for optional steps, `par` for parallel sections. A frame named `later` with a guard such as `[the user opens the app]` separates a second phase that happens at another time.
- **Section dividers** for `alt`/`par` are dashed edges with fixed points across the frame's full width (`endArrow=none;dashed=1;dashPattern=6 4;strokeColor=#94A3B8;`).
- Leave 25px between a divider and the next message, so the guard fits.

## Notes

A rule that spans the whole exchange ("the API is never in the upload path") goes in a note to the right of the last lifeline, level with the messages it explains. Style it as in `style.md`.

## Checklist

- [ ] Participants ordered left to right by first involvement
- [ ] Every call has a matching return, unless it is async
- [ ] Activation bars cover each participant from receiving a call until it returns
- [ ] Frames start left of their first lifeline and fit their messages
- [ ] Rendered and checked: labels above lines, not touching bars or frames
