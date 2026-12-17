# tiny helpers for writing templates (scratch tooling, not shipped)
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
R = {  # crisp palette: fill, stroke, font
 'person':('#EDE9FE','#7C3AED','#4C1D95'), 'frontend':('#CFFAFE','#0891B2','#164E63'),
 'service':('#DBEAFE','#2563EB','#1E3A8A'), 'store':('#D1FAE5','#059669','#064E3B'),
 'queue':('#FEF3C7','#D97706','#78350F'), 'external':('#F1F5F9','#64748B','#334155'),
 'problem':('#FEE2E2','#DC2626','#7F1D1D'),
}
def colors(role): f,s,c=R[role]; return f'fillColor={f};strokeColor={s};fontColor={c};strokeWidth=1.5;'
BOX='rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=12;'
PILL='rounded=1;arcSize=50;whiteSpace=wrap;html=1;fontSize=12;'
CYL='shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=12;fontSize=12;'
DIAMOND='rhombus;whiteSpace=wrap;html=1;fontSize=11;'
ZONE='rounded=1;arcSize=2;dashed=1;dashPattern=8 4;fillColor=none;strokeColor=#3B82F6;strokeWidth=1.5;verticalAlign=top;align=left;spacingLeft=12;spacingTop=4;fontStyle=1;fontSize=12;fontColor=#1D4ED8;html=1;whiteSpace=wrap;'
SYNC='edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#475569;fontSize=10;fontColor=#1E293B;labelBackgroundColor=#ffffff;endArrow=block;endFill=1;endSize=6;'
ASYNC=SYNC+'dashed=1;dashPattern=6 4;endArrow=open;endSize=8;'
FAIL=SYNC.replace('#475569','#DC2626')+'dashed=1;dashPattern=6 4;'
def label(name, tech=None):
    v=f'<b>{name}</b>'
    if tech: v+=f'<br><font style="font-size:10px" color="#475569">{tech}</font>'
    return v
class Doc:
    def __init__(s): s.c=[]
    def v(s,id,val,style,x,y,w,h,parent='1'):
        s.c.append(f'    <mxCell id="{id}" value="{esc(val)}" style="{style}" vertex="1" parent="{parent}">\n      <mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" />\n    </mxCell>')
    def e(s,id,val,src,tgt,style=SYNC,extra='',lx=None,points=None,offset=None):
        g=f'x="{lx}" ' if lx is not None else ''
        inner=''
        if points: inner='\n        <Array as="points">\n'+''.join(f'          <mxPoint x="{x}" y="{y}" />\n' for x,y in points)+'        </Array>\n      '
        if offset: inner+=f'\n        <mxPoint x="{offset[0]}" y="{offset[1]}" as="offset" />\n      '
        if inner: geo=f'<mxGeometry {g}relative="1" as="geometry">{inner}</mxGeometry>'
        else: geo=f'<mxGeometry {g}relative="1" as="geometry" />'
        s.c.append(f'    <mxCell id="{id}" value="{esc(val)}" style="{style}{extra}" edge="1" parent="1" source="{src}" target="{tgt}">\n      {geo}\n    </mxCell>')
    def person(s,id,name,tech,x,y,w=150,h=60):
        s.v(id,label(name,tech),PILL+colors('person')+'container=1;collapsible=0;spacingLeft=24;',x,y,w,h)
        s.v(id+'-glyph','','shape=actor;html=1;fillColor=#7C3AED;strokeColor=none;',16,(h-28)//2,22,28,parent=id)
    def save(s,path):
        open(path,'w').write('<mxGraphModel>\n  <root>\n    <mxCell id="0" />\n    <mxCell id="1" parent="0" />\n'+'\n'.join(s.c)+'\n  </root>\n</mxGraphModel>\n')

EX=lambda side,f=0.5: {'r':f'exitX=1;exitY={f};','l':f'exitX=0;exitY={f};','b':f'exitX={f};exitY=1;','t':f'exitX={f};exitY=0;'}[side]+'exitDx=0;exitDy=0;'
EN=lambda side,f=0.5: {'r':f'entryX=1;entryY={f};','l':f'entryX=0;entryY={f};','b':f'entryX={f};entryY=1;','t':f'entryX={f};entryY=0;'}[side]+'entryDx=0;entryDy=0;'

def save_pages(path, pages):
    out=['<mxfile>']
    for pid,name,doc in pages:
        out.append(f'  <diagram id="{pid}" name="{esc(name)}">\n    <mxGraphModel>\n      <root>\n        <mxCell id="0" />\n        <mxCell id="1" parent="0" />')
        out += ['    '+c.replace('\n','\n    ') for c in doc.c]
        out.append('      </root>\n    </mxGraphModel>\n  </diagram>')
    out.append('</mxfile>')
    open(path,'w').write('\n'.join(out)+'\n')

LL='shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;dropTarget=0;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;size=40;fontSize=12;'
MSG={'sync':'html=1;verticalAlign=bottom;endArrow=block;endFill=1;endSize=6;fontSize=10;strokeColor=#334155;fontColor=#1E293B;',
     'ret':'html=1;verticalAlign=bottom;endArrow=open;endSize=8;dashed=1;dashPattern=6 4;fontSize=10;strokeColor=#334155;fontColor=#1E293B;',
     'async':'html=1;verticalAlign=bottom;endArrow=open;endSize=8;fontSize=10;strokeColor=#334155;fontColor=#1E293B;'}
def sequence(d, parts, acts, msgs, frames=(), top=40, height=500, gap=170, x0=100):
    """parts: [(id,label_html,role)], acts: {id:[(y0,y1)]}, msgs: [(id,src,dst,y,label,kind)],
    frames: [(id,kind,x,y,w,h,[(guard,y)],[divider_y])]"""
    C={pid:x0+i*gap for i,(pid,_,_) in enumerate(parts)}
    for fid,kind,x,y,w,h,guards,divs in frames:
        d.v(fid,kind,'shape=umlFrame;whiteSpace=wrap;html=1;width=%d;height=22;fontSize=11;fontStyle=1;strokeColor=#94A3B8;fillColor=none;' % (max(44,len(kind)*9+16)),x,y,w,h)
        for i,(g,gx,gy) in enumerate(guards):
            d.v(f'{fid}-guard-{i}',g,'text;html=1;fontSize=10;fontColor=#475569;align=left;verticalAlign=middle;',gx,gy,220,20)
        for i,dy in enumerate(divs):
            d.c.append(f'    <mxCell id="{fid}-div-{i}" value="" style="html=1;endArrow=none;dashed=1;dashPattern=6 4;strokeColor=#94A3B8;" edge="1" parent="1">\n      <mxGeometry relative="1" as="geometry">\n        <mxPoint x="{x}" y="{dy}" as="sourcePoint" />\n        <mxPoint x="{x+w}" y="{dy}" as="targetPoint" />\n      </mxGeometry>\n    </mxCell>')
    for pid,lab,role in parts:
        d.v(pid,lab,LL+colors(role),C[pid]-60,top,120,height)
    for pid,spans in acts.items():
        for i,(y0,y1) in enumerate(spans):
            d.v(f'act-{pid}-{i+1}','',f'html=1;points=[];perimeter=orthogonalPerimeter;outlineConnect=0;targetShapes=umlLifeline;portConstraint=eastwest;fillColor=#ffffff;strokeColor={R[dict((p,r) for p,_,r in parts)[pid]][1]};',55,y0-top,10,y1-y0,parent=pid)
    for mid,a,b,y,lab,kind in msgs:
        r=C[b]>C[a]
        xa=C[a]+(5 if r else -5); xb=C[b]+(-5 if r else 5)
        d.c.append(f'    <mxCell id="{mid}" value="{esc(lab)}" style="{MSG[kind]}" edge="1" parent="1">\n      <mxGeometry relative="1" as="geometry">\n        <mxPoint x="{xa}" y="{y}" as="sourcePoint" />\n        <mxPoint x="{xb}" y="{y}" as="targetPoint" />\n      </mxGeometry>\n    </mxCell>')
    return C

# network devices (gateways, routers, load balancers, VPN) and config objects
R['network']=('#E0E7FF','#4F46E5','#312E81')
R['config']=('#F8FAFC','#64748B','#334155')
HEX='shape=hexagon;perimeter=hexagonPerimeter2;fixedSize=1;size=14;whiteSpace=wrap;html=1;fontSize=12;'
CLOUD='ellipse;shape=cloud;whiteSpace=wrap;html=1;fontSize=12;'
QUEUE=CYL+'direction=south;'
NOTE='shape=note;size=14;whiteSpace=wrap;html=1;fontSize=10;align=left;verticalAlign=top;spacingLeft=8;spacingTop=4;fillColor=#FFFBEB;strokeColor=#D97706;fontColor=#78350F;'
ZONE_R=ZONE.replace('align=left;spacingLeft=12;','align=right;spacingRight=12;')
ZONE_GRAY=ZONE.replace('strokeColor=#3B82F6','strokeColor=#64748B').replace('fontColor=#1D4ED8','fontColor=#334155')
def subnet(kind):  # tinted zones for network segments
    f,s,c={'public':('#F0FDF4','#16A34A','#14532D'),'private':('#EFF6FF','#3B82F6','#1E3A8A'),'isolated':('#F8FAFC','#64748B','#334155')}[kind]
    return ZONE.replace('fillColor=none;',f'fillColor={f};').replace('strokeColor=#3B82F6',f'strokeColor={s}').replace('fontColor=#1D4ED8',f'fontColor={c}').replace('dashed=1;dashPattern=8 4;','')
def title(name, sub):  # two-line zone title: bold name, plain detail
    return f'{name}<br><span style="font-weight:normal;font-size:10px">{sub}</span>'
def c4(name, kind, desc):  # C4 element: name, [kind: tech], description
    return f'<b>{name}</b><br><font style="font-size:10px" color="#475569">[{kind}]</font><br><br><font style="font-size:10px">{desc}</font>'
K8S='aspect=fixed;html=1;dashed=0;fillColor={c};strokeColor=#ffffff;shape=mxgraph.kubernetes.icon2;prIcon={k};'
def kind(d, id, k, name, tech, role, x, y, w=190, h=60, shape=BOX):
    """house-style node with a Kubernetes kind icon at the left, like the person pill"""
    d.v(id, label(name, tech), shape+colors(role)+'container=1;collapsible=0;spacingLeft=34;', x, y, w, h)
    d.v(id+'-icon', '', K8S.format(c=R[role][1], k=k), 12, (h-32)//2, 32, 32, parent=id)

# architecture format: a house box with any icon at the left. Stencils take the role's stroke color;
# image icons (image=img/lib/...) keep their own colors.
def icon_style(icon, role):
    if icon.startswith('img/'): return f'aspect=fixed;html=1;image;image={icon};'
    return f'aspect=fixed;html=1;shape={icon};fillColor={R[role][1]};strokeColor=none;'
def icon_box(d, id, icon, name, tech, role, x, y, w=210, h=60, shape=BOX, parent='1'):
    d.v(id, label(name, tech), shape+colors(role)+'container=1;collapsible=0;spacingLeft=34;', x, y, w, h, parent=parent)
    if icon.startswith('mxgraph.kubernetes.'):
        st = K8S.format(c=R[role][1], k=icon.split('.')[-1])
    else:
        st = icon_style(icon, role)
    d.v(id+'-icon', '', st, 12, (h-32)//2, 32, 32, parent=id)
def legend(d, x, y, roles, edges=('sync', 'async')):
    """roles: [(role, text)]; one swatch each, then a short line per edge style"""
    names = {'person': 'Person', 'frontend': 'Frontend', 'service': 'Service', 'store': 'Data store', 'queue': 'Queue / topic',
             'external': 'External', 'network': 'Network', 'config': 'Config', 'problem': 'Failure'}
    w = 12 + len(roles)*94 + len(edges)*92
    d.v('legend', '', 'rounded=1;arcSize=8;html=1;fillColor=#FFFFFF;strokeColor=#CBD5E1;container=1;collapsible=0;', x, y, w, 50)
    for i, role in enumerate(roles):
        d.v('lg-'+role, names[role], BOX.replace('fontSize=12;', '')+colors(role)+'fontSize=10;'+('arcSize=50;' if role == 'person' else ''), 12+i*94, 12, 84, 26, parent='legend')
    ex = 12 + len(roles)*94 + 6
    for kind in edges:
        st = (ASYNC if kind == 'async' else SYNC).replace('edgeStyle=orthogonalEdgeStyle;rounded=1;', '')
        d.c.append(f'    <mxCell id="lg-{kind}" value="" style="{st}" edge="1" parent="legend">\n      <mxGeometry relative="1" as="geometry">\n        <mxPoint x="{ex}" y="25" as="sourcePoint" />\n        <mxPoint x="{ex+44}" y="25" as="targetPoint" />\n      </mxGeometry>\n    </mxCell>')
        d.v(f'lg-{kind}-label', kind, 'text;html=1;fontSize=10;fontColor=#334155;align=left;verticalAlign=middle;', ex+48, 12, 40, 26, parent='legend')
        ex += 92
