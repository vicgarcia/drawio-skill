import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
d=Doc()
STREAM=ASYNC
cols=[('src','Sources',20),('ing','Ingest',290),('sto','Storage',560),('tr','Transform',830),('srv','Serve',1100)]
for zid,name,x in cols: d.v('zone-'+zid,name,ZONE,x,20,210,440)
X={z:x+20 for z,_,x in cols}
SVC=BOX+colors('service')
# row 1 batch (y 100), row 2 streaming (y 230), row 3 events (y 350)
d.v('stripe',label('Stripe','billing API · external'),BOX+colors('external')+'dashed=1;',X['src'],100,170,60)
d.v('orders-db',label('orders-db','PostgreSQL · OLTP'),CYL+colors('store'),X['src']+5,215,160,90)
d.v('apps',label('Web & mobile apps','Segment SDK'),BOX+colors('frontend'),X['src'],350,170,60)
d.v('airbyte',label('Batch sync','Airbyte · hourly'),SVC,X['ing'],100,170,60)
d.v('cdc',label('Change capture','Debezium · Kafka Connect'),SVC,X['ing'],230,170,60)
d.v('raw',label('Raw (bronze)','S3 · Iceberg tables'),CYL+colors('store'),X['sto']+5,85,160,90)
d.v('kafka',label('events','Kafka · 7-day retention'),QUEUE+colors('queue'),X['sto'],340,170,80)
d.v('dbt',label('Clean & model','dbt · Spark · Airflow hourly'),SVC,X['tr'],100,170,60)
d.v('flink',label('Fraud scoring','Flink · streaming'),SVC,X['tr'],230,170,60)
d.v('wh',label('Warehouse (gold)','Snowflake · marts'),CYL+colors('store'),X['srv']+5,85,160,90)
d.v('features',label('Feature store','Redis · risk scores'),CYL+colors('store'),X['srv']+5,215,160,90)
d.v('bi',label('Dashboards','Looker'),BOX+colors('frontend'),1400,100,170,60)
d.v('checkout',label('checkout-api','Go · reads scores'),SVC,1400,230,170,60)
d.e('e-stripe-airbyte','REST','stripe','airbyte')
d.e('e-airbyte-raw','load','airbyte','raw',extra=EX('r')+EN('l'))
d.e('e-db-cdc','WAL','orders-db','cdc',style=STREAM)
d.e('e-cdc-kafka','cdc.orders','cdc','kafka',style=STREAM,extra=EX('r')+'entryX=0;entryY=0.7;entryDx=0;entryDy=0;',lx=-0.68)
d.e('e-apps-kafka','clickstream','apps','kafka',style=STREAM,extra=EX('r')+'entryX=0.5;entryY=1;entryDx=0;entryDy=0;')
d.e('e-kafka-raw','sink','kafka','raw',style=STREAM,extra='exitX=0;exitY=0.3;exitDx=0;exitDy=0;'+EN('b',0.71))
d.e('e-kafka-flink','','kafka','flink',style=STREAM,extra='exitX=0.5;exitY=0;exitDx=0;exitDy=0;'+EN('b'))
d.e('e-raw-dbt','','raw','dbt',extra=EX('r')+EN('l'))
d.e('e-dbt-wh','','dbt','wh',extra=EX('r')+EN('l'))
d.e('e-flink-features','scores','flink','features',style=STREAM,extra=EX('r')+EN('l'))
d.e('e-wh-bi','SQL','wh','bi',extra=EX('r')+EN('l'))
d.e('e-features-checkout','RESP','features','checkout',extra=EX('r')+EN('l'))
# legend
d.c.append('''    <mxCell id="lg-batch" value="batch" style="%sendArrow=block;labelPosition=right;align=left;spacingLeft=6;" edge="1" parent="1">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="1400" y="370" as="sourcePoint" />
        <mxPoint x="1450" y="370" as="targetPoint" />
      </mxGeometry>
    </mxCell>''' % SYNC.replace('labelBackgroundColor=#ffffff;',''))
d.c.append('''    <mxCell id="lg-stream" value="stream" style="%slabelPosition=right;align=left;spacingLeft=6;" edge="1" parent="1">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="1400" y="400" as="sourcePoint" />
        <mxPoint x="1450" y="400" as="targetPoint" />
      </mxGeometry>
    </mxCell>''' % ASYNC.replace('labelBackgroundColor=#ffffff;',''))
d.save(sys.argv[1])
