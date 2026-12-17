# Layer stacks

Template: `templates/layer-stack.drawio`: a platform in five layers (products, platform services, runtime, data, infrastructure) with Observability and Security as columns that span them all.

Use a layer stack to show **what a system is made of**: a platform or tech stack, an application's layers (presentation, domain, data), a network stack, a capability map. There are no arrows: a layer stands on the one below it. When the question is how parts call each other, draw a flow diagram.

## How it is built

Every cell has absolute coordinates, worked out from a few numbers:

- `TW = 170`: room on the left of each band for its name.
- Tiles are 180×60 with 20px between them, so a band is `TW + n * 200` wide for its widest row of `n` tiles. Every band is that width.
- Bands are 96px tall with 14px between them, starting at `y=20`. A band's y is `20 + i * 110`, and its tiles sit 18px below its top.

**Band**, one per layer, top to bottom from what users touch to what everything runs on:
```xml
<mxCell id="band-platform" value="Platform services" style="rounded=1;arcSize=6;html=1;whiteSpace=wrap;align=left;verticalAlign=middle;spacingLeft=16;fontSize=12;fontStyle=1;fillColor=#F8FAFC;strokeColor=#CBD5E1;fontColor=#334155;" vertex="1" parent="1">
  <mxGeometry x="20" y="130" width="1000" height="96" as="geometry" />
</mxCell>
```

**Tile**, one per part of the layer, with its name and technology. All tiles in a band share one role color from `style.md`:
```xml
<mxCell id="platform-1" value="&lt;b&gt;Orders&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;Go&lt;/font&gt;" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;" vertex="1" parent="1">
  <mxGeometry x="390" y="148" width="180" height="60" as="geometry" />
</mxCell>
```
Tiles stay `parent="1"`, not children of the band, so moving a band in the editor does not resize its tiles.

**Cross-cutting column**, for a concern every layer has (observability, security, CI/CD, governance): a tall box right of the bands, the full height of the stack, in config colors, with its tools listed under the name. Columns are 130 wide and 20px apart:
```xml
<mxCell id="obs" value="&lt;b&gt;Observability&lt;/b&gt;&lt;br&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;OpenTelemetry&lt;br&gt;Grafana · Loki&lt;br&gt;PagerDuty&lt;/font&gt;" style="rounded=1;arcSize=6;whiteSpace=wrap;html=1;fontSize=12;fillColor=#F8FAFC;strokeColor=#64748B;fontColor=#334155;strokeWidth=1.5;verticalAlign=middle;" vertex="1" parent="1">
  <mxGeometry x="1040" y="20" width="130" height="536" as="geometry" />
</mxCell>
```

## Rules

- One role color per layer, following what the layer is: frontend cyan for products and apps, service blue for services, network indigo for runtime and networking, store green for data, external slate for what someone else runs. Mark externally run tiles `dashed=1`.
- Three to six layers, and up to five tiles in a layer. With more, group tiles (`Payments` instead of five payment services) or split the stack into pages.
- Every tile in a layer is at the same level of detail. A layer with one tile should merge with a neighbor or become a column.
- Order tiles in a band the same way in every band where it makes sense (by domain, or most used first), so a column of tiles reads as one vertical slice.
- From a real system, read the compose files, manifests, Terraform and package files for the parts and their technology, and use the names the team uses.
