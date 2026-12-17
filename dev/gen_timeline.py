import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
d=Doc()
X0,M,LW=200,150,170   # timeline start, px per month, track label width
def x(m,day=1): return round(X0+(m-1)*M+(day-1)/30*M)
months=['Jan','Feb','Mar','Apr','May','Jun']
tracks=[('infra','Infrastructure'),('app','Application'),('data','Data'),('release','Release')]
TOP,TH=60,80; bottom=TOP+TH*len(tracks)
d.v('title',title('Postgres 12 → 16 migration','2027 · orders platform'),'text;html=1;align=left;verticalAlign=top;fontSize=14;fontStyle=1;fontColor=#1E293B;',20,0,400,44)
for i,m in enumerate(months):
    d.v(f'm-{m}',m,'text;html=1;align=left;verticalAlign=middle;spacingLeft=8;fontSize=11;fontStyle=1;fontColor=#475569;',x(i+1),TOP-26,M,24)
for i in range(len(months)+1):
    d.c.append(f'''    <mxCell id="grid-{i}" value="" style="endArrow=none;html=1;strokeColor=#E2E8F0;" edge="1" parent="1">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="{x(i+1)}" y="{TOP-26}" as="sourcePoint" />
        <mxPoint x="{x(i+1)}" y="{bottom}" as="targetPoint" />
      </mxGeometry>
    </mxCell>''')
for i,(tid,name) in enumerate(tracks):
    y=TOP+TH*i
    d.v('t-'+tid,name,'rounded=0;html=1;align=left;verticalAlign=middle;spacingLeft=12;fontSize=12;fontStyle=1;fontColor=#334155;fillColor=%s;strokeColor=none;' % ('#F8FAFC' if i%2==0 else '#FFFFFF'),20,y,x(7)-20,TH)
tx=x(3,10)
d.c.append(f'''    <mxCell id="today" value="today" style="endArrow=none;html=1;strokeColor=#DC2626;dashed=1;dashPattern=4 4;fontSize=10;fontColor=#DC2626;labelBackgroundColor=#ffffff;" edge="1" parent="1">
      <mxGeometry x="-1" relative="1" as="geometry">
        <mxPoint x="{tx}" y="{TOP-30}" as="sourcePoint" />
        <mxPoint x="{tx}" y="{bottom+6}" as="targetPoint" />
        <mxPoint x="0" y="-8" as="offset" />
      </mxGeometry>
    </mxCell>''')
BAR=BOX.replace('arcSize=12','arcSize=30').replace('fontSize=12','fontSize=11')
def bar(id,track,text,tech,m0,d0,m1,d1,role='service'):
    i=[t for t,_ in tracks].index(track)
    d.v(id,label(text,tech),BAR+colors(role),x(m0,d0),TOP+TH*i+16,x(m1,d1)-x(m0,d0),48)
def milestone(id,track,text,m,day):
    i=[t for t,_ in tracks].index(track); cx=x(m,day)
    d.v(id,'',f'rhombus;html=1;{colors("problem")}',cx-12,TOP+TH*i+28,24,24)
    d.v(id+'-label',f'<b>{text}</b>','text;html=1;align=left;verticalAlign=middle;fontSize=11;fontColor=#7F1D1D;',cx+16,TOP+TH*i+28,140,24)
bar('provision','infra','Provision PG16','RDS · parameter groups',1,8,2,15)
bar('replicate','infra','Logical replication','pglogical · lag alarms',2,20,4,1)
bar('driver','app','Driver upgrade','pgx v5 · integration tests',1,15,2,28)
bar('dual','app','Dual reads in staging','shadow traffic · diff report',3,5,4,20)
bar('backfill','data','Backfill and verify','checksums per table',3,20,5,1,'store')
bar('freeze','release','Freeze','',5,1,5,12,'queue')
milestone('cutover','release','Cutover',5,15)
bar('decom','release','Decommission PG12','snapshot · delete',6,1,6,30,'external')
d.save(sys.argv[1])
