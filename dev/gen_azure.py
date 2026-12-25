import sys
from lib import Doc, EX, EN
# Azure deployment: subscription -> resource group -> VNet -> gateway, app and data subnets (cloud-azure.md)
G='html=1;whiteSpace=wrap;container=1;collapsible=0;recursiveResize=0;verticalAlign=top;align=left;spacingLeft=30;spacingTop=4;fontSize=12;'
SUB=G+'fillColor=none;strokeColor=#0078D4;fontColor=#0078D4;'
RG=G+'fillColor=none;strokeColor=#767676;dashed=1;fontColor=#505050;'
VNET=G+'fillColor=none;strokeColor=#0078D4;strokeWidth=2;fontColor=#0078D4;'
SN=G+'fillColor=#F2F8FD;strokeColor=#0078D4;dashed=1;fontColor=#0078D4;'
A='img/lib/azure2/'
ICON='image;aspect=fixed;html=1;fontSize=11;fontColor=#323130;labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;image='+A
EDGE='edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#605E5C;fontSize=10;fontColor=#323130;labelBackgroundColor=#ffffff;endArrow=block;endFill=1;endSize=6;'
d=Doc()
def group(id,val,style,icon,x,y,w,h,parent):
    d.v(id,val,style,x,y,w,h,parent=parent)
    d.v(id+'-icon','','image;aspect=fixed;html=1;image='+A+icon+';',6,6,20,20,parent=id)
def icon(id,name,tech,path,x,y,parent,s=56):
    d.v(id,f'<b>{name}</b><br>{tech}',ICON+path+';',x,y,s,s,parent=parent)

icon('users','Users','web and mobile','identity/Users.svg',632,30,'1')
group('sub','Subscription<br><span style="font-size:10px">orders-prod · East US</span>',SUB,'general/Subscriptions.svg',120,140,1100,780,'1')
group('rg','Resource group · rg-orders',RG,'general/Resource_Groups.svg',20,56,1060,704,'sub')
icon('fd','Front Door','orders-edge','networking/Front_Doors.svg',492,40,'rg')
group('vnet','Virtual network · 10.0.0.0/16',VNET,'networking/Virtual_Networks.svg',240,170,560,514,'rg')
group('sn-gw','Gateway subnet · 10.0.0.0/24',SN,'networking/Subnet.svg',20,46,520,110,'vnet')
group('sn-app','App subnet · 10.0.1.0/24',SN,'networking/Subnet.svg',20,196,520,120,'vnet')
group('sn-data','Data subnet · 10.0.2.0/24',SN,'networking/Subnet.svg',20,356,520,138,'vnet')
icon('agw','Application Gateway','WAF v2','networking/Application_Gateways.svg',232,36,'sn-gw')
icon('aks','AKS','orders-api, order-worker','compute/Kubernetes_Services.svg',232,40,'sn-app')
icon('pg','PostgreSQL','flexible server','databases/Azure_Database_PostgreSQL_Server.svg',170,62,'sn-data')
icon('redis','Cache for Redis','sessions, carts','databases/Cache_Redis.svg',350,62,'sn-data')
icon('kv','Key Vault','kv-orders','security/Key_Vaults.svg',60,250,'rg')
icon('st','Storage account','order receipts','storage/Storage_Accounts.svg',60,540,'rg')

d.e('e-users-fd','HTTPS','users','fd',EDGE)
d.e('e-fd-agw','HTTPS','fd','agw',EDGE,EX('b')+EN('t'),lx=-0.6)
d.e('e-agw-aks','HTTP','agw','aks',EDGE,EX('b')+EN('t'))
d.e('e-aks-pg','SQL :5432','aks','pg',EDGE,EX('b',0.3)+EN('t'),lx=0.8,points=[(648.8,702),(598,702)])
d.e('e-aks-redis','TLS :6380','aks','redis',EDGE,EX('b',0.7)+EN('t'),lx=0.8,points=[(671.2,702),(778,702)])
d.e('e-aks-kv','secrets','aks','kv',EDGE,EX('l',0.3)+EN('b'),lx=-0.5)
d.e('e-aks-st','blob','aks','st',EDGE,EX('l',0.7)+EN('t'),lx=-0.5)
d.save(sys.argv[1])
