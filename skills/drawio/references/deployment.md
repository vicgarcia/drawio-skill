# Deployment diagrams

Where a system runs, in the cloud provider's own look: nested vendor group shapes (cloud → region → VPC → zone → subnet) holding vendor icons: the look of the AWS, Azure and GCP architecture guides. Use it when the user wants the cloud vendor's look, or asks for an "AWS diagram". For a system's architecture in the house style with service icons in the boxes, use `architecture.md`; for the network itself (addresses, routes, ports), the network recipe in `flow.md`.

Template: `templates/aws-deployment.drawio`. It covers AWS Cloud → region → VPC → two AZs → public, app, and data subnets, with an ALB, NAT gateways, ECS Fargate tasks, RDS primary/standby, and S3.

Icon names come from `icon-catalog.md` (which library, how to write each kind) and `icon-index.txt` (every name draw.io ships). A wrong name fails silently, so copy names from the index.

## AWS

### Groups (containers)

All groups share this base style. Add one line from the table after it:

```
points=[];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;verticalAlign=top;align=left;spacingLeft=30;dashed=0;
```

| Group | Add |
|---|---|
| AWS Cloud | `grIcon=mxgraph.aws4.group_aws_cloud_alt;strokeColor=#232F3E;fillColor=none;fontColor=#232F3E;` |
| Region | `grIcon=mxgraph.aws4.group_region;strokeColor=#00A4A6;fillColor=none;fontColor=#147EBA;dashed=1;` |
| VPC | `grIcon=mxgraph.aws4.group_vpc2;strokeColor=#8C4FFF;fillColor=none;fontColor=#AAB7B8;` |
| Public subnet | `grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#7AA116;fillColor=#F2F6E8;fontColor=#248814;` |
| Private subnet | `grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#00A4A6;fillColor=#E6F6F7;fontColor=#147EBA;` |

An availability zone is a plain dashed rectangle, not a group shape:
```
fillColor=none;strokeColor=#147EBA;dashed=1;verticalAlign=top;align=center;fontStyle=0;fontColor=#147EBA;fontSize=12;whiteSpace=wrap;html=1;container=1;collapsible=0;
```

Label subnets with their purpose and CIDR: `App subnet 10.0.10.0/24`.

### Service icons (resource tiles)

```xml
<mxCell id="ecs-a" value="&lt;b&gt;orders-api&lt;/b&gt;&lt;br&gt;ECS Fargate task" style="sketch=0;outlineConnect=0;fontColor=#232F3E;fillColor=#ED7100;strokeColor=#ffffff;dashed=0;html=1;fontSize=11;aspect=fixed;labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.fargate;" vertex="1" parent="priv-a">
  <mxGeometry x="126" y="45" width="48" height="48" as="geometry" />
</mxCell>
```

Change `resIcon=` to any `mxgraph.aws4.` name from the index, and set `fillColor` to the service's category color:

| Category | fillColor | Examples `resIcon=mxgraph.aws4.…` |
|---|---|---|
| Compute | `#ED7100` | `ec2`, `lambda`, `fargate`, `ecs`, `eks` |
| Database | `#C925D1` | `rds`, `aurora`, `dynamodb`, `elasticache` |
| Storage | `#7AA116` | `s3` |
| Networking | `#8C4FFF` | `cloudfront`, `api_gateway` |
| App integration | `#E7157B` | `sqs`, `sns` |

### Standalone icons

Resource icons (a load balancer, a gateway, a bucket) are drawn bare, not as tiles: `shape=mxgraph.aws4.<name>;strokeColor=none;` with the category color as fill:

| Example | fillColor |
|---|---|
| `application_load_balancer` | `#8C4FFF` |
| `nat_gateway` | `#8C4FFF` |
| `users` | `#232F3E` |

### Layout

- Nest groups with about 20px padding: cloud → region → VPC → AZ → subnet. Each child's coordinates are relative to its parent.
- Put AZs side by side and stack subnets inside each AZ top to bottom: public, app, data. The 20px gap between AZs is a routing corridor.
- A load balancer that spans AZs goes in the VPC, centered on the gap between them, with edges leaving its left and right sides toward each AZ.
- Regional services outside the VPC (S3, DynamoDB, SQS) go in the region to the right of the VPC.
- Users and the internet sit above the cloud, with an edge entering the load balancer from the top.
- Size icons 48px inside subnets and 56px elsewhere. Keep `aspect=fixed`.

## Azure

Azure icons are images:

```xml
<mxCell id="app" value="App Service" style="image;aspect=fixed;html=1;align=center;verticalLabelPosition=bottom;verticalAlign=top;fontSize=11;image=img/lib/azure2/app_services/App_Services.svg;" vertex="1" parent="1">
  <mxGeometry x="300" y="80" width="64" height="64" as="geometry" />
</mxCell>
```

Every path under `img/lib/azure2/` is in the index (`grep '^img/lib/azure2/' references/icon-index.txt | grep -i function`). Images keep their own colors. The older `mxgraph.azure` stencils are a different, dated set.

## Google Cloud

```xml
<mxCell id="gce" value="Compute Engine" style="html=1;fontSize=11;verticalLabelPosition=bottom;verticalAlign=top;align=center;shape=mxgraph.gcp2.hexIcon;prIcon=compute_engine;fillColor=#4285F4;strokeColor=none;" vertex="1" parent="1">
  <mxGeometry x="520" y="80" width="60" height="60" as="geometry" />
</mxCell>
```

`prIcon` takes any `mxgraph.gcp2.` name from the index (`compute_engine`, `cloud_storage`, `bigquery`, `cloud_sql`), and draws a small glyph in a hexagon. The bare stencil (`shape=mxgraph.gcp2.compute_engine;fillColor=#4285F4;`) draws the icon larger. Guessed image paths such as `img/lib/gcp2/Compute_Engine.svg` do not exist.

### Groups

Google Cloud's own look has no frame shapes: zones are flat tinted rectangles with no border and a small gray title, nested with 20px padding. Use this style with the fill for each kind of zone:

```
shape=rect;strokeColor=none;shadow=0;gradientColor=none;fontColor=#757575;align=left;verticalAlign=top;html=1;fontSize=10;spacingLeft=10;spacingTop=3;container=1;collapsible=0;
```

| Zone | fillColor |
|---|---|
| Project, cloud service provider | `#F6F6F6` |
| Region | `#ECEFF1` |
| Zone (availability) | `#FFF3E0` |
| Subnetwork | `#EDE7F6` |
| Kubernetes cluster | `#FCE4EC` |
| Pod | `#E8F5E9` |
| Logical group of services | `#E3F2FD` |
| Instance group | `#F9FBE7` |
| Firewall | `#FBE9E7` |
| Account | `#E8EAF6` |

These are the fills draw.io's Google Cloud sidebar uses (31.7.0).

### Icons

Prefer `mxgraph.gcp2` for products: it takes `fillColor=#4285F4`, so the page stays one blue. Use `mxgraph.gcp3` (multicolor) only for what gcp2 lacks. Names to know, since gcp2 is older than some products:

| Product | Name |
|---|---|
| GKE | `mxgraph.gcp2.container_engine` (or `mxgraph.gcp3.gke`) |
| Memorystore | `mxgraph.gcp2.cloud_memorystore` |
| Cloud Load Balancing | `mxgraph.gcp2.cloud_load_balancing` |
| Container Registry | `mxgraph.gcp2.container_registry` (Artifact Registry has no icon) |
| Users | `mxgraph.gcp2.users` |

Workloads inside GKE are Kubernetes objects: draw them with the Kubernetes icons from `icon-catalog.md`, bare, 48px, `fillColor=#326CE5`, inside the cluster zone. Labels on bare icons are `fontSize=10`, name bold with the technology on a second line, the same for every icon on the page.

## Other platforms

Alibaba, IBM Cloud, OpenStack, SAP and the network vendors have libraries too (`icon-catalog.md`). Draw them bare, 48–56px, label below, inside house zones titled with the account or site, following the AWS layout rules above.

