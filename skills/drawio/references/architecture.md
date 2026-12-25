# Architecture diagrams

What a system is made of and how its parts talk: system and service architecture, cloud architecture, C4. It is the flow format (house-style boxes, roles, zones, arrows) plus two things from the deployment format: an icon in each box that is a known product or cloud service, and the cloud vendor's group frames as boundaries.

Templates:
- `templates/system-architecture.drawio`: one container-level diagram with a legend, no icons. The default for "draw the architecture" when the system is not tied to one cloud.
- `templates/architecture-aws.drawio`: the same kind of diagram on AWS, with service icons in the boxes and the AWS Cloud and VPC frames as boundaries.
- `templates/c4-model.drawio`: three pages in C4 notation: system context, containers, components of one container.
- `templates/architecture-patterns.drawio`: three pages, one per common system shape that the default layout handles badly: an event bus, a monolith with workers, a shared database (see Common shapes).

For where a system runs in the cloud provider's own look (bare icons, nested groups down to subnets), use the deployment format, `deployment.md`. For processes, pipelines and lifecycles, use `flow.md`.

## Pick one level

Keep every box at the same level:

| Level | Question | Boxes |
|---|---|---|
| Context | What does our system talk to? | our system as **one** box, people, external systems (3–8 boxes) |
| Container | What runs, and how do the parts talk? | deployable units: apps, services, databases, queues, plus externals (6–15) |
| Component | What is inside one container? | its modules, handlers, workers, queues, inside its boundary (5–12) |
| Deployment | Where does it run? | the hosts, clusters or cloud services, with what runs on each, in the house style. For the cloud provider's own look, use the deployment format (`deployment.md`) |

"Container" means a deployable or runnable unit, not a Docker container. Most requests for an architecture diagram mean the container level. Past about 15 boxes, split into pages of one file: an overview and one page per area, or one page per level.

## Layout

- **Left to right, following a request.** Columns: people and externals that call us (x=20) → frontends, clients, devices → gateways → services → stores, each store in the same row as its owner. The main request path runs straight along one row.
- Queues sit between producer and consumer, usually a row below the producer, with the consumer to the right of the queue.
- Externals we call sit right of or above the boundary, outside it. Clients that are not ours (a vendor's app) are externals in the client column.
- One boundary per deployment or ownership unit, at most two deep. Boundaries wrap their contents with 40px padding, and edge labels sit in the gaps between boundaries, never on a border: leave 60px or more where a labeled edge crosses one.
- Edges carry the protocol (`REST`, `gRPC`, `SQL`, `RESP`) or, for async, the event (`publish OrderPlaced`). Sync solid, async dashed. One edge per pair, with the main protocol. Never draw the response as a second arrow.
- One client calling several servers (a browser loading media straight from a bucket) may need a perimeter route around the outside (`layout.md`).
- Add a legend (`style.md`) when the diagram uses more than two roles or both edge styles.

## Common shapes

The column layout above fits a gateway in front of a few services. Some systems have a shape of their own; recognize it before placing boxes, and lay it out this way:

- **Event bus** (several services publish to and consume from one Kafka cluster, EventBridge bus or broker): the bus is one wide lying cylinder across the middle of the page, producers in a row above it, consumers in a row below. Each edge runs straight down into or out of the bus at its own service's x, labeled with the event, so no two edges share a line. Synchronous calls between producers stay in their row. Never draw the bus as a small box with every service wired to it: the edges pile into one point and their labels collide.
- **Monolith with workers** (one app, a job queue, background workers): the app in the request row with its database to the right; the job queue below the app, the workers right of the queue and below the database. The app enqueues down, the queue feeds the workers to the right, and the workers reach the database straight up, so app and workers share it without crossing. Schedulers and cron go in the workers' technology line. Third parties the workers call sit to the right of the workers.
- **Shared database** (several services or jobs on one database): stack the services in one column and make the database one tall cylinder beside them, spanning their rows, so each service's edge runs straight across at its own height. Label each edge with what that service touches (`SQL · invoices.*`, `SQL · read only`), and say who owns what in one note.
- **Call mesh** (two or more services calling the same set of others, like a frontend and a checkout service both calling cart, currency and shipping): the shared targets go in one column, and each caller enters them at its own entry point (`layout.md`, Two callers with the same targets). Past about four shared targets, give each caller its own page, or draw the frontend's calls and put the rest in a note.
- **Many services behind a gateway** (more than about six): stack the services in one column, grouped into zones by domain, and fan the gateway's edges out from its right side with both ends fixed (`layout.md`, Fan-out and fan-in), each labeled with its route. Past about 15 boxes, split into pages: the gateway and one zone per page, or an overview page with one box per domain.

The bus edges attach to a lying cylinder, which needs the rotated constraints in `layout.md`; `templates/architecture-patterns.drawio` shows them.

## Boxes with icons

A box for a known product or cloud service carries its icon at the left. The box keeps the house style: role colors, bold name, technology line. The icon is a 32px child of the box, so it moves with it:

```xml
<mxCell id="orders" value="&lt;b&gt;Orders API&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;Go · ECS Fargate · 3 tasks&lt;/font&gt;" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;container=1;collapsible=0;spacingLeft=34;" vertex="1" parent="1">
  <mxGeometry x="900" y="200" width="220" height="60" as="geometry" />
</mxCell>
<mxCell id="orders-icon" value="" style="aspect=fixed;html=1;shape=mxgraph.aws4.fargate;fillColor=#2563EB;strokeColor=none;" vertex="1" parent="orders">
  <mxGeometry x="12" y="14" width="32" height="32" as="geometry" />
</mxCell>
```

- The icon sits at `x=12`, vertically centered (`y = (height - 32) / 2`). The box gets `container=1;collapsible=0;spacingLeft=34;` and is at least 200 wide.
- **Stencil icons** (`shape=mxgraph.…`) take the box's role stroke color as `fillColor`, so the icon matches its box. **Image icons** (`image;image=img/lib/…`) and multicolor stencils (`gcp3`, some `office`) keep their own colors.
- Find the icon in `icon-catalog.md` (which library to use) and `icon-index.txt` (every name). Kubernetes objects use `shape=mxgraph.kubernetes.icon2;prIcon=<kind>;` with `strokeColor=#ffffff`.
- Pick the icon for what runs the box, not for what it does: a Go service on Fargate gets the Fargate icon, a Postgres database on RDS the RDS icon. Name the language and engine in the technology line.
- Our own code with no managed runtime, third-party APIs (Stripe, Twilio), and anything whose icon you cannot find get no icon. draw.io has no icons for most open-source products (nginx, Go, React, Kafka, Redis); never draw a near miss in their place. A box with no icon drops `spacingLeft=34`.
- People stay person pills (`style.md`).

## Cloud boundaries

On a single cloud, the vendor's group frames can serve as boundaries, with house boxes inside. On AWS: the AWS Cloud frame for the account and region, and the VPC frame for what runs in the network; groups and their styles are in `cloud-aws.md`. Two levels are enough here; leave subnets and availability zones to the network recipe (`flow.md`) or the deployment format. Title them with two lines, the name and then the region, account or CIDR:

```
AWS Cloud<br><span style="font-weight:normal;font-size:10px">us-east-1 · account orders-prod</span>
```

Add `container=0;` to a frame's style so it does not swallow the boxes drawn over it, and keep the boxes at `parent="1"`. Managed services outside the network (API gateways, queues, functions, object storage, identity) sit in the cloud frame but outside the VPC. On Azure and GCP, and across several clouds, use house zones titled with the subscription, project or provider. Icon names for each provider, including products whose icon goes by an older name, are in `cloud-aws.md`, `cloud-azure.md` and `cloud-gcp.md`.

## From a codebase

Read before drawing, and use the real names:

| Look in | For |
|---|---|
| compose files, Kubernetes manifests, Helm values, Terraform, Procfile, `apps/` or `services/` folders | the containers, and what runs each |
| connection settings and env vars (`DATABASE_URL`, `REDIS_URL`, `KAFKA_BROKERS`, `*_API_KEY`) | stores, queues and third-party services |
| SDK imports and HTTP clients | outbound edges and their protocol |
| route and handler definitions | inbound edges and what calls them |
| publish and subscribe calls, queue and topic names | async edges, labeled with the event |
| Dockerfiles, build files, lockfiles | the technology line |

When the repo has several ways to run:
- **Draw production.** Use the production compose file, the main Procfile, or the base Kubernetes manifests. Leave out dev-only services (mail catchers, dev servers, tunnels, test databases), and name the other ways to run in the boundary's second title line (`also docker-stack.yml and k8s/`).
- **Ports** on edges are the ones callers use in the deployment you drew.
- **Optional parts** (enabled by a setting, an add-on, a kustomize component) go inside the boundary with `optional` in the technology line, or in a note when there are many.
- **Pluggable backends** (storage on disk, S3, GCS or Azure) are one box listing the options in its technology line, with no icon.
- **An external that both calls us and is called by us** (a messaging platform sending webhooks and receiving replies) goes in column 0, as a caller. Its outbound edge leaves the internal box's bottom and runs around the outside of the diagram (`layout.md`, perimeter routes).
- **Wiring in Kubernetes** is in the environment of each Deployment: `*_ADDR`, `*_URL` and `*_HOST` variables name the services each one calls.
- **A diagram already in the repo** is a hint, not a source: draw from the code, and mention what differs.

A self-hosted system built from open-source parts usually gets no icons at all (`Boxes with icons`). That is still the architecture format.

Leave out shared libraries, CI, logging and metrics agents, one-off scripts and anything the user did not ask about. Merge look-alike workers into one box (`Workers · 4 Celery queues`). A service that every other service calls (auth, config) gets one edge from the gateway, or a note, rather than an edge from everything.

## Component and deployment views

- **Component level:** the container is the boundary and its parts are boxes inside. When the parts form a loop (poll → queue → dispatch → run → outbox → deliver), lay it out as a ring: top row inbound, middle row the work, bottom row outbound, reading clockwise.
- **Deployment level:** boxes are labeled with what runs inside (`gunicorn · Flask API + React build`). Webhooks from a third party enter at the entry point (nginx, the load balancer), not the app.

## C4 notation

When the user asks for C4:
- Element labels have three lines: bold name, the type and technology in brackets, a one-line description. Types: `[Software System]`, `[Container: Go]`, `[Component: pgx]`, `[Software System · external]`. Boxes are 200×100 (240×160 for the system on the context page).
  ```
  &lt;b&gt;Orders API&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;[Container: Go]&lt;/font&gt;&lt;br&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot;&gt;Orders, pricing and payment intents&lt;/font&gt;
  ```
- Relationship labels have two lines, action then technology: `Charges cards&lt;br&gt;[HTTPS]`. Two short lines fit gaps where one long line would sit on a boundary.
- Boundaries are titled `Commerce platform [Software System]` or `Orders API [Container: Go]`, with the bracket part not bold.
- Colors stay the house roles, not C4's blue shades. Highlight our system on the context page with `strokeWidth=3`. Icons are optional in C4; if used, use them on every page.
- One page per level: context, containers, then one components page per container worth opening. An element keeps its name and description on every page.
- Context page: our system in the middle, people stacked on the left entering at different heights, externals above, right and below.

## Checks

- [ ] Every box is at the same level and has a name and a technology line
- [ ] Every icon is from `icon-index.txt`, in the role color (stencils) or its own (images), and stands for what runs the box
- [ ] The main request path reads straight left to right
- [ ] Every edge has a direction and a protocol or event; async is dashed
- [ ] Boundaries are titled, fit their contents, and no label sits on a border
- [ ] A legend when there are more than two roles or both edge styles
- [ ] Rendered and checked: no edge through a box or a title, no plain squares where an icon should be
