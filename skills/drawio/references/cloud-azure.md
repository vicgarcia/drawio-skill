# Azure

Group styles, icons and names for Azure. The rules every provider shares (nesting, icon sizes, layout) are in `deployment.md`. The architecture format uses the icon paths here too.

Template: `templates/azure-deployment.drawio`. It covers subscription → resource group → virtual network → gateway, app and data subnets, with Front Door, Application Gateway, AKS, PostgreSQL, Cache for Redis, and Key Vault and a storage account beside the network.

## Groups

draw.io has no Azure group shapes. Draw each group as a plain rectangle with the group's 20px icon in its top-left corner, the look of Microsoft's reference architectures. Every group shares this base style; add one line from the table:

```
html=1;whiteSpace=wrap;container=1;collapsible=0;recursiveResize=0;verticalAlign=top;align=left;spacingLeft=30;spacingTop=4;fontSize=12;
```

| Group | Add | Corner icon `img/lib/azure2/…` |
|---|---|---|
| Subscription | `fillColor=none;strokeColor=#0078D4;fontColor=#0078D4;` | `general/Subscriptions.svg` |
| Resource group | `fillColor=none;strokeColor=#767676;dashed=1;fontColor=#505050;` | `general/Resource_Groups.svg` |
| Region | `fillColor=#F5F5F5;strokeColor=none;fontColor=#505050;spacingLeft=10;` | none |
| Virtual network | `fillColor=none;strokeColor=#0078D4;strokeWidth=2;fontColor=#0078D4;` | `networking/Virtual_Networks.svg` |
| Subnet | `fillColor=#F2F8FD;strokeColor=#0078D4;dashed=1;fontColor=#0078D4;` | `networking/Subnet.svg` |
| Availability zone | `fillColor=none;strokeColor=#767676;dashed=1;fontColor=#505050;spacingLeft=10;` | none |

The corner icon is a child of the group:

```xml
<mxCell id="vnet" value="Virtual network · 10.0.0.0/16" style="html=1;whiteSpace=wrap;container=1;collapsible=0;recursiveResize=0;verticalAlign=top;align=left;spacingLeft=30;spacingTop=4;fontSize=12;fillColor=none;strokeColor=#0078D4;strokeWidth=2;fontColor=#0078D4;" vertex="1" parent="rg">
  <mxGeometry x="200" y="50" width="560" height="340" as="geometry" />
</mxCell>
<mxCell id="vnet-icon" value="" style="image;aspect=fixed;html=1;image=img/lib/azure2/networking/Virtual_Networks.svg;" vertex="1" parent="vnet">
  <mxGeometry x="6" y="6" width="20" height="20" as="geometry" />
</mxCell>
```

Nesting: subscription → resource group → virtual network → subnet. A region group is only worth drawing when there are several regions; otherwise put the region in the subscription's title. Content inside a subnet starts 50px below its top edge.

## Icons

Azure icons are images, and keep their own colors:

```xml
<mxCell id="app" value="App Service" style="image;aspect=fixed;html=1;align=center;verticalLabelPosition=bottom;verticalAlign=top;fontSize=11;image=img/lib/azure2/app_services/App_Services.svg;" vertex="1" parent="1">
  <mxGeometry x="300" y="80" width="56" height="56" as="geometry" />
</mxCell>
```

Every path under `img/lib/azure2/` is in the index (`grep '^img/lib/azure2/' references/icon-index.txt | grep -i function`). Paths are case-sensitive. Some icons sit in several folders (`App_Services.svg` is under `app_services/`, `compute/` and `containers/`): any of them works. The older `mxgraph.azure`, `mxgraph.mscae` and `img/lib/mscae/` sets are a different, dated look.

## Names to know

Several products were renamed after the icon set was drawn:

| Product | Path under `img/lib/azure2/` |
|---|---|
| AKS | `compute/Kubernetes_Services.svg` |
| Container Apps | `other/Container_App_Environments.svg` |
| Container Instances | `containers/Container_Instances.svg` |
| Container Registry | `containers/Container_Registries.svg` |
| App Service | `app_services/App_Services.svg` |
| Functions | `compute/Function_Apps.svg` |
| Entra ID (formerly Azure AD) | `identity/Azure_Active_Directory.svg` |
| Azure Cache for Redis | `databases/Cache_Redis.svg` |
| Database for PostgreSQL, MySQL | `databases/Azure_Database_PostgreSQL_Server.svg`, `databases/Azure_Database_MySQL_Server.svg` |
| SQL Database | `databases/SQL_Database.svg` |
| Cosmos DB | `databases/Azure_Cosmos_DB.svg` |
| Storage account (Blob) | `storage/Storage_Accounts.svg` |
| Front Door | `networking/Front_Doors.svg` |
| Application Gateway | `networking/Application_Gateways.svg` |
| Load Balancer | `networking/Load_Balancers.svg` |
| API Management | `integration/API_Management_Services.svg` |
| Service Bus | `integration/Service_Bus.svg` |
| Event Hubs | `analytics/Event_Hubs.svg` |
| Key Vault | `security/Key_Vaults.svg` |
| Monitor, Application Insights | `management_governance/Monitor.svg`, `devops/Application_Insights.svg` |
| Users | `identity/Users.svg` |
