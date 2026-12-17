import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
d=Doc()
BAND='rounded=1;arcSize=6;html=1;whiteSpace=wrap;align=left;verticalAlign=middle;spacingLeft=16;fontSize=12;fontStyle=1;fillColor=#F8FAFC;strokeColor=#CBD5E1;fontColor=#334155;'
layers=[('products','Products','frontend',[('Storefront','Next.js'),('Mobile app','React Native'),('Admin console','React')]),
        ('platform','Platform services','service',[('Identity','Go · OIDC'),('Orders','Go'),('Payments','Python'),('Notifications','Node')]),
        ('runtime','Runtime','network',[('Kubernetes','EKS 1.31'),('Service mesh','Istio'),('Event bus','Kafka · MSK'),('Delivery','Argo CD')]),
        ('data','Data','store',[('Relational','PostgreSQL · RDS'),('Cache','Redis'),('Lake','S3 · Iceberg'),('Search','OpenSearch')]),
        ('infra','Infrastructure','external',[('Network','VPC · CloudFront'),('Compute','EC2 · Graviton'),('Keys','KMS'),('Accounts','AWS Organizations')])]
W,BH,G,TW,TILE=1000,96,14,170,180
for i,(lid,name,role,tiles) in enumerate(layers):
    y=20+i*(BH+G)
    d.v('band-'+lid,name,BAND,20,y,W,BH)
    for j,(n,t) in enumerate(tiles):
        d.v(f'{lid}-{j}',label(n,t),BOX+colors(role)+('dashed=1;' if role=='external' else ''),20+TW+j*(TILE+20),y+18,TILE,60)
H=len(layers)*(BH+G)-G
for k,(cid,name,items) in enumerate([('obs','Observability','OpenTelemetry<br>Grafana · Loki<br>PagerDuty'),('sec','Security','SSO · Okta<br>Vault<br>Snyk · Trivy')]):
    d.v(cid,f'<b>{name}</b><br><br><font style="font-size:10px" color="#475569">{items}</font>',BOX.replace('arcSize=12','arcSize=6')+colors('config')+'verticalAlign=middle;',20+W+20+k*150,20,130,H)
d.save(sys.argv[1])
