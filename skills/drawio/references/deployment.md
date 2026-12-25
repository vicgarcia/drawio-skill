# Deployment diagrams

Where a system runs, in the cloud provider's own look: the provider's groups nested from account down to subnet, holding the provider's icons, as in the AWS, Azure and Google Cloud architecture guides. Use it when the user wants the provider's look ("an AWS diagram") or the network layout itself. For a system's architecture in the house style with service icons in the boxes, use `architecture.md`; for addresses, routes and ports, the network recipe in `flow.md`.

This page holds what is the same on every provider. Read it, then the provider's page for its group styles, icons and names:

| Provider | Page | Groups | Icons | Template |
|---|---|---|---|---|
| AWS | `cloud-aws.md` | draw.io's AWS group shapes | `mxgraph.aws4` stencils: tiles for services, bare for resources | `aws-deployment` |
| Azure | `cloud-azure.md` | plain rectangles with the group's icon in the corner (draw.io has no Azure group shapes) | `img/lib/azure2/` images | `azure-deployment` |
| Google Cloud | `cloud-gcp.md` | flat tinted zones, no borders | `mxgraph.gcp2` stencils in one blue | `gcp-deployment` |
| Others | below | house zones | the platform's library from `icon-catalog.md` | none |

Icon names come from `icon-index.txt` (every name draw.io ships) and `icon-catalog.md` (how to write each kind). A wrong name fails silently, so copy names from the index.

## Groups

The providers use the same levels under different names, and nest them differently:

| Level | AWS | Azure | Google Cloud |
|---|---|---|---|
| Account | AWS Cloud (account) | Subscription, then resource group | Project |
| Region | Region | Region | Region |
| Network | VPC (regional) | Virtual network (regional) | VPC network (global) |
| Zone | Availability zone | Availability zone | Zone |
| Subnet | Subnet, inside one zone | Subnet, spans the region's zones | Subnetwork, spans the region's zones |

- **Nesting:** account → region → network → subnet. On AWS a subnet lives in one zone, so zones go between network and subnet. On Azure and Google Cloud a subnet spans zones, so leave zones out, or draw them inside a subnet when the spread across zones is the point. A Google Cloud VPC is global: draw it inside the project, with regions inside it.
- **Draw only the levels that carry information.** One region and one account can be a single group titled `orders-prod · us-east-1`.
- Groups are containers (`container=1;collapsible=0;`) with about 20px padding, and a child's coordinates are relative to its parent.
- Title groups with the name, then the detail: the account or project id, the region, the CIDR. Label subnets with their purpose and CIDR: `App subnet 10.0.10.0/24`.

## Icons

- Provider icons are bare: 48px inside the innermost group, 56px elsewhere, `aspect=fixed`.
- Put labels on the right (`labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;`) when the main flow runs top to bottom, since an edge leaving an icon's bottom would cross a label below it. Put them below when the flow runs left to right. A side branch then leaves the icon on the side without the label.
- Labels are fontSize 10–11, with the name bold and the technology on a second line, and the same layout for every icon on the page.
- Use one provider's current library per page, and never mix in its older sets.
- Workloads inside a managed Kubernetes cluster (EKS, AKS, GKE) are Kubernetes objects: use the Kubernetes icons from `icon-catalog.md`, bare, 48px, `fillColor=#326CE5`.
- A product with no icon (most self-hosted open source, SaaS) is a bare house box with its name and technology, sized like the icons around it.

## Layout

- On AWS, put zones side by side and stack the subnets inside each top to bottom: public, app, data. On Azure and Google Cloud the subnets are the tiers: stack them as full-width bands, top to bottom. The gap between groups is a routing corridor: 20px between zones, 40px between bands that a labeled edge crosses, so the label sits in the gap.
- A load balancer that spans zones goes in the network, centered on the gap between them, with edges leaving its left and right sides.
- Managed services outside the network (object storage, queues, secrets) go in a column beside it, on the side away from the labels, and edges reach them from the top or bottom, not through their labels.
- Users and the internet sit above the account group, with an edge entering the entry point (CDN, load balancer, gateway) from the top.
- Edges are drawn at `parent="1"` even when both ends are inside groups (`layout.md`, Container).
- Bare icons need more room than boxes: columns 220px apart, rows 150px (`layout.md`).

## Several providers, or on-premises

Give each provider, data center or office its own account-level group side by side, each in its own look: AWS groups and icons in one, Azure in the next. Put the links between them (VPN, interconnect, peering) in the gap, labeled with the link type. On-premises sites are house zones holding `mxgraph.networks2` icons or house boxes.

## Other platforms

Alibaba Cloud, IBM Cloud, OpenStack, SAP BTP and the network vendors have libraries too (`icon-catalog.md`). Draw them bare, 48–56px, label below, inside house zones titled with the account or site, following the layout above.
