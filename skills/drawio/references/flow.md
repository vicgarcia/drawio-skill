# Flow diagrams

Boxes and arrows, grouped in zones. Most engineering diagrams use this format: architecture and C4, CI/CD and data pipelines, networks, Kubernetes, flowcharts, swimlanes and state machines. The first part of this file is the format. After it come **recipes**: what the zones, rows and labels mean for each kind of diagram, and which template to copy.

## The format

**Nodes** are shapes colored by role (`style.md`): people, frontends, services, stores, queues, externals, failures, network devices, config objects. Every node has a name and a technology line.

**Direction.** Systems and pipelines read left to right, following a request or the data. Flowcharts read top to bottom. Pick one and keep every main path going that way.

**Columns and rows.** Columns are tiers or stages (clients, gateways, services, stores; or sources, ingest, storage, transform, serve). Rows are paths: the happy path runs straight along one row, and alternatives, failures and egress take rows below it. A node keeps its row across columns where it can, so each path reads as a straight line.

**Zones** group what belongs together: a deployment or ownership boundary, a pipeline stage, a network segment, a cluster and namespace. They wrap their own contents (`layout.md`, Fitting zones). Edges cross them freely, and their labels sit in the gaps between zones, never on a border.

**Edges** go from caller to callee, or in the direction data moves. Sync edges are solid, async and streaming edges dashed, failure paths red dashed (`style.md`). Label an edge with what it carries or decides (a protocol, port, event, condition), and leave it unlabeled when the label adds nothing. Never draw the response as a second arrow: that belongs in a sequence diagram.

**Size.** Past about 15 nodes, split it into pages of one file: an overview and one page per area, or one page per level.

**Checks for every flow diagram**
- [ ] Every node is at the same level of detail and has a name and a technology line
- [ ] The main path reads straight in one direction
- [ ] Every edge has a direction, and a label where it carries or decides something
- [ ] Zones are titled and fit their contents
- [ ] A legend when there are more than two roles or both edge styles
- [ ] Rendered and checked: no label on a line or border, no edge through a node, no shared trunks

## Recipe: system architecture and C4

Templates: `templates/system-architecture.drawio` (one container-level diagram with a legend: the default for "draw the architecture") and `templates/c4-model.drawio` (three pages: system context, containers, components of one container, in C4 notation).

**Pick one level** and keep every node at it:

| Level | Question | Nodes |
|---|---|---|
| Context | What does our system talk to? | our system as **one** box, people, external systems (3–8 nodes) |
| Container | What runs, and how do the parts talk? | deployable units: apps, services, databases, queues, plus externals (6–15) |
| Component | What is inside one container? | its modules, handlers, workers, queues, inside its boundary (5–12) |
| Deployment | Where does it run? | the host or cluster as the boundary, processes in it, third parties outside |

"Container" means a deployable or runnable unit, not a Docker container. Most requests for an architecture diagram mean the container level.

**Columns:** people and externals that call us (x=20) → frontends, clients, devices → gateways → services → stores, each store in the same row as its owner. Queues sit between producer and consumer, usually a row below the producer. Externals we call sit right of or below the boundary. Clients that are not ours (a vendor's app) are externals in the client column and may call our services directly.

- One boundary per deployment or ownership unit, at most two deep.
- Edges carry the protocol (`REST`, `gRPC`, `SQL`, `RESP`) or, for async, the event (`publish OrderPlaced`). One edge per pair, with the main protocol.
- One client calling several servers (a browser loading media straight from a bucket) may need a perimeter route around the outside (`layout.md`).
- **Component level:** when the parts form a loop (poll → queue → dispatch → run → outbox → deliver), lay it out as a ring: top row inbound, middle row the work, bottom row outbound, reading clockwise.
- **Deployment view:** nodes are labeled with what runs inside (`gunicorn · Flask API + React build`). Webhooks from a third party enter at the entry point (nginx, the load balancer), not the app.

**C4 notation**, when the user asks for C4:
- Element labels have three lines: bold name, the type and technology in brackets, a one-line description. Types: `[Software System]`, `[Container: Go]`, `[Component: pgx]`, `[Software System · external]`. Boxes are 200×100 (240×160 for the system on the context page).
  ```
  &lt;b&gt;Orders API&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;[Container: Go]&lt;/font&gt;&lt;br&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot;&gt;Orders, pricing and payment intents&lt;/font&gt;
  ```
- Relationship labels have two lines, action then technology: `Charges cards&lt;br&gt;[HTTPS]`. Two short lines fit gaps where one long line would sit on a boundary.
- Boundaries are titled `Commerce platform [Software System]` or `Orders API [Container: Go]`, with the bracket part not bold.
- Colors stay the house roles, not C4's blue shades. Highlight our system on the context page with `strokeWidth=3`.
- One page per level: context, containers, then one components page per container worth opening. An element keeps its name and description on every page.
- Context page: our system in the middle, people stacked on the left entering at different heights, externals above, right and below.

## Recipe: CI/CD pipeline

Template: `templates/ci-cd-pipeline.drawio`: trigger, three parallel checks, build, image, then staging, smoke tests, approval, production, and a failure path to notification and rollback.

| Element | Role and shape |
|---|---|
| Trigger (push, PR, tag, schedule) | person colors, pill |
| Job or step | service, with tools and thresholds (`pytest · coverage ≥ 80%`) |
| Artifact | store cylinder, with where it lives (`ghcr.io/acme/orders:&amp;lt;sha&amp;gt;`) |
| Gate (approval, policy, branch condition) | queue colors, diamond |
| Rollback, page | failure |
| Notification target | external |

- Zones are named for when they run: `CI · every push and pull request`, `CD · main branch only`. Put later stages in a second zone **below**, starting under the artifact that feeds them, 60px down, with a right-aligned title.
- Parallel jobs stack in one column 24px apart, with fan-out and fan-in edges fixed to the source's right and each target's left. They need no edge labels.
- The edge from the artifact into CD carries the branch condition (`main only`). Gates have labeled exits: `pass`, `approved` continue right; failures go down in red dashed edges.
- Read `.github/workflows/*.yml`, `.gitlab-ci.yml` or the `Jenkinsfile` for real job names, `needs:` order (jobs with the same `needs` are parallel), conditions and environments.

## Recipe: data pipeline

Template: `templates/data-pipeline.drawio`: a SaaS source, an OLTP database and app events; batch sync and change capture; a raw lake and a Kafka topic; batch modeling and stream scoring; a warehouse and a feature store; dashboards and a service reading them.

- Stage columns as zones of equal height, 60px apart: `Sources`, `Ingest`, `Storage`, `Transform`, `Serve`, with consumers outside on the right. Rename stages to the user's (`Bronze`, `Silver`, `Gold`) but keep one column each.
- Rows: batch on top, streaming in the middle, event producers at the bottom.
- Stores, lake tables and warehouses are cylinders naming the format or engine (`S3 · Iceberg tables`); topics are lying queue cylinders with retention; jobs are services with tool and schedule (`dbt · Spark · Airflow hourly`); event-emitting apps and dashboards are frontends.
- **Batch is solid, streaming dashed**, with a small `batch` / `stream` legend. Labels name the mechanism or the data: `WAL`, `cdc.orders`, `clickstream`, `load`, `sink`.
- Topic edges need the rotated-shape translation in `layout.md`.
- Put the scheduler in the technology line of what it runs, not as a node wired to every job.

## Recipe: network and VPC

Template: `templates/network-vpc.drawio`: a VPC with public, app and data subnets, internet, NAT and VPN gateways, a load balancer, an office network over a site-to-site VPN, and a security group note. For the AWS icon look instead, use `icons.md`.

| Element | Shape |
|---|---|
| Network (VPC, VNet, LAN) | zone titled with name and CIDR: `VPC orders-prod · 10.0.0.0/16` |
| Subnet | tinted solid zone (`style.md`, zone variants): public green, private blue, isolated slate; second title line is its route table: `route 0.0.0.0/0 → nat` |
| Gateway, router, load balancer, VPN endpoint, firewall | network role hexagon: `NAT gateway` / `nat · elastic IP` |
| Host or instance group | service, with port: `EC2 · ASG 3× · :8080` |
| Internet, partner network | external, `ellipse;shape=cloud;` |
| On-prem site | gray zone with its CIDR |
| Security group or firewall rules | one note listing them: `sg-app: 8080 from sg-alb` |

- Traffic flows left to right: internet → internet gateway → public → app → data subnets. Subnets are equal-height columns **120px apart** so port labels land between them.
- Network-wide gateways sit in the network zone left of the subnets.
- **Egress runs back along a lower row:** host → NAT (same row) → up into the internet gateway's bottom, so ingress and egress never share a line.
- The on-prem site goes below, with the VPN edge straight up into the VPN gateway.
- Edges crossing a subnet carry port and rule: `5432 · sg-db`. Read routes, rules and CIDRs from `aws_route_table`, `aws_security_group`, `aws_subnet`. Leave real public IPs and hostnames out of shared diagrams.

## Recipe: Kubernetes

Template: `templates/kubernetes.drawio`: a cloud load balancer, Ingress, Service, Deployment with HPA, ConfigMap and Secret, a Postgres StatefulSet with its PVC, and an external secrets store.

- Show objects, not pods: a Deployment labeled `3 replicas` stands for its pods.
- Each object is a house-style box with its kind icon at the left (the pattern and verified `prIcon` names are in `icons.md`). Name is `metadata.name`; the technology line is the kind plus what matters (`Deployment · 3 replicas · :8080`). Ingress uses network colors, workloads service colors, StatefulSets for databases and PVCs store colors, ConfigMaps, Secrets and HPAs config colors.
- The cluster is a gray zone (`EKS cluster · prod`, second line version and nodes); each namespace a blue zone inside it, 60px apart when stacked.
- The request path runs along one row: people → load balancer (outside the cluster) → Ingress → Service → Deployment → database.
- Objects that modify a workload sit next to it: HPA above with a dashed edge down; ConfigMaps and Secrets below with edges labeled `env` or `mounted`; the PVC below its StatefulSet, `mounts`. Secret stores, registries and managed services are externals outside the cluster.
- Edge labels: Ingress → Service the path or host (`/api`), Service → Deployment the selector (`app=orders-api`), workload → database the port. Read manifests, Helm values or overlays for one environment and name it in the cluster title.

## Recipe: flowchart

No template. Lay it out by hand, or let draw.io place it (`python3 scripts/layout.py FILE verticalFlow`).

| Element | Role and shape |
|---|---|
| Start, trigger | person (an actor starts it) or external (an event), pill |
| Step | service, 200×60, a short sentence saying who does what |
| Decision | queue colors, `rhombus`, 180×90, phrased as a question (`Approved?`) |
| Failure, stop | failure |
| A person's action | person pill, no glyph |
| End, success | store colors, pill |

- One main column, top to bottom, at a fixed x. Steps 100px apart.
- The expected answer continues down; the other exit goes right (failures, pauses) or left (detours that loop back). Label every exit. Leave 120px between a decision and a side box when the label is long.
- Loops back to an earlier step leave the side box and run up an outside lane into the target's side. Several loops can share the last stretch.
- A second trigger that joins the flow gets its own short column to the right.

## Recipe: swimlanes

Template: `templates/swimlanes.drawio`: incident response across four lanes (monitoring, on-call engineer, incident commander, support), with a severity decision, a loop back from "resolved?", and work running in parallel lanes.

Use lanes when the question is **who does each step**: a process across teams or roles, a handoff between systems, an approval chain. When there is only one actor, draw a flowchart.

- One lane per actor (a team, role or system), stacked top to bottom, all the same width. Order them by when they first act, so the flow starts top left and works down and right.
- Lanes are draw.io swimlanes with the title running up the left side:
  ```xml
  <mxCell id="lane-oncall" value="On-call engineer" style="swimlane;horizontal=0;startSize=36;html=1;whiteSpace=wrap;fontSize=12;fontStyle=1;fillColor=#F1F5F9;strokeColor=#CBD5E1;fontColor=#334155;swimlaneFillColor=#FFFFFF;collapsible=0;" vertex="1" parent="1">
    <mxGeometry x="20" y="150" width="1640" height="220" as="geometry" />
  </mxCell>
  ```
  Lanes sit edge to edge (each `y` is the previous `y + height`). A lane is 130 tall for one row of steps, 220 for two.
- Steps stay `parent="1"` with absolute coordinates inside their lane's band, not children of the lane. Edges between children of different containers route badly.
- **Time runs left to right.** A step that happens later sits further right than the step before it, even in another lane. Steps that happen at the same time share an x.
- Shapes and colors follow the flowchart recipe: start pill, steps in service colors, decisions as queue diamonds, end states as store pills, failures red. Step labels say what happens, with the tool on the second line (`Declare incident` / `#inc channel · bridge`).
- An edge into another lane is a handoff: label it with what changes hands (`pages`, `assigns`) when the target alone does not say it. Edges leave a step's bottom or right and enter the next one's top or left.
- A loop back (`no` from a decision) runs under the steps in its own lane, through waypoints, into the target's bottom.

## Recipe: state machine

Template: `templates/state-machine.drawio`: an order lifecycle with a retry loop, a self-transition, guards and actions, and two final states.

| Element | Style |
|---|---|
| Initial state | `ellipse;html=1;fillColor=#1E293B;strokeColor=none;` 24×24 |
| Final state | `ellipse;shape=endState;html=1;fillColor=#1E293B;strokeColor=#1E293B;` 28×28 |
| State | `rounded=1;arcSize=30;whiteSpace=wrap;html=1;fontSize=12;` plus role colors, 170×60 |

- Color by meaning: in progress blue (service), success green (store), waiting or recoverable amber (queue), terminal failure red. Spell state names exactly as the code does (`past_due`); a second line may say what the state means.
- Transition labels are `event [guard] / action`, each part optional: `retry [attempts &amp;lt; 3]` (the `<` escaped twice), `renewal fails / email user`. Initial transitions need no label.
- The happy path runs in a row across the top to a final state; alternative and failure states go in rows below the state they leave.
- Paired transitions between two states use separate exit and entry points (`0.3`/`0.7`) with label offsets pushed apart (`layout.md`, Paired edges).
- A self-transition leaves the top at `0.3` and returns at `0.7` through two waypoints about 40px above the state:
  ```xml
  <mxCell id="t-tracking" value="tracking_update / notify" style="…;exitX=0.3;exitY=0;exitDx=0;exitDy=0;entryX=0.7;entryY=0;entryDx=0;entryDy=0;" edge="1" parent="1" source="shipped" target="shipped">
    <mxGeometry relative="1" as="geometry">
      <Array as="points">
        <mxPoint x="781" y="104" />
        <mxPoint x="849" y="104" />
      </Array>
    </mxGeometry>
  </mxCell>
  ```
- Rules that apply to many states go in one note. From code, read what **writes** the status: each assignment or webhook handler is an edge, and statuses the code never reaches are left out.
