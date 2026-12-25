# House style for engineering diagrams

One visual language across every diagram type, so a reader learns it once. Color encodes the **role** of a thing, never decoration. Use this style unless the user asks for another.

The palette is "crisp": light tinted fills, saturated 1.5px strokes, and dark text tinted to match. It stays readable at small sizes and when printed.

## Roles

| Role | Shape | fillColor | strokeColor | fontColor |
|---|---|---|---|---|
| Person, user, role | person pill (below) | `#EDE9FE` | `#7C3AED` | `#4C1D95` |
| Frontend, client app, browser UI, mobile app | rounded rectangle | `#CFFAFE` | `#0891B2` | `#164E63` |
| Service, API, worker, job, process step | rounded rectangle | `#DBEAFE` | `#2563EB` | `#1E3A8A` |
| Data store, artifact (database, cache, bucket, image) | `shape=cylinder3` | `#D1FAE5` | `#059669` | `#064E3B` |
| Queue, topic, stream; decision; warning state | lying cylinder, or diamond for decisions | `#FEF3C7` | `#D97706` | `#78350F` |
| External system (not ours), third-party API, device | rounded rectangle, `dashed=1` | `#F1F5F9` | `#64748B` | `#334155` |
| Failure, error path, terminal failure state | any | `#FEE2E2` | `#DC2626` | `#7F1D1D` |
| Network device (gateway, router, load balancer, VPN, firewall) | `shape=hexagon` | `#E0E7FF` | `#4F46E5` | `#312E81` |
| Config object (ConfigMap, Secret, autoscaler, policy) | rounded rectangle | `#F8FAFC` | `#64748B` | `#334155` |

Every role shape also gets `strokeWidth=1.5;`. To highlight the one or two nodes a diagram is about, use `strokeWidth=3;` and keep their role colors.

Copy-paste styles:

```
service:  rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;
frontend: rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#CFFAFE;strokeColor=#0891B2;fontColor=#164E63;strokeWidth=1.5;
store:    shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=12;fontSize=12;fillColor=#D1FAE5;strokeColor=#059669;fontColor=#064E3B;strokeWidth=1.5;
queue:    shape=cylinder3;direction=south;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=12;fontSize=12;fillColor=#FEF3C7;strokeColor=#D97706;fontColor=#78350F;strokeWidth=1.5;
external: rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#F1F5F9;strokeColor=#64748B;fontColor=#334155;strokeWidth=1.5;dashed=1;
failure:  rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#FEE2E2;strokeColor=#DC2626;fontColor=#7F1D1D;strokeWidth=1.5;
network:  shape=hexagon;perimeter=hexagonPerimeter2;fixedSize=1;size=14;whiteSpace=wrap;html=1;fontSize=12;fillColor=#E0E7FF;strokeColor=#4F46E5;fontColor=#312E81;strokeWidth=1.5;
config:   rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#F8FAFC;strokeColor=#64748B;fontColor=#334155;strokeWidth=1.5;
```

Sizes: boxes 160–220×60–70 (at least 200 wide with an icon), stores 140–200×80–90, queues 160–220×60, people 150×60. Widen a box rather than let text wrap past its edge.

**Role follows use.** A product takes the role of how this system uses it, not what it is: Redis used as a job queue is a queue, used as a cache a store. When one product does several jobs (queue, cache, pub/sub), draw one box in its main role and list the other uses in the technology line. Edge style follows the handoff, not the call: pushing onto a queue is async even when the client call itself is synchronous. A web app that serves pages or a single-page app to people is a frontend; one that only answers API calls is a service.

## People: the person pill

Do not use `shape=umlActor`. The stick figure clashes with the filled shapes around it. A person is a violet pill with a small silhouette glyph inside, the same height as a service, so it sits in the flow like any other node. The pill is a container, so the glyph moves with it in the editor. Edges attach to the pill.

```xml
<mxCell id="customer" value="&lt;b&gt;Customer&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;web browser&lt;/font&gt;" style="rounded=1;arcSize=50;whiteSpace=wrap;html=1;fontSize=12;fillColor=#EDE9FE;strokeColor=#7C3AED;fontColor=#4C1D95;strokeWidth=1.5;container=1;collapsible=0;spacingLeft=24;" vertex="1" parent="1">
  <mxGeometry x="20" y="235" width="150" height="60" as="geometry" />
</mxCell>
<mxCell id="customer-glyph" value="" style="shape=actor;html=1;fillColor=#7C3AED;strokeColor=none;" vertex="1" parent="customer">
  <mxGeometry x="16" y="16" width="22" height="28" as="geometry" />
</mxCell>
```

The pill is 150 wide for short names. Widen it to 170 when the name or technology line is longer than about 14 characters, and 190 past about 18: the text starts after the glyph, so it runs out of room sooner than in a box.

In sequence diagrams, a person is a lifeline with the violet header colors. In flowcharts, a person's action (such as "Owner merges") is a violet pill without the glyph.

## Labels: name, then technology

Every node is labeled with a bold name and a smaller slate line saying what it is built on. Readers scan the names and look at the technology only when they need it.

```
value="&lt;b&gt;Orders Service&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;Go · REST&lt;/font&gt;"
```

- Use the system's real names (`orders-api`, `order-events`), not generic ones (`Service 1`).
- Keep the technology line short: `PostgreSQL 16`, `Kafka topic`, `Python worker`. Say `external` in it for externals.
- **A literal `<` or `>` in a label must be escaped twice.** `html=1` labels are HTML inside XML, so `<sha>` written once as `&lt;sha&gt;` is read as an HTML tag and disappears. Write `&amp;lt;sha&amp;gt;`.

## Edges

| Meaning | Style |
|---|---|
| Synchronous call, flow step | `edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#475569;fontSize=10;fontColor=#1E293B;labelBackgroundColor=#ffffff;endArrow=block;endFill=1;endSize=6;` |
| Asynchronous (publish, consume, fire-and-forget) | the same plus `dashed=1;dashPattern=6 4;endArrow=open;endSize=8;` |
| Failure path | the sync style with `strokeColor=#DC2626;dashed=1;dashPattern=6 4;` |

Arrows point in the direction of the **request** (who calls whom), not the response. Label edges with the protocol or the action (`REST`, `SQL`, `publish OrderPlaced`).

## Boundaries and notes

A boundary groups what is deployed or owned together. It is a zone (see `layout.md`): a dashed rounded rectangle with its title at the top left.

```
rounded=1;arcSize=2;dashed=1;dashPattern=8 4;fillColor=none;strokeColor=#3B82F6;strokeWidth=1.5;verticalAlign=top;align=left;spacingLeft=12;spacingTop=4;fontStyle=1;fontSize=12;fontColor=#1D4ED8;html=1;whiteSpace=wrap;
```

If an edge enters a boundary where its title sits, put the title at the right instead: `align=right;spacingRight=12;`.

Variants of the same zone:

| Zone | Change |
|---|---|
| Infrastructure we run but did not write (cluster, office network, host) | `strokeColor=#64748B;fontColor=#334155;` |
| Network segment, public | solid (drop `dashed`), `fillColor=#F0FDF4;strokeColor=#16A34A;fontColor=#14532D;` |
| Network segment, private | solid, `fillColor=#EFF6FF;strokeColor=#3B82F6;fontColor=#1E3A8A;` |
| Network segment, isolated | solid, `fillColor=#F8FAFC;strokeColor=#64748B;fontColor=#334155;` |

A zone title can carry a second, plain line for detail such as a CIDR's route table or a cluster's version: `Public subnet · 10.0.1.0/24&lt;br&gt;&lt;span style=&quot;font-weight:normal;font-size:10px&quot;&gt;route 0.0.0.0/0 → igw&lt;/span&gt;`.

A note explains a rule the shapes cannot show, such as "the API is never in the upload path". Use one or two per diagram at most, and place them where no edge passes:

```
shape=note;size=14;whiteSpace=wrap;html=1;fontSize=10;fillColor=#FFFBEB;strokeColor=#D97706;fontColor=#78350F;align=left;spacingLeft=8;spacingRight=8;
```

## Legend

Add a legend when a diagram uses more than two roles or both edge styles: a light box (`strokeColor=#CBD5E1`) below the diagram with one swatch per role used and a short line per edge style. `templates/system-architecture.drawio` has one to follow (cells `legend` and `lg-*`). Show only what the diagram uses.

## Typography

- `fontSize=12` for node names, `10` for edge labels, technology lines and notes.
- Bold (`fontStyle=1`) for boundary titles, table names, state names and node names. Not for whole labels.
- Never below 10px. Text that small is unreadable once the diagram is pasted into a doc.

## Other palettes, on request

- **Minimal (prints in black and white):** `fillColor=none;strokeColor=#000000;fontColor=#000000;` on everything; roles shown by shape alone.
- **Sketch (whiteboard feel):** add `sketch=1;` to every shape and edge, keeping the role colors.
- **Dark:** keep this style in the file and render with `python3 scripts/render.py FILE --dark`. draw.io adapts the colors itself.
