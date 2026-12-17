import sys
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
G='points=[];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;verticalAlign=top;align=left;spacingLeft=30;dashed=0;'
CLOUD=G+'grIcon=mxgraph.aws4.group_aws_cloud_alt;strokeColor=#232F3E;fillColor=none;fontColor=#232F3E;'
REGION=G+'grIcon=mxgraph.aws4.group_region;strokeColor=#00A4A6;fillColor=none;fontColor=#147EBA;dashed=1;'
VPC=G+'grIcon=mxgraph.aws4.group_vpc2;strokeColor=#8C4FFF;fillColor=none;fontColor=#AAB7B8;'
PUB=G+'grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#7AA116;fillColor=#F2F6E8;fontColor=#248814;'
PRIV=G+'grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#00A4A6;fillColor=#E6F6F7;fontColor=#147EBA;'
AZ='fillColor=none;strokeColor=#147EBA;dashed=1;verticalAlign=top;align=center;fontStyle=0;fontColor=#147EBA;fontSize=12;whiteSpace=wrap;html=1;container=1;collapsible=0;'
LBL_RIGHT='labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;'
LBL_BELOW='verticalLabelPosition=bottom;verticalAlign=top;align=center;'
def res(icon,color,lbl=LBL_RIGHT): return f'sketch=0;outlineConnect=0;fontColor=#232F3E;fillColor={color};strokeColor=#ffffff;dashed=0;html=1;fontSize=11;aspect=fixed;{lbl}shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.{icon};'
def shp(shape,color,lbl=LBL_RIGHT): return f'sketch=0;outlineConnect=0;fontColor=#232F3E;fillColor={color};strokeColor=none;dashed=0;html=1;fontSize=11;aspect=fixed;{lbl}shape=mxgraph.aws4.{shape};'
cells=[]
def V(id,val,style,parent,x,y,w,h): cells.append(f'    <mxCell id="{id}" value="{esc(val)}" style="{style}" vertex="1" parent="{parent}">\n      <mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" />\n    </mxCell>')
def E(id,val,s,t,extra='',lx=None):
    st='edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#545B64;fontSize=10;fontColor=#232F3E;labelBackgroundColor=#ffffff;endArrow=block;endFill=1;endSize=6;'+extra
    cells.append(f'    <mxCell id="{id}" value="{esc(val)}" style="{st}" edge="1" parent="1" source="{s}" target="{t}">\n      <mxGeometry {f'x="{lx}" ' if lx is not None else ''}relative="1" as="geometry" />\n    </mxCell>')
V('users','Users',shp('users','#232F3E',LBL_RIGHT),'1',532,30,56,56)
V('cloud','AWS Cloud',CLOUD,'1',160,140,1000,660)
V('region','us-east-1',REGION,'cloud',20,40,960,600)
V('vpc','VPC 10.0.0.0/16',VPC,'region',20,40,720,540)
for az,ax,cidr in (('a',20,0),('b',370,1)):
    V(f'az-{az}',f'Availability Zone {az}',AZ,'vpc',ax,40,330,480)
    V(f'pub-{az}',f'Public subnet 10.0.{cidr}.0/24',PUB,f'az-{az}',15,35,300,120)
    V(f'priv-{az}',f'App subnet 10.0.{10+cidr}.0/24',PRIV,f'az-{az}',15,175,300,130)
    V(f'data-{az}',f'Data subnet 10.0.{20+cidr}.0/24',PRIV,f'az-{az}',15,325,300,130)
    V(f'nat-{az}','NAT gateway',shp('nat_gateway','#8C4FFF',LBL_BELOW),f'pub-{az}',30 if az=='a' else 222,35,48,48)
    V(f'ecs-{az}','<b>orders-api</b><br>ECS Fargate task',res('fargate','#ED7100'),f'priv-{az}',126,45,48,48)
V('rds-p','<b>RDS PostgreSQL</b><br>primary',res('rds','#C925D1'),'data-a',126,45,48,48)
V('rds-s','<b>RDS PostgreSQL</b><br>standby',res('rds','#C925D1'),'data-b',126,45,48,48)
V('alb','Application Load Balancer',shp('application_load_balancer','#8C4FFF',LBL_BELOW),'vpc',332,100,56,56)
V('s3','<b>S3</b><br>order receipts',res('s3','#7AA116',LBL_BELOW),'region',820,255,56,56)
E('e-users-alb','HTTPS','users','alb')
E('e-alb-ecs-a','','alb','ecs-a','exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;')
E('e-alb-ecs-b','','alb','ecs-b','exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;')
E('e-ecs-a-rds','SQL :5432','ecs-a','rds-p',lx=-0.5)
E('e-ecs-b-rds','','ecs-b','rds-p','exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;')
E('e-rds-repl','sync replication','rds-p','rds-s','dashed=1;dashPattern=6 4;endArrow=open;endSize=8;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=1;entryDx=0;entryDy=0;')
E('e-ecs-b-s3','gateway endpoint','ecs-b','s3','exitX=1;exitY=0;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;')
out=['<mxGraphModel>','  <root>','    <mxCell id="0" />','    <mxCell id="1" parent="0" />']+cells+['  </root>','</mxGraphModel>']
open(sys.argv[1],'w').write('\n'.join(out)+'\n')
