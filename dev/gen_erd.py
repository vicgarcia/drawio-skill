import sys
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
tables=[('users',40,[('PK','id','uuid'),('UQ','email','text'),('','name','text'),('','created_at','timestamptz')]),
        ('orders',360,[('PK','id','uuid'),('FK','user_id','uuid'),('','status','order_status'),('','total_cents','bigint'),('','created_at','timestamptz')]),
        ('order_items',680,[('PK FK','order_id','uuid'),('PK FK','product_id','uuid'),('','quantity','int'),('','unit_price_cents','bigint')]),
        ('products',1000,[('PK','id','uuid'),('UQ','sku','text'),('','name','text'),('','price_cents','bigint')])]
W=240; KW=50; RH=26; HEAD=30; Y=60
out=['<mxGraphModel>','  <root>','    <mxCell id="0" />','    <mxCell id="1" parent="0" />']
A=out.append
TABLE='shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;html=1;whiteSpace=wrap;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;swimlaneFillColor=#ffffff;fontSize=12;'
ROW='shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;top=0;left=0;right=0;bottom=0;html=1;'
CELL='shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;html=1;whiteSpace=wrap;fontSize=11;'
for name,x,cols in tables:
    h=HEAD+RH*len(cols)
    A(f'    <mxCell id="{name}" value="{name}" style="{TABLE}" vertex="1" parent="1">\n      <mxGeometry x="{x}" y="{Y}" width="{W}" height="{h}" as="geometry" />\n    </mxCell>')
    for i,(key,col,typ) in enumerate(cols):
        rid=f'{name}.{col}'
        last_pk = key.startswith('PK') and (i+1==len(cols) or not cols[i+1][0].startswith('PK'))
        A(f'    <mxCell id="{rid}" value="" style="{ROW}{"bottom=1;strokeColor=#2563EB;" if last_pk else ""}" vertex="1" parent="{name}">\n      <mxGeometry y="{HEAD+RH*i}" width="{W}" height="{RH}" as="geometry" />\n    </mxCell>')
        A(f'    <mxCell id="{rid}.key" value="{key}" style="{CELL}fontStyle=1;fontColor=#2563EB;fontSize=10;" vertex="1" parent="{rid}">\n      <mxGeometry width="{KW}" height="{RH}" as="geometry" />\n    </mxCell>')
        label=f'<b>{col}</b>' if key.startswith('PK') else col
        label+=f'&nbsp; <font color="#64748B">{typ}</font>'
        A(f'    <mxCell id="{rid}.name" value="{esc(label)}" style="{CELL}align=left;spacingLeft=4;" vertex="1" parent="{rid}">\n      <mxGeometry x="{KW}" width="{W-KW}" height="{RH}" as="geometry" />\n    </mxCell>')
REL='edgeStyle=entityRelationEdgeStyle;html=1;strokeColor=#475569;endArrow=ERmany;startArrow=ERmandOne;endFill=0;startFill=0;endSize=10;startSize=10;'
rels=[('r1','users.id','orders.user_id'),('r2','orders.id','order_items.order_id'),('r3','products.id','order_items.product_id')]
for rid,s,t in rels:
    A(f'    <mxCell id="{rid}" value="" style="{REL}" edge="1" parent="1" source="{s}" target="{t}">\n      <mxGeometry relative="1" as="geometry" />\n    </mxCell>')
A('  </root>'); A('</mxGraphModel>')
open(sys.argv[1],'w').write('\n'.join(out)+'\n')
