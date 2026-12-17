import sys
C={'client':100,'gw':270,'orders':440,'pay':610,'db':780,'kafka':950}
TOP=40; H=490
out=[]
A=out.append
A('<mxGraphModel>\n  <root>\n    <mxCell id="0" />\n    <mxCell id="1" parent="0" />')
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
LL='shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;dropTarget=0;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;size=40;fontSize=12;'
heads=[('client','<b>Customer</b><br><font style="font-size:10px">browser</font>','fillColor=#EDE9FE;strokeColor=#7C3AED;fontColor=#4C1D95;strokeWidth=1.5;'),
       ('gw','<b>API Gateway</b>','fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;'),
       ('orders','<b>Orders Service</b>','fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;'),
       ('pay','<b>Payments</b><br><font style="font-size:10px">external</font>','fillColor=#F1F5F9;strokeColor=#64748B;fontColor=#334155;strokeWidth=1.5;'),
       ('db','<b>Orders DB</b>','fillColor=#D1FAE5;strokeColor=#059669;fontColor=#064E3B;strokeWidth=1.5;'),
       ('kafka','<b>order-events</b>','fillColor=#FEF3C7;strokeColor=#D97706;fontColor=#78350F;strokeWidth=1.5;')]
# frame first so it sits behind
A('    <mxCell id="frame-alt" value="alt" style="shape=umlFrame;whiteSpace=wrap;html=1;width=44;height=22;fontSize=11;fontStyle=1;strokeColor=#94A3B8;fillColor=none;" vertex="1" parent="1">\n      <mxGeometry x="370" y="300" width="640" height="135" as="geometry" />\n    </mxCell>')
A('    <mxCell id="guard-ok" value="[authorized]" style="text;html=1;fontSize=10;fontColor=#475569;align=left;verticalAlign=middle;" vertex="1" parent="1">\n      <mxGeometry x="452" y="300" width="100" height="22" as="geometry" />\n    </mxCell>')
A('    <mxCell id="alt-divider" value="" style="html=1;endArrow=none;dashed=1;dashPattern=6 4;strokeColor=#94A3B8;" edge="1" parent="1">\n      <mxGeometry relative="1" as="geometry">\n        <mxPoint x="370" y="385" as="sourcePoint" />\n        <mxPoint x="1010" y="385" as="targetPoint" />\n      </mxGeometry>\n    </mxCell>')
A('    <mxCell id="guard-declined" value="[declined]" style="text;html=1;fontSize=10;fontColor=#475569;align=left;verticalAlign=middle;" vertex="1" parent="1">\n      <mxGeometry x="452" y="387" width="100" height="20" as="geometry" />\n    </mxCell>')
for cid,label,st in heads:
    x=C[cid]-60
    A(f'    <mxCell id="{cid}" value="{esc(label)}" style="{LL}{st}" vertex="1" parent="1">\n      <mxGeometry x="{x}" y="{TOP}" width="120" height="{H}" as="geometry" />\n    </mxCell>')
acts={'client':[(100,495)],'gw':[(105,485)],'orders':[(135,465)],'db':[(175,210),(320,340),(405,425)],'pay':[(240,285)],'kafka':[(350,370)]}
strokes={'client':'#7C3AED','gw':'#2563EB','orders':'#2563EB','db':'#059669','pay':'#64748B','kafka':'#D97706'}
for cid,spans in acts.items():
    for i,(y0,y1) in enumerate(spans):
        A(f'    <mxCell id="act-{cid}-{i+1}" value="" style="html=1;points=[];perimeter=orthogonalPerimeter;outlineConnect=0;targetShapes=umlLifeline;portConstraint=eastwest;fillColor=#ffffff;strokeColor={strokes[cid]};" vertex="1" parent="{cid}">\n      <mxGeometry x="55" y="{y0-TOP}" width="10" height="{y1-y0}" as="geometry" />\n    </mxCell>')
SYNC='html=1;verticalAlign=bottom;endArrow=block;endFill=1;endSize=6;fontSize=10;strokeColor=#334155;fontColor=#1E293B;'
RET='html=1;verticalAlign=bottom;endArrow=open;endSize=8;dashed=1;dashPattern=6 4;fontSize=10;strokeColor=#334155;fontColor=#1E293B;'
ASYNC='html=1;verticalAlign=bottom;endArrow=open;endSize=8;fontSize=10;strokeColor=#334155;fontColor=#1E293B;'
msgs=[('m1','client','gw',110,'POST /orders',SYNC),
      ('m2','gw','orders',140,'CreateOrder(cart)',SYNC),
      ('m3','orders','db',185,'INSERT order (pending)',SYNC),
      ('m4','db','orders',205,'order_id',RET),
      ('m5','orders','pay',250,'authorize(amount)',SYNC),
      ('m6','pay','orders',280,'auth_id / declined',RET),
      ('m7','orders','db',330,'UPDATE status=confirmed',SYNC),
      ('m8','orders','kafka',360,'OrderPlaced',ASYNC),
      ('m9','orders','db',415,'UPDATE status=failed',SYNC),
      ('m10','orders','gw',455,'201 Created / 402',RET),
      ('m11','gw','client',480,'201 Created / 402',RET)]
for mid,a,b,y,label,st in msgs:
    xa=C[a]+(5 if C[b]>C[a] else -5); xb=C[b]+(-5 if C[b]>C[a] else 5)
    A(f'    <mxCell id="{mid}" value="{esc(label)}" style="{st}" edge="1" parent="1">\n      <mxGeometry relative="1" as="geometry">\n        <mxPoint x="{xa}" y="{y}" as="sourcePoint" />\n        <mxPoint x="{xb}" y="{y}" as="targetPoint" />\n      </mxGeometry>\n    </mxCell>')
A('  </root>\n</mxGraphModel>')
open(sys.argv[1],'w').write('\n'.join(out)+'\n')
