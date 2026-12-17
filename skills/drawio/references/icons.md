# Vendor icon diagrams

Nested vendor group shapes (cloud → region → VPC → zone → subnet) holding vendor icons: the look of the AWS, Azure and GCP architecture guides. Use it when the user wants the cloud vendor's look, or asks for an "AWS diagram". For the same infrastructure in the house style (addresses, routes, ports), use the network recipe in `flow.md`.

Template: `templates/aws-deployment.drawio`. It covers AWS Cloud → region → VPC → two AZs → public, app, and data subnets, with an ALB, NAT gateways, ECS Fargate tasks, RDS primary/standby, and S3.

This file also holds the verified Kubernetes icon names, which flow diagrams use inside house-style boxes.

## Icon names fail silently

Icon and group names are not checked when the file is written. A wrong name renders as a plain square, a broken image, or nothing at all. Use only names from the tables below, which were checked by rendering in draw.io desktop 31.7.0. For anything else, use a generic shape from `style.md` with a clear label, or render the icon on its own first to confirm it.

| Pattern | A wrong name renders as |
|---|---|
| AWS `resIcon=…` | a plain filled square, no glyph |
| AWS `shape=mxgraph.aws4.…` | a plain white box |
| Azure `image=img/lib/…` | a broken-image placeholder |
| GCP `prIcon=…` | nothing, just the label |
| Kubernetes `prIcon=…` (below) | a plain heptagon, no glyph |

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

Change `resIcon=` and set `fillColor` to the service's category color:

| Category | fillColor | Verified `resIcon=mxgraph.aws4.…` |
|---|---|---|
| Compute | `#ED7100` | `ec2`, `lambda`, `fargate` |
| Database | `#C925D1` | `rds`, `dynamodb` |
| Storage | `#7AA116` | `s3` |
| Networking | `#8C4FFF` | `cloudfront`, `api_gateway` |
| App integration | `#E7157B` | `sqs`, `sns` |

### Standalone icons

These are shapes of their own, not tiles. Use `shape=mxgraph.aws4.<name>;strokeColor=none;` with the fill shown:

| Verified name | fillColor |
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

Verified paths under `img/lib/azure2/`: `app_services/App_Services.svg`, `compute/Function_Apps.svg`, `databases/SQL_Database.svg`, `storage/Storage_Accounts.svg`. A bare `shape=mxgraph.azure.function_apps` renders as a plain blue square.

## Google Cloud

```xml
<mxCell id="gce" value="Compute Engine" style="html=1;fontSize=11;verticalLabelPosition=bottom;verticalAlign=top;align=center;shape=mxgraph.gcp2.hexIcon;prIcon=compute_engine;fillColor=#4285F4;strokeColor=none;" vertex="1" parent="1">
  <mxGeometry x="520" y="80" width="60" height="60" as="geometry" />
</mxCell>
```

Verified `prIcon` names: `compute_engine`, `cloud_storage`, `bigquery`. Guessed image paths such as `img/lib/gcp2/Compute_Engine.svg` do not work.

## Kubernetes

In a flow diagram (`flow.md`, Kubernetes recipe), each object is a house-style box with the Kubernetes icon for its kind at the left, colored with the role's stroke color. The box is a container, so the icon moves with it, as with the person pill:

```xml
<mxCell id="deploy" value="&lt;b&gt;orders-api&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size:10px&quot; color=&quot;#475569&quot;&gt;Deployment · 3 replicas · :8080&lt;/font&gt;" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;container=1;collapsible=0;spacingLeft=34;" vertex="1" parent="1">
  <mxGeometry x="1060" y="205" width="220" height="60" as="geometry" />
</mxCell>
<mxCell id="deploy-icon" value="" style="aspect=fixed;html=1;dashed=0;fillColor=#2563EB;strokeColor=#ffffff;shape=mxgraph.kubernetes.icon2;prIcon=deploy;" vertex="1" parent="deploy">
  <mxGeometry x="12" y="14" width="32" height="32" as="geometry" />
</mxCell>
```

The name is the object's `metadata.name`; the technology line is the kind plus what matters about it (replicas, port, size, schedule).

| Kind | `prIcon=` | Role |
|---|---|---|
| Ingress | `ing` | network |
| Service | `svc` | service |
| Deployment | `deploy` | service |
| Pod (when a bare pod matters) | `pod` | service |
| CronJob | `cronjob` | service |
| StatefulSet running a database | `sts` | store |
| PersistentVolumeClaim | `pvc` | store |
| ConfigMap | `cm` | config |
| Secret | `secret` | config |
| HorizontalPodAutoscaler | `hpa` | config |
| Namespace (icon only, rarely needed) | `ns` | — |
| Node | `node` | — |

These names were checked by rendering in draw.io 31.7.0 with `shape=mxgraph.kubernetes.icon2`. Others from the same set probably work but render one alone first.

For the vendor look instead, use the bare icon (48px, `verticalLabelPosition=bottom;verticalAlign=top;fontSize=10;`, `fillColor=#326CE5`) with gray zones for cluster and namespaces.

## Anything not listed

Use the house style from `style.md`. A correct plain box with a clear label is better than a guessed icon.
