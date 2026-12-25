import sys
from lib import Doc, EX, EN, K8S
# Google Cloud deployment: project -> VPC network -> region -> subnetwork -> GKE cluster (cloud-gcp.md)
Z='shape=rect;strokeColor=none;shadow=0;gradientColor=none;fontColor=#757575;align=left;verticalAlign=top;html=1;fontSize=10;spacingLeft=10;spacingTop=3;container=1;collapsible=0;'
FILL={'project':'#F6F6F6','logical':'#E3F2FD','region':'#ECEFF1','subnet':'#EDE7F6','cluster':'#FCE4EC'}
RIGHT='labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;'
GCP='aspect=fixed;html=1;fillColor=#4285F4;strokeColor=none;fontSize=11;fontColor=#3C4043;'+RIGHT+'shape=mxgraph.gcp2.'
KIND=K8S.replace('{c}','#326CE5')+'fontSize=10;fontColor=#3C4043;'+RIGHT
EDGE='edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#5F6368;fontSize=10;fontColor=#3C4043;labelBackgroundColor=#ffffff;endArrow=block;endFill=1;endSize=6;'
ASYNC=EDGE+'dashed=1;dashPattern=6 4;endArrow=open;endSize=8;'
d=Doc()
def zone(id,val,kind,x,y,w,h,parent): d.v(id,val,Z+f'fillColor={FILL[kind]};',x,y,w,h,parent=parent)
def icon(id,name,tech,shape,x,y,parent,s=56): d.v(id,f'<b>{name}</b><br>{tech}',GCP+shape+';',x,y,s,s,parent=parent)
def kind(id,name,tech,k,x,y,parent): d.v(id,f'<b>{name}</b><br>{tech}',KIND.replace('{k}',k),x,y,48,48,parent=parent)

icon('users','Users','web and mobile','users',628,30,'1')
zone('project','Project · acme-orders-prod','project',120,140,1100,740,'1')
icon('lb','Cloud Load Balancing','global HTTPS','cloud_load_balancing',508,40,'project')
zone('vpc','VPC network · orders-vpc','logical',240,170,600,530,'project')
zone('region','Region · us-central1','region',20,36,560,474,'vpc')
zone('subnet','Subnetwork · orders-subnet · 10.10.0.0/20','subnet',20,36,520,292,'region')
zone('gke','GKE cluster · orders-gke','cluster',20,32,480,240,'subnet')
kind('svc','orders-api','Service','svc',212,44,'gke')
kind('api','orders-api','Deployment · 3 pods','deploy',212,150,'gke')
icon('sql','Cloud SQL','PostgreSQL 16','cloud_sql',150,378,'region')
icon('redis','Memorystore','Redis · sessions','cloud_memorystore',330,378,'region')
icon('pubsub','Pub/Sub','order-events','cloud_pubsub',40,300,'project')
icon('gcs','Cloud Storage','order receipts','cloud_storage',40,620,'project')

d.e('e-users-lb','HTTPS','users','lb',EDGE)
d.e('e-lb-svc','HTTPS','lb','svc',EDGE,EX('b')+EN('t'),lx=-0.6)
d.e('e-svc-api','','svc','api',EDGE,EX('b')+EN('t'))
d.e('e-api-sql','SQL :5432','api','sql',EDGE,EX('b',0.3)+EN('t'),lx=0.8,points=[(646.4,700),(558,700)])
d.e('e-api-redis','RESP :6379','api','redis',EDGE,EX('b',0.7)+EN('t'),lx=0.8,points=[(665.6,700),(738,700)])
d.e('e-api-pubsub','publish','api','pubsub',ASYNC,EX('l',0.3)+EN('b'),lx=-0.5)
d.e('e-api-gcs','objects','api','gcs',EDGE,EX('l',0.7)+EN('t'),lx=-0.5)
d.save(sys.argv[1])
