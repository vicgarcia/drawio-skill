# Icon catalogue

Every icon draw.io ships, and how to write each kind. Used by the architecture format (an icon in each house box) and the deployment format (bare provider icons in nested groups).

## Finding an icon

`icon-index.txt`, next to this file, lists all of them: about 9,100 stencils and 1,900 images, generated from draw.io desktop 31.7.0's own shape registry. It is large: search it, never read it whole.

```bash
grep -i 'lambda' references/icon-index.txt
grep '^mxgraph\.aws4\.' references/icon-index.txt | grep -i 'queue\|sqs'
grep -i 'postgres' references/icon-index.txt
grep '^img/lib/azure2/databases/' references/icon-index.txt
```

Search the current library for the platform first (table below), then the rest. A name in the index renders; a name that is not in it renders as a plain box or nothing. When the right icon is not there, use no icon rather than a near miss.

## Writing an icon

| Index line | Style | Color |
|---|---|---|
| `mxgraph.aws4.lambda` (a stencil) | `shape=mxgraph.aws4.lambda;` | takes `fillColor`: in a house box the role's stroke color, bare the vendor's color; `strokeColor=none` |
| `img/lib/azure2/compute/Function_Apps.svg` (an image) | `image;image=img/lib/azure2/compute/Function_Apps.svg;` | its own colors, which cannot be changed |

Add `aspect=fixed;html=1;` to both. Some stencils have fixed colors of their own (`gcp3`, `weblogos`, parts of `office` and `cisco19`) and ignore `fillColor`.

A few vendor shapes are drawn by code and are not in the index. They take a name from it as a parameter:

| Shape | Style | Parameter |
|---|---|---|
| AWS service tile (colored square with a white glyph) | `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<name>;` | any `mxgraph.aws4.` name; `fillColor` is the category color (`cloud-aws.md`) |
| AWS group frame (cloud, region, VPC, subnet) | `shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.<group>;` | see `cloud-aws.md` |
| Kubernetes object | `shape=mxgraph.kubernetes.icon2;prIcon=<kind>;` with `strokeColor=#ffffff` | a `mxgraph.kubernetes2.` name, see below |
| GCP hexagon | `shape=mxgraph.gcp2.hexIcon;prIcon=<name>;` | a `mxgraph.gcp2.` name |

## Libraries

Prefer the current library for each platform. Older ones stay in draw.io so old diagrams still open; use them only to match an existing diagram.

| Platform | Current | Older |
|---|---|---|
| AWS | `mxgraph.aws4` (1,050: services and resources) | `aws3`, `aws2`, `aws`, `aws3d` |
| Azure | `img/lib/azure2/<category>/` (700 images: compute, databases, networking, containers, identity, …) | `img/lib/mscae/`, `mxgraph.mscae`, `mxgraph.azure` |
| Google Cloud | `mxgraph.gcp2` (300 products, take `fillColor`); `mxgraph.gcp3` (45 newer product and category icons, multicolor) | `mxgraph.gcp` |
| Kubernetes | `mxgraph.kubernetes2`, via `kubernetes.icon2` (below) | `mxgraph.kubernetes` |
| Alibaba Cloud | `mxgraph.alibaba_cloud` (310) | |
| IBM Cloud | `mxgraph.ibm_cloud` (110, includes databases such as `database--postgresql`); `img/lib/ibm/<category>/` (190 images) | `mxgraph.ibm` |
| OpenStack | `mxgraph.openstack` (Nova, Neutron, Cinder, Swift, Heat) | |
| SAP BTP | `img/lib/sap/` (165 images) | |
| Microsoft 365, Active Directory, Dynamics | `mxgraph.office` (servers, services, users, devices); `img/lib/active_directory/`, `img/lib/dynamics365/` | |
| Salesforce | `mxgraph.salesforce` | |
| Atlassian | `mxgraph.atlassian2`, `img/lib/atlassian/` | `mxgraph.atlassian` |
| VMware, Citrix, Veeam | `mxgraph.vvd`, `mxgraph.citrix2`, `mxgraph.veeam2` | `citrix`, `veeam` |
| Network devices | `mxgraph.cisco19` (Cisco), `mxgraph.networks2` (generic: firewall, router, server, cloud, users), `mxgraph.cisco_safe` (security architecture), `img/lib/cumulus/`, `img/lib/allied_telesis/` | `mxgraph.cisco`, `mxgraph.networks` |
| Racks | `mxgraph.rack` (front panels by vendor: Cisco, Dell, HPE, F5, Oracle) | |
| Brand logos | `mxgraph.weblogos`, `mxgraph.webicons`: web and social brands, plus a few tech ones (`github`, `bitbucket`, `confluence`, `apache`, `mongodb`, `oracle`, `java`, `html5`, `paypal`, `dropbox`) | |
| Messaging patterns | `mxgraph.eip` (enterprise integration patterns: channels, routers, translators) | |
| Not for software diagrams | `bpmn`, `flowchart`, `basic`, `arrows`, `mockup`, `bootstrap`, `android`, `ios7`, `gmdl`, `sitemap`, `signs`, `floorplan`, `cabinets`, `electrical`, `pid`, `fluid_power`, `lean_mapping`, `img/lib/clip_art/` | |

**Not in draw.io:** Oracle Cloud (OCI) service icons, and logos for most open-source products, languages and SaaS:

- **Servers and data stores:** nginx, Apache Kafka, Redis, PostgreSQL, MySQL, RabbitMQ, Elasticsearch. Docker has only a dated `img/lib/mscae/Docker.svg`, and MongoDB only an old app-tile `mxgraph.webicons.mongodb`. `mxgraph.ibm_cloud.database--postgresql` and its siblings (`--mysql`, `--mongodb`, `--redis`, `--rabbit`, `--elastic`) draw letter badges such as "Pg", not logos: do not use them as product icons.
- **Languages and frameworks:** Go, TypeScript, Rust, Node.js, React, Rails. Python, JavaScript, Ruby and PHP appear only as AWS SDK icons (`mxgraph.aws2.sdks.*`), which mean the SDK, not the language. Java has a logo (`mxgraph.weblogos.java`).
- **Tools and SaaS:** Jenkins, Terraform, Stripe, Slack, Datadog, Cloudflare. GitHub and GitLab have logos (`mxgraph.weblogos.github`, `mxgraph.ibm_cloud.logo--gitlab`).

A managed cloud service usually has one (`mxgraph.aws4.elasticache_for_redis`, `mxgraph.aws4.managed_streaming_for_kafka`, `img/lib/azure2/databases/Cache_Redis.svg`); otherwise name the product in the label and draw no icon.

## Kubernetes kinds

```
aspect=fixed;html=1;dashed=0;fillColor=#2563EB;strokeColor=#ffffff;shape=mxgraph.kubernetes.icon2;prIcon=deploy;
```

| Kind | `prIcon=` | Role in a house box |
|---|---|---|
| Ingress | `ing` | network |
| Service | `svc` | service |
| Deployment | `deploy` | service |
| Pod | `pod` | service |
| Job, CronJob | `job`, `cronjob` | service |
| DaemonSet | `ds` | service |
| StatefulSet (a database) | `sts` | store |
| PersistentVolumeClaim, PersistentVolume | `pvc`, `pv` | store |
| ConfigMap, Secret | `cm`, `secret` | config |
| HorizontalPodAutoscaler | `hpa` | config |
| NetworkPolicy | `netpol` | network |
| Namespace, Node | `ns`, `node` | — |

The full list is every `mxgraph.kubernetes2.` line in the index. Bare, in the vendor look: 48px, `fillColor=#326CE5`, `verticalLabelPosition=bottom;verticalAlign=top;fontSize=10;`.

## Wrong names fail silently

Nothing checks a name when the file is written:

| Pattern | A wrong name renders as |
|---|---|
| `shape=mxgraph.…` | a plain box in the fill color |
| AWS `resIcon=…` | a plain filled square, no glyph |
| `image=img/lib/…` | a broken-image placeholder |
| GCP `prIcon=…` | nothing, just the label |
| Kubernetes `prIcon=…` | a plain heptagon, no glyph |

Copy names from the index exactly; they are lowercase with underscores, and image paths are case-sensitive. An older draw.io than 31.7.0 may lack recent icons: if one renders as a plain box, check `python3 scripts/check.py` for the version.
