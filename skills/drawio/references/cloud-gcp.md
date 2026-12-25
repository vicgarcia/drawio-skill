# Google Cloud

Group styles, icons and names for Google Cloud. The rules every provider shares (nesting, icon sizes, layout) are in `deployment.md`. The architecture format uses the icon names here too.

Template: `templates/gcp-deployment.drawio`. It covers project → VPC network → region → subnetwork → GKE cluster, with Cloud Load Balancing, a Kubernetes Service and Deployment, Cloud SQL and Memorystore in the region, and Pub/Sub and Cloud Storage beside the network.

## Groups

Google Cloud's own look has no frame shapes: groups are flat tinted rectangles with no border and a small gray title, nested with 20px padding. Use this style with the fill for each kind of group:

```
shape=rect;strokeColor=none;shadow=0;gradientColor=none;fontColor=#757575;align=left;verticalAlign=top;html=1;fontSize=10;spacingLeft=10;spacingTop=3;container=1;collapsible=0;
```

| Group | fillColor |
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

These are the fills draw.io's Google Cloud sidebar uses (31.7.0). Nesting: project → VPC network (a logical group, titled with the network name) → region → subnetwork, with the cluster or instance group inside the subnetwork.

## Icons

Prefer `mxgraph.gcp2` for products: it takes `fillColor=#4285F4`, so the page stays one blue. Use `mxgraph.gcp3` (45 multicolor icons, mostly categories) only for what gcp2 lacks. Each gcp2 product draws as a white glyph on a blue hexagon:

```
shape=mxgraph.gcp2.compute_engine;fillColor=#4285F4;strokeColor=none;aspect=fixed;html=1;verticalLabelPosition=bottom;verticalAlign=top;align=center;fontSize=10;
```

`shape=mxgraph.gcp2.hexIcon;prIcon=compute_engine;` draws the same icon, but smaller inside its box. Use the bare stencil, as the template does, and size it like any other icon. Guessed image paths such as `img/lib/gcp2/Compute_Engine.svg` do not exist.

## Names to know

gcp2 is older than some products, and its names do not always match today's:

| Product | Name |
|---|---|
| GKE | `mxgraph.gcp2.container_engine` (or `mxgraph.gcp3.gke`) |
| Cloud Run | `mxgraph.gcp2.cloud_run` |
| Cloud Functions | `mxgraph.gcp2.cloud_functions` |
| Cloud SQL | `mxgraph.gcp2.cloud_sql` |
| AlloyDB | `mxgraph.gcp3.alloydb` (not in gcp2) |
| Firestore | `mxgraph.gcp2.cloud_firestore` |
| Memorystore | `mxgraph.gcp2.cloud_memorystore` |
| Pub/Sub | `mxgraph.gcp2.cloud_pubsub` |
| Cloud Storage | `mxgraph.gcp2.cloud_storage` |
| Cloud Load Balancing | `mxgraph.gcp2.cloud_load_balancing` |
| Cloud CDN, Cloud Armor, Cloud NAT | `mxgraph.gcp2.cloud_cdn`, `cloud_armor`, `cloud_nat` |
| Container Registry | `mxgraph.gcp2.container_registry` (Artifact Registry has no icon) |
| Users | `mxgraph.gcp2.users` |

Workloads inside GKE go in the cluster group as Kubernetes icons (`deployment.md`, Icons).
