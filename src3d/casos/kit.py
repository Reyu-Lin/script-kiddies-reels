# Toy-diorama kit for Cycles stills. x right, z up, camera looks along +y; people face -y at angle 0.
import bpy, bmesh, math, random
from mathutils import Matrix, Vector
S=[Matrix()]; M={}; COL=None
FONT='/root/.fonts/BigShoulders-Bold.ttf'
class at:
    def __init__(s,x=0,y=0,z=0,r=0,k=1,m=None): s.m=(m or Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(r),4,'Z')@Matrix.Scale(k,4))
    def __enter__(s): S.append(S[-1]@s.m)
    def __exit__(s,*a): S.pop()
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); S[:]=[Matrix()]; random.seed(4)
def lin(h): h=h.lstrip('#'); h=h if len(h)==6 else ''.join(q*2 for q in h); return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in (0,2,4))
def mat(c,rough=.62,em=0,metal=0,bump=0):
    k=(c,rough,em,metal,bump)
    if k in M: return M[k]
    m=bpy.data.materials.new(c); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=(*lin(c),1); b.inputs['Emission Strength'].default_value=em
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bump; t.inputs['Detail'].default_value=4; u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.25; u.inputs['Distance'].default_value=.02
        co=n.nodes.new('ShaderNodeTexCoord'); n.links.new(co.outputs['Object'],t.inputs['Vector']); n.links.new(t.outputs[0],u.inputs['Height']); n.links.new(u.outputs[0],b.inputs['Normal'])
        r=n.nodes.new('ShaderNodeMixRGB'); r.blend_type='MULTIPLY'; r.inputs[0].default_value=.25; r.inputs[1].default_value=(*lin(c),1); n.links.new(t.outputs[0],r.inputs[2]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    M[k]=m; return m
def tomat(m): return mat(m) if isinstance(m,str) else m
def link(d,m,loc=None):
    o=bpy.data.objects.new('o',d); bpy.context.scene.collection.objects.link(o); o.matrix_world=S[-1]@(loc or Matrix())
    if m is not None: d.materials.append(tomat(m))
    return o
def fin(bm,m,loc=None,smooth=True,bev=0,seg=3):
    d=bpy.data.meshes.new('m'); bm.to_mesh(d); bm.free()
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    o=link(d,m,loc)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=seg; q.limit_method='ANGLE'; q.harden_normals=True
    return o
def box(x,y,z,w,d,h,m,bev=.015,rot=(0,0,0)):
    "centre x,y; z is the bottom"
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts)
    R=Matrix.Rotation(math.radians(rot[2]),4,'Z')@Matrix.Rotation(math.radians(rot[1]),4,'Y')@Matrix.Rotation(math.radians(rot[0]),4,'X')
    return fin(bm,m,Matrix.Translation((x,y,z+h/2))@R,bev>0,min(bev,.45*min(w,d,h)))
def sph(x,y,z,r,m,s=(1,1,1),cut=None,rot=(0,0,0),thick=0):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=24,radius=r)
    if cut: bmesh.ops.delete(bm,geom=[v for v in bm.verts if cut(v.co/r)],context='VERTS')
    bmesh.ops.scale(bm,vec=s,verts=bm.verts)
    from mathutils import Euler
    o=fin(bm,m,Matrix.Translation((x,y,z))@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4())
    if thick: q=o.modifiers.new('s','SOLIDIFY'); q.thickness=thick; q.offset=1; b=o.modifiers.new('b','BEVEL'); b.width=thick*.4; b.segments=2
    return o
def cyl(x,y,z,r,h,m,r2=None,bev=.01,rot=(0,0,0),n=36):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
    from mathutils import Euler
    return fin(bm,m,Matrix.Translation((x,y,z+h/2))@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4(),True,min(bev,.4*h,.6*r))
def tube(pts,r,m,smooth=True,cyclic=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; c.resolution_u=10
    if smooth:
        s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
        for p,q in zip(s.bezier_points,pts): p.co=q; p.handle_left_type=p.handle_right_type='AUTO'
    else:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1)
        for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=cyclic; return link(c,m)
def limb(pts,r,m):
    tube(pts,r,m); [sph(*p,r*1.0,m) for p in (pts[0],pts[-1])]
def text(s,x,y,z,size,m,rot=(90,0,0),ext=.004,al='CENTER'):
    from mathutils import Euler
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x=al; c.align_y='CENTER'; c.font=bpy.data.fonts.load(FONT,check_existing=True)
    return link(c,m,Matrix.Translation((x,y,z))@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4())
def area(x,y,z,size,power,col,to=None,spread=180,sy=None):
    d=bpy.data.lights.new('l','AREA'); d.size=size; d.energy=power; d.color=lin(col); d.spread=math.radians(spread)
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new('l',d); bpy.context.scene.collection.objects.link(o); p=S[-1]@Vector((x,y,z)); q=S[-1]@Vector(to or (x,y,z-1)); o.matrix_world=Matrix.Translation(p)@(q-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); return o
def point(x,y,z,power,col,r=.06):
    d=bpy.data.lights.new('l','POINT'); d.energy=power; d.color=lin(col); d.shadow_soft_size=r; o=bpy.data.objects.new('l',d); bpy.context.scene.collection.objects.link(o); o.matrix_world=Matrix.Translation(S[-1]@Vector((x,y,z))); return o
# ---- people -------------------------------------------------------------
SK=['#e8b590','#c98d63','#8a5a3c','#f0c6a6','#a8714c']
def person(top='#4a6fa5',leg='#2f3b52',skin=SK[0],hair='#3a2518',style='short',pose='sit',hands=None,look=0,tilt=0,shoe='#e9e4da',brow=0,glasses=None,sleeve=None,mouth=1,extra=None,belly=1,gloves=(None,None)):
    sit=pose=='sit'; h=.5; 
    for s in (-1,1):
        if sit: limb([(s*.1,.02,h),(s*.12,-.2,h+.02),(s*.12,-.4,h-.02),(s*.12,-.42,.28),(s*.12,-.42,.1)],.083,leg); f=(s*.12,-.47,.06)
        elif pose=='walk': y=-.17*s; limb([(s*.09,0,h),(s*.09,y*.6-.03,.3),(s*.09,y,.1)],.083,leg); f=(s*.09,y-.06,.06)
        else: limb([(s*.1,0,h),(s*.1,-.01,.3),(s*.1,0,.1)],.083,leg); f=(s*.1,-.06,.06)
        sph(*f,.1,shoe,(.85,1.35,.62))
    sph(0,0,.74,.25,top,(.86*belly,.74*belly,1.28)); sph(0,0,.53,.2,leg,(.96,.86,.6))
    hands=hands or ([(-.2,-.36,.62),(.2,-.36,.62)] if sit else [(-.29,-.06,.5),(.29,-.06,.5)])
    for s,p in zip((-1,1),hands):
        sh=Vector((s*.2,0,.94)); q=Vector(p); mid=(sh+q)/2+Vector((s*.09,.05,-.07)); limb([tuple(sh),tuple(mid),tuple(sh.lerp(q,.93)+Vector((0,0,.0)))],.066,sleeve or top); sph(*p,.074 if not gloves[s>0] else .09,gloves[s>0] or skin); gloves[s>0] and cyl(p[0]*.96+0,p[1]+.05,p[2]+.0,.075,.07,gloves[s>0],rot=(60,0,0))
    T=Matrix.Translation((0,-.01,1.0))@Matrix.Rotation(math.radians(look),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Translation((0,0,.26))
    cyl(0,0,.9,.075,.16,skin)
    with at(m=T):
        sph(0,0,0,.265,skin,(1,.95,.98))
        for s in (-1,1):
            sph(s*.095,-.24,.0,.03,'#17130f',(.9,.6,1.15)); sph(s*.262,.0,-.02,.052,skin,(.6,1,1.2)); sph(s*.15,-.205,-.075,.045,'#d98a77' if skin in SK[:1]+SK[3:4] else skin,(1,.35,.6),rot=(0,0,s*30))
            tube([(s*.05,-.258,.075+brow*.028),(s*.14,-.226,.085-brow*.018)],.0125,hair if hair!='none' else '#3a2518')
        sph(0,-.262,-.045,.036,skin,(1,.9,.9))
        if mouth: tube([(-.05,-.243,-.115-.0*mouth),(0,-.252,-.115-.018*mouth),(.05,-.243,-.115)],.009,'#6b2f28')
        H=mat(hair if hair!='none' else '#3a2518',.75)
        fringe=lambda c:c.z<(.30 if c.y<-.25 else .30-1.15*(c.y+.25)) 
        if style=='short': sph(0,.01,.012,.268,H,(1.03,1.02,1.03),fringe,thick=.028)
        if style=='bun': sph(0,.01,.012,.268,H,(1.03,1.02,1.03),fringe,thick=.03); sph(0,.1,.31,.12,H)
        if style=='long': sph(0,.02,.0,.27,H,(1.06,1.05,1.06),lambda c:c.y<-.1 and c.z<.34,thick=.035); [limb([(s*.24,.02,.05),(s*.27,.0,-.15),(s*.24,-.02,-.32)],.06,H) for s in (-1,1)]
        if style=='curly': random.seed(7); [sph(.25*math.cos(a)*math.sin(b),.02+.25*math.sin(a)*math.sin(b),.02+.26*math.cos(b),.075,H) for b in (.12,.5,.9,1.3,1.65) for a in [i*6.283/max(3,int(11*math.sin(b))) for i in range(max(3,int(11*math.sin(b))))] if not(math.sin(a)<-.35 and b>.95)]
        if style=='bald': [sph(s*.22,.08,-.0,.085,H,(.6,1.3,1)) for s in (-1,1)]; sph(0,.21,-.02,.12,H,(1.5,.6,.8))
        if style=='hood': sph(0,.03,.0,.3,mat(sleeve or top,.85),(1.03,1.08,1.08),lambda c:c.y<-.52 and c.z<.62,thick=.03); sph(0,.0,.015,.268,H,(1.02,1,1.02),lambda c:c.z<.45,thick=.02)
        if style=='beanie': sph(0,.01,.03,.272,mat(hair,.95),(1.03,1.03,1.08),lambda c:c.z<.33-.25*c.y,thick=.03); tube([(.275*math.cos(a),.01+.27*math.sin(a),.125-.07*math.sin(a)) for a in [i*6.283/14 for i in range(14)]],.036,mat(hair,.95),cyclic=True)
        if style=='cap': sph(0,.01,.02,.272,mat(hair,.8),(1.03,1.03,1.02),lambda c:c.z<.36,thick=.025); sph(0,-.25,.115,.17,mat(hair,.8),(1.05,1,.14))
        if style=='fedora': cyl(0,.0,.13,.4,.03,mat(hair,.8)); cyl(0,.0,.14,.265,.2,mat(hair,.8),.22,.05); cyl(0,0,.16,.272,.05,'#1c1713')
        if glasses:
            for s in (-1,1): tube([(s*.1+.075*math.cos(a),-.268+.02*abs(math.cos(a)),.0+.068*math.sin(a)) for a in [i*6.283/12 for i in range(12)]],.011,glasses,cyclic=True)
            tube([(-.03,-.272,.01),(.03,-.272,.01)],.01,glasses)
        if extra: extra()
def cat(c='#e08b3a',sit=True,belly='#f3e3cf',look=0,r=0,feet=None):
    m=mat(c,.8)
    if sit: sph(0,.05,.17,.15,m,(.85,1,1.2)); sph(0,-.05,.15,.09,belly,(.8,.6,1.2)); hd=(0,-.04,.42); [sph(s*.07,-.1,.03,.047,feet or m,(1,1.4,.7)) for s in (-1,1)]; tube([(.08,.16,.05),(.24,.12,.05),(.27,-.03,.08),(.22,-.08,.16)],.033,m)
    else: sph(0,0,.11,.19,m,(1.35,.95,.62)); hd=(-.2,-.08,.17); tube([(.22,.02,.08),(.3,-.12,.05),(.12,-.22,.05),(-.05,-.2,.05)],.035,m)
    with at(*hd,look):
        sph(0,0,0,.125,m,(1.08,.95,.92))
        for s in (-1,1):
            cyl(s*.075,.01,.075,.045,.09,m,.004,rot=(0,s*12,0),n=16)
            sph(s*.047,-.113,.012,.018 if sit else .008,'#1a1510',(1,.5,1.2 if sit else .5))
            for k in (-1,1): tube([(s*.06,-.115,-.03),(s*.17,-.13,-.03+k*.018)],.0025,'#f6efe6')
        sph(0,-.12,-.03,.035,belly,(1.3,.6,.8)); sph(0,-.142,-.016,.012,'#c96a62')
def dog(c='#8a5a35'):
    m=mat(c,.8); sph(0,.05,.2,.17,m,(.85,1,1.3)); [sph(s*.09,-.12,.04,.055,m,(1,1.4,.7)) for s in (-1,1)]
    with at(0,-.05,.5): sph(0,0,0,.15,m); sph(0,-.13,-.04,.085,'#e8d2b4',(1,1,.75)); sph(0,-.21,-.015,.03,'#17120e'); [sph(s*.055,-.135,.04,.02,'#17120e') for s in (-1,1)]; [sph(s*.15,.02,-.03,.07,'#5c3a20',(.5,1,1.7),rot=(0,s*-14,0)) for s in (-1,1)]
    tube([(-.13,-.13,.32),(0,-.17,.29),(.13,-.13,.32)],.02,'#c43c33')
def donut(x,y,z,k=1,bite=False,rot=(0,0,0),ice='#ff7fb0'):
    from mathutils import Euler
    with at(m=Matrix.Translation((x,y,z))@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()@Matrix.Scale(k,4)):
        n=16; A=[i*6.283/n for i in range(n)]; A=A[2:-1] if bite else A
        tube([(.075*math.cos(a),.075*math.sin(a),.045) for a in A],.045,'#d99a55',cyclic=not bite); tube([(.075*math.cos(a),.075*math.sin(a),.06) for a in A],.04,mat(ice,.35),cyclic=not bite)
        random.seed(3); [box(.075*math.cos(a)+random.uniform(-.02,.02),.075*math.sin(a)+random.uniform(-.02,.02),.095,.022,.007,.007,c,.002,(0,0,random.uniform(0,180))) for a,c in zip(A[1:-1],['#fff','#ffd23a','#5dc8ff','#fff','#7dff9a']*4)]
def puddle(x,y,z,r=.3,seed=1,c='#7fc4ff'):
    random.seed(seed); [sph(x+random.uniform(-.5,.5)*r,y+random.uniform(-.4,.4)*r,z,r*random.uniform(.45,.8),mat(c,.04,.12),(1.25,.8,.022)) for _ in range(4)]
def steps(pts,c='#7fc4ff',k=1):
    m=mat(c,.05,.25)
    for i,(x,y,z,r) in enumerate(pts):
        with at(x,y,z,r,k): d=.07*(1 if i%2 else -1); sph(d,-.05,0,.062,m,(.8,1.3,.12)); sph(d,.075,0,.042,m,(.9,1,.12))
def umbrella(x,y,z,c='#f2c230',rot=(35,0,20),k=1):
    from mathutils import Euler
    with at(m=Matrix.Translation((x,y,z))@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()@Matrix.Scale(k,4)):
        for i in range(8):
            a=i*.7854; sph(0,0,0,.5,mat(c if i%2 else '#fff3d0',.5),(1,1,.62),lambda v,a=a:v.z<.12 or not(0<=((math.atan2(v.y,v.x)-a)%6.2832)<.80),thick=.008)
        tube([(0,0,.33),(0,0,-.35),(.04,0,-.42),(.09,0,-.37)],.013,'#4a3020')
def raincoat(x,y,z,c='#f2c230'):
    m=mat(c,.3); cyl(x,y,z-.62,.27,.62,m,.13,.03); [limb([(x+s*.12,y,z-.05),(x+s*.24,y-.02,z-.3),(x+s*.25,y-.04,z-.46)],.06,m) for s in(-1,1)]; sph(x,y,z+.09,.15,m,(1,.9,1.1)); sph(x,y-.07,z+.08,.1,mat('#7a5a08',.8),(.95,.75,1.1)); box(x,y-.21,z-.5,.02,.02,.42,'#c99a14',.005,(-12,0,0)); [sph(x,y-.175-.035*i,z-.2-.12*i,.022,'#fff3d0') for i in range(3)]
def sofa(w=1.5,c='#2f6d8a'):
    m=mat(c,.9,bump=30); box(0,.05,.08,w,.7,.32,m,.07); box(0,.35,.2,w,.2,.72,m,.09); [box(s*(w/2-.04),.0,.1,.2,.72,.46,m,.08) for s in (-1,1)]; [box(s*(w/4-.05),-.02,.36,w/2-.16,.54,.13,m,.05) for s in (-1,1)]
def beanbag(c='#d8683c'): m=mat(c,.9,bump=25); sph(0,.1,.24,.46,m,(1.05,1,.62)); sph(0,.32,.42,.3,m,(1.1,.7,.95))
def cash(x,y,z,n=3,r=0):
    with at(x,y,z,r): [(box(0,0,i*.045,.2,.1,.042,'#6fb27a',.004),box(0,0,i*.045,.05,.104,.044,'#f3ead0',.003)) for i in range(n)]
def rack(): box(0,0,0,.6,.5,1.5,'#20232c',.02); [(box(0,-.25,.1+i*.17,.5,.02,.13,'#383d4a',.006),[box(-.18+j*.07,-.265,.15+i*.17,.03,.01,.03,mat(['#5dff8a','#ffb84d','#5dff8a','#ff4d4d'][(i*3+j)%4],.4,4),.003) for j in range(4)]) for i in range(8)]
# ---- props --------------------------------------------------------------
BEIGE='#d9cfb8'
def crt(scr='#4dff8a',em=2.2,s=1,lines=5,col='#0b3a1e'):
    with at(k=s):
        box(0,0,0,.3,.26,.05,BEIGE,.02); box(0,.05,.05,.56,.42,.46,BEIGE,.04); box(0,.28,.1,.4,.2,.34,BEIGE,.05); box(0,-.165,.105,.46,.02,.35,'#8f866f',.012); box(0,-.176,.125,.41,.012,.31,mat(scr,.3,em),.01)
        random.seed(int(lines*7+em*10)); [box(-.17+w/2,-.185,.385-i*.05,w,.004,.022,mat(col,.4),.001) for i,w in enumerate([random.uniform(.1,.32) for _ in range(lines)])]
def tower(): box(0,0,0,.2,.42,.46,BEIGE,.02); box(0,-.212,.36,.15,.01,.05,'#b9ae93',.004); box(0,-.212,.28,.15,.01,.03,'#3a362e',.003); box(.05,-.214,.1,.03,.01,.03,mat('#5dff8a',.4,4),.004)
def keyb(): box(0,0,0,.44,.17,.03,BEIGE,.01,(6,0,0)); [box(-.18+i*.04,-.045+j*.04,.026+j*.004,.031,.031,.018,'#f1ead9',.004) for i in range(10) for j in range(3)]
def floppy(x,y,z,c='#2f6bff',r=0,rot=None,k=1):
    from mathutils import Euler
    E_=Euler([math.radians(a) for a in (rot or (0,0,r))]).to_matrix().to_4x4()
    with at(m=Matrix.Translation((x,y,z))@E_@Matrix.Scale(k,4)):
        box(0,0,0,.2,.2,.014,mat(c,.45),.006); box(0,-.045,.012,.15,.1,.005,'#f7f3ea',.002); box(.012,.07,.012,.1,.055,.006,mat('#c9ced4',.3,0,.8),.002); [box(-.0,-.03-i*.025,.016,.11,.004,.002,'#8a93a5',0) for i in range(3)]
def mug(x,y,z,c='#f3efe6'): cyl(x,y,z,.052,.1,c); cyl(x,y,z+.092,.043,.006,'#3b2415'); tube([(x+.05,y,z+.08),(x+.1,y,z+.055),(x+.05,y,z+.025)],.011,c)
def phone(x,y,z,c='#b8322c',r=0):
    with at(x,y,z,r): box(0,0,0,.26,.22,.07,c,.03); cyl(0,-.03,.06,.07,.02,'#f3ead8'); cyl(0,-.03,.075,.03,.012,c); limb([(-.13,.05,.13),(0,.05,.15),(.13,.05,.13)],.03,c); [sph(s*.14,.05,.12,.05,c) for s in (-1,1)]
def lamp(x,y,z,c='#e8a13a',power=9): cyl(x,y,z,.08,.02,'#5a4632'); cyl(x,y,z,.013,.3,'#5a4632'); cyl(x,y,z+.25,.15,.17,mat(c,.7,1.6),.09); point(x,y-.02,z+.2,power,'#ffc27a',.08)
def plant(x,y,z,k=1,pot='#c4633f'):
    with at(x,y,z,k=k): cyl(0,0,0,.09,.17,pot,.12); [sph(.13*math.cos(a)*q,.13*math.sin(a)*q,.3+.1*q*(i%3),.11,mat('#3f8a4f' if i%2 else '#57a35c',.7),(.45,1.2,.25),rot=(35,0,math.degrees(a)+90)) for i,(a,q) in enumerate([(i*.9,1+.15*(i%2)) for i in range(9)])]
def books(x,y,z,n=7,seed=1):
    random.seed(seed); u=x
    for i in range(n): w=random.uniform(.03,.06); h=random.uniform(.17,.25); box(u+w/2,y,z,w*.94,.16,h,random.choice(['#b5473c','#3d6b8f','#d9a441','#4f7d58','#7a4d7d','#e6dcc6','#27405a']),.006); u+=w
def shelf(x,y,z,w=.8,c='#8a5a38',seed=1): box(x,y,z,w,.2,.035,c,.008); books(x-w/2+.04,y,z+.035,int(w*11),seed)
def table(w,d,h,c='#9a6a42'): box(0,0,h-.05,w,d,.05,mat(c,.5,bump=6),.012); [box(sx*(w/2-.05),sy*(d/2-.05),0,.055,.055,h-.05,c,.008) for sx in (-1,1) for sy in (-1,1)]
def armchair(c='#7d3f4d'):
    m=mat(c,.9,bump=30); box(0,.05,.08,.72,.66,.3,m,.07); box(0,.33,.2,.72,.2,.85,m,.09); [box(s*.36,.02,.1,.18,.66,.5,m,.08) for s in (-1,1)]; box(0,-.02,.34,.5,.5,.13,m,.05)
def chair(c='#3a3f4b'): box(0,.02,.38,.46,.44,.07,c,.03); box(0,.25,.5,.42,.06,.5,c,.03); cyl(0,.02,.08,.03,.32,'#22252c'); [tube([(0,.02,.1),(.24*math.cos(a),.02+.24*math.sin(a),.04)],.02,'#22252c') for a in [i*1.2566 for i in range(5)]]
def pizza(x,y,z,r=0,open_=True):
    with at(x,y,z,r):
        box(0,0,0,.42,.42,.04,'#d8b98a',.005)
        if open_: box(0,.27,.03,.42,.03,.4,'#d8b98a',.005,(-12,0,0)); cyl(0,0,.035,.18,.02,'#e0a24a'); cyl(0,0,.05,.155,.012,'#f0c64f'); [sph(.1*math.cos(a),.1*math.sin(a),.062,.028,'#b83a2c',(1,1,.3)) for a in (0,1.3,2.5,3.7,5)]
def paws(pts,c='#6b4a2c',k=1):
    for x,y,z,r in pts:
        with at(x,y,z,r,k): sph(0,0,0,.045,c,(1,.85,.12)); [sph(dx,dy,0,.019,c,(1,1.2,.2)) for dx,dy in ((-.05,.045),(-.018,.066),(.018,.066),(.05,.045))]
def tent(n,x,y,z,r=0,k=1):
    with at(x,y,z,r,k):
        m=mat('#ffc21a',.45,.5); box(0,0,0,.26,.016,.3,m,.006,(-20,0,0)); box(0,.13,0,.26,.016,.3,m,.006,(20,0,0)); text(str(n),0,-.012,.155,.27,mat('#16130d',.5),(70,0,0))
def badge(s,x,y,z,k=1,c='#ffffff',t='#15120e'):
    cyl(x,y,z,.19*k,.03,mat(c,.4,.55),rot=(90,0,0),bev=.008); text(s,x,y-.02,z+.02,.3*k,mat(t,.5))
def window(x,y,z,w=.6,h=.7,sky='#26406e'):
    box(x,y,z,w,.03,h,mat(sky,.3,.35),.004); [box(x+a,y-.02,z-.03,.05,.05,h+.06,'#efe6d4',.008) for a in (-w/2,0,w/2)]; [box(x,y-.02,z+b,w+.05,.05,.05,'#efe6d4',.008) for b in (-.03,h/2,h-.02)]
def frame(x,y,z,w,h,c='#c97b4a',f='#3b2a1c'): box(x,y,z,w,.03,h,f,.008); box(x,y-.018,z+.03,w-.06,.01,h-.06,c,.002)
def render(path,cam,to,height,w=1080,h=1920,spp=96,world='#101a33',ws=.6,dist=None,pct=100,exposure=0):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=int(pct); W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(*lin(world),1); W.node_tree.nodes['Background'].inputs[1].default_value=ws
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); s.collection.objects.link(o); p=Vector(cam); q=Vector(to); o.matrix_world=Matrix.Translation(p)@(q-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); d.sensor_fit='VERTICAL'; d.angle=2*math.atan(height/2/(q-p).length); d.clip_end=200; s.camera=o
    s.render.film_transparent=True; import os; bd=os.environ.get('BORDER')
    if bd: s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=map(float,bd.split(','))
    s.render.image_settings.color_mode='RGBA'; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exposure; s.render.image_settings.file_format='PNG'; s.render.filepath=path; bpy.ops.render.render(write_still=True)
