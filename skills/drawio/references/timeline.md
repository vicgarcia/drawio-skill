# Timelines

Template: `templates/timeline.drawio`: a six-month database migration with four tracks, work as colored bars, a change freeze, a cutover milestone and a "today" line.

Use a timeline for a plan or a history laid out in time: a roadmap, a migration or launch plan, release history, an incident's events. Things that happen in order without dates belong in a flow diagram.

## How it is built

A timeline is a grid you compute from three numbers. Every cell has absolute coordinates, and nothing is connected.

- `X0`: x of the first period, leaving 180px on the left for track names (`X0=200`).
- `M`: pixels per period. 150 per month fits a six-month plan in about 1100px. Use weeks for a plan under three months and quarters for one over a year, keeping the whole chart under about 1400px wide.
- `TOP` and `TH`: y of the first track (60, leaving room for the title and period headers) and the track height (80).

A date's x is `X0 + (month - 1) * M + (day - 1) / 30 * M`, rounded. A track's y is `TOP + TH * index`.

Cells are drawn in document order, so write them back to front: track backgrounds, grid lines, the "today" line, then bars and milestones.

## Cells

**Title**, top left, with the scope on a second line:
```xml
<mxCell id="title" value="Postgres 12 → 16 migration&lt;br&gt;&lt;span style=&quot;font-weight:normal;font-size:10px&quot;&gt;2027 · orders platform&lt;/span&gt;" style="text;html=1;align=left;verticalAlign=top;fontSize=14;fontStyle=1;fontColor=#1E293B;" vertex="1" parent="1">
  <mxGeometry x="20" y="0" width="400" height="44" as="geometry" />
</mxCell>
```

**Track**, one per workstream, team or system. A borderless band the full width of the chart, with its name on the left. Shade every other track `#F8FAFC` and the rest `#FFFFFF`:
```xml
<mxCell id="t-infra" value="Infrastructure" style="rounded=0;html=1;align=left;verticalAlign=middle;spacingLeft=12;fontSize=12;fontStyle=1;fontColor=#334155;fillColor=#F8FAFC;strokeColor=none;" vertex="1" parent="1">
  <mxGeometry x="20" y="60" width="1080" height="80" as="geometry" />
</mxCell>
```

**Period headers and grid lines.** A header is a text cell 24px tall just above `TOP`, starting at its period's x. A grid line runs from the header down to the bottom of the last track, as an edge between two fixed points:
```xml
<mxCell id="grid-0" value="" style="endArrow=none;html=1;strokeColor=#E2E8F0;" edge="1" parent="1">
  <mxGeometry relative="1" as="geometry">
    <mxPoint x="200" y="34" as="sourcePoint" />
    <mxPoint x="200" y="380" as="targetPoint" />
  </mxGeometry>
</mxCell>
```

**Bar**, one piece of work from its start date to its end date, 48px tall and 16px below its track's top. The label is the work, and the second line says how it is done or checked:
```xml
<mxCell id="provision" value="&lt;b&gt;Provision PG16&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;RDS · parameter groups&lt;/font&gt;" style="rounded=1;arcSize=30;whiteSpace=wrap;html=1;fontSize=11;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;" vertex="1" parent="1">
  <mxGeometry x="235" y="76" width="185" height="48" as="geometry" />
</mxCell>
```

**Milestone**, a point in time: a 24px diamond centered on its date and a bold label to its right. Milestones use failure colors, because they are the dates that cannot move:
```xml
<mxCell id="cutover" value="" style="rhombus;html=1;fillColor=#FEE2E2;strokeColor=#DC2626;fontColor=#7F1D1D;strokeWidth=1.5;" vertex="1" parent="1">
  <mxGeometry x="858" y="328" width="24" height="24" as="geometry" />
</mxCell>
<mxCell id="cutover-label" value="&lt;b&gt;Cutover&lt;/b&gt;" style="text;html=1;align=left;verticalAlign=middle;fontSize=11;fontColor=#7F1D1D;" vertex="1" parent="1">
  <mxGeometry x="886" y="328" width="140" height="24" as="geometry" />
</mxCell>
```

**Today line**, when the plan is in progress: a red dashed edge between fixed points from above the headers to just below the last track, labeled at its top end (`x="-1"` on the geometry with an offset of `0,-8`). Draw it before the bars, so it passes behind them.

## Rules

- Bar colors say what kind of work it is, using the roles from `style.md`: service blue for build work, store green for data work, queue amber for freezes and waiting, external slate for cleanup. Red is only for milestones and deadlines. Add a legend when a track mixes more than two colors.
- One row of bars per track. Two bars that overlap in time go in separate tracks, or the track splits into two.
- A bar narrower than about 110px gets a one-word name and no second line (`Freeze`). Leave 140px right of a milestone for its label.
- Leave dependency arrows out. The order in time already shows what follows what. Draw one only when it is the point of the chart and has a clear path between bars.
- Real plans come from a roadmap, a ticket tracker export or a changelog. Use the real dates and names, and say in the title what period and scope the chart covers.
