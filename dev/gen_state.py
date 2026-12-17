import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
d=Doc()
ST='rounded=1;arcSize=30;whiteSpace=wrap;html=1;fontSize=12;fontStyle=1;'
INIT='ellipse;html=1;fillColor=#1E293B;strokeColor=none;'
FINAL='ellipse;shape=endState;html=1;fillColor=#1E293B;strokeColor=#1E293B;'
T=SYNC
d.v('start','',INIT,20,162,24,24)
d.v('pending','pending_payment',ST+colors('service'),130,144,170,60)
d.v('paid','paid',ST+colors('service'),430,144,170,60)
d.v('shipped','shipped',ST+colors('service'),730,144,170,60)
d.v('delivered','delivered',ST+colors('store'),1030,144,170,60)
d.v('end-ok','',FINAL,1300,160,28,28)
d.v('retrying','payment_failed',ST+colors('queue'),130,350,170,60)
d.v('cancelled','cancelled',ST+colors('problem'),430,350,170,60)
d.v('end-cancel','',FINAL,730,366,28,28)
d.e('t-start','checkout','start','pending')
d.e('t-paid','payment_succeeded','pending','paid')
d.e('t-shipped','label_printed<br>/ email tracking','paid','shipped')
d.e('t-delivered','carrier_delivered','shipped','delivered')
d.e('t-end-ok','','delivered','end-ok')
d.e('t-tracking','tracking_update / notify','shipped','shipped',extra=EX('t',0.3)+EN('t',0.7),points=[(781,104),(849,104)])
d.e('t-fail','payment_failed','pending','retrying',extra=EX('b',0.3)+EN('t',0.3),offset=(-48,0))
d.e('t-retry','retry [attempts &lt; 3]','retrying','pending',extra=EX('t',0.7)+EN('b',0.7),offset=(62,0))
d.e('t-give-up','[attempts = 3]','retrying','cancelled')
d.e('t-cancel','cancel / refund','paid','cancelled',extra=EX('b')+EN('t'))
d.e('t-end-cancel','','cancelled','end-cancel')
d.save(sys.argv[1])
