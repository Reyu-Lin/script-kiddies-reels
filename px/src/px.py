# Pixel-art animation: small Cycles frames -> outline, fixed palette, ordered dither, x4 upscale, pixel labels, sound.
import sys,os,math,random,subprocess,time,glob
import numpy as np, cv2
import bpy, kit
from kit import *
from mathutils import Matrix, Vector, Euler
W,H,FPS=270,480,12
POST=[None]; ENDT=1.9; ENDY=[322]
RIG=[]; GID=[0]; ALLR=[]
class rig:
    "with rig() as r: build; later r.set(...) moves everything inside"
    def __init__(s,x=0,y=0,z=0,r=0,k=1): s.l=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(r),4,'Z')@Matrix.Scale(k,4)
    def __enter__(s):
        s.e=bpy.data.objects.new('rig',None); bpy.context.scene.collection.objects.link(s.e); w=S[-1]@s.l
        if RIG: s.e.parent=RIG[-1].e; s.base=RIG[-1].w.inverted()@w
        else: s.base=w
        s.par=RIG[-1] if RIG else None; s.on=True; s.kids=[]; ALLR.append(s)
        s.w=w; s.e.matrix_basis=s.base; S.append(w); RIG.append(s); GID[0]+=1; return s
    def __exit__(s,*a): S.pop(); RIG.pop(); GID[0]+=1
    def set(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,k=1,sx=1,sy=1,sz=1):
        s.e.matrix_basis=s.base@Matrix.Translation((x,y,z))@Euler([math.radians(a) for a in(rx,ry,rz)]).to_matrix().to_4x4()@Matrix.Diagonal((k*sx,k*sy,k*sz,1))
    def show(s,on=True): s.on=bool(on)
def resolve():
    "hidden parents hide everything below them, whatever the children asked for"
    for r in ALLR:
        r.vis=r.on and (r.par is None or r.par.vis)
        for o in r.kids:
            if o.hide_render==r.vis: o.hide_render=not r.vis
def grp(): GID[0]+=1
def adopt(o,world):
    o.pass_index=GID[0]
    if RIG: RIG[-1].kids.append(o); o.parent=RIG[-1].e; o.matrix_basis=RIG[-1].w.inverted()@world
    else: o.matrix_basis=world
    return o
def _link(d,m,loc=None):
    o=bpy.data.objects.new('o',d); bpy.context.scene.collection.objects.link(o); adopt(o,S[-1]@(loc or Matrix()))
    if m is not None: d.materials.append(tomat(m))
    return o
kit.link=_link
def area(x,y,z,size,power,col,to=None,sy=None):
    d=bpy.data.lights.new('l','AREA'); d.size=size; d.energy=power; d.color=lin(col)
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new('l',d); bpy.context.scene.collection.objects.link(o); p=S[-1]@Vector((x,y,z)); q=S[-1]@Vector(to or (x,y,z-1)); return adopt(o,Matrix.Translation(p)@(q-p).to_track_quat('-Z','Y').to_matrix().to_4x4())
def point(x,y,z,power,col,r=.08):
    d=bpy.data.lights.new('l','POINT'); d.energy=power; d.color=lin(col); d.shadow_soft_size=r; o=bpy.data.objects.new('l',d); bpy.context.scene.collection.objects.link(o); return adopt(o,S[-1]@Matrix.Translation((x,y,z)))
kit.area=area; kit.point=point
def hatch(c,k=.72,scale=9):
    key=('hatch',c,k,scale)
    if key in M: return M[key]
    m=bpy.data.materials.new('h'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.8
    co=n.nodes.new('ShaderNodeNewGeometry'); w=n.nodes.new('ShaderNodeTexWave'); w.bands_direction='DIAGONAL'; w.inputs['Scale'].default_value=scale/6.28*2; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; a=lin(c); r.color_ramp.elements[0].color=(*[v*k for v in a],1); r.color_ramp.elements[1].position=.28; r.color_ramp.elements[1].color=(*a,1)
    n.links.new(co.outputs['Position'],w.inputs['Vector']); n.links.new(w.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color']); M[key]=m; return m
def hand(skin='#e8a57a',sleeve='#2f6d62',curl=(0,0,0,0),spread=1,thumb=0):
    """Right hand, back towards the camera, fingers up (+z), wrist at the origin. curl 0..1 per finger."""
    import bmesh
    parts=[]
    def cap(a,b,r1,r2):
        n=10
        for i in range(n+1): u=i/n; parts.append((tuple(Vector(a).lerp(Vector(b),u)),r1+(r2-r1)*u))
    cap((0,0,0),(0,0,.35),.2,.27); cap((-.13,0,.4),(-.17,0,.75),.2,.17); cap((.13,0,.4),(.17,0,.72),.19,.16); cap((0,0,.4),(0,0,.78),.22,.18)
    for i,(x,l,r) in enumerate(((-.235,.62,.098),(-.075,.72,.104),(.085,.68,.1),(.235,.5,.088))):
        c=curl[i]; a=math.radians(8*(i-1.5)*-1*spread)*-1; b0=Vector((x,0,.8)); ang=c*1.5
        d=Vector((math.sin(a),-math.sin(ang),math.cos(ang)*math.cos(a))); p1=b0+d*l*.5; ang2=c*3.0; d2=Vector((math.sin(a),-math.sin(ang2),math.cos(ang2))); p2=p1+d2*l*.5; cap(b0,p1,r*1.1,r); cap(p1,p2,r,r*.9)
    t=math.radians(48-60*thumb); p0=Vector((-.2,-.03,.3)); p1=p0+Vector((-math.sin(t),-.1,math.cos(t)))*.32; p2=p1+Vector((-math.sin(t*.55),-.12,math.cos(t*.55)))*.3; cap(p0,p1,.13,.115); cap(p1,p2,.112,.095)
    d=bpy.data.metaballs.new('mb'); d.resolution=.05; d.render_resolution=.035; d.threshold=.35
    for p,r in parts: e=d.elements.new(); e.co=p; e.radius=r*1.62; e.stiffness=2
    o=kit.link(d,mat(skin,.6))
    cyl(0,0,-2.65,.36,2.6,mat(sleeve,.9),.29,.05); cyl(0,0,-.12,.315,.12,mat('#f1ece0',.8),.31,.04); return o
# ---------- film ----------
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def seg(t,a,b): return min(1,max(0,(t-a)/(b-a)))
class Shot:
    def __init__(s,dur,build,lab=None): s.dur=dur; s.build=build; s.lab=lab
def scene(spp=6,world='#3a4a6a',ws=.5):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=2; c.use_light_tree=False; c.denoising_prefilter='FAST'; c.diffuse_bounces=2; c.glossy_bounces=1; c.transmission_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=3; c.pixel_filter_type='BOX'; c.seed=1
    s.render.use_persistent_data=True; s.render.resolution_x=W; s.render.resolution_y=H; s.render.resolution_percentage=100; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*lin(world),1); w.node_tree.nodes['Background'].inputs[1].default_value=ws
    v=s.view_layers[0]; v.use_pass_object_index=True; v.use_pass_z=True; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER' if hasattr(s.render.image_settings,'media_type')==False else s.render.image_settings.file_format
    try: s.render.image_settings.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='ZIP'
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); s.collection.objects.link(o); d.sensor_fit='VERTICAL'; d.clip_end=300; s.camera=o
def cam(p,q,h):
    "camera at p looking at q; h = world height visible at q"
    o=bpy.context.scene.camera; p,q=Vector(p),Vector(q); o.matrix_basis=Matrix.Translation(p)@(q-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); o.data.angle=2*math.atan(h/2/(q-p).length)
def readexr(p):
    import OpenEXR
    with OpenEXR.File(p,separate_channels=True) as f:
        ch={}; [ch.update({k:v.pixels for k,v in q.channels.items()}) for q in f.parts]
    g=lambda *ks:next(v for k in ks for c,v in ch.items() if c.endswith(k))
    return np.dstack([g('Combined.R'),g('Combined.G'),g('Combined.B')]).astype(np.float32),g('Object Index.X','IndexOB.X').astype(np.int32),g('Depth.Z','Depth.V','Depth.X').astype(np.float32)
def srgb(x): x=np.clip(x,0,1); return np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def tonem(x,e=1.0): x=x*e; m=x.max(2,keepdims=True); k=np.where(m>.75,(.75+.25*(1-np.exp(-(m-.75)/.45)))/np.maximum(m,1e-6),1); return srgb(x*k)
def inked(rgb,ix,z,out=.38):
    im=tonem(rgb); edge=np.zeros(ix.shape,bool)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        j=np.roll(ix,(dy,dx),(0,1)); zz=np.roll(z,(dy,dx),(0,1)); edge|=(j!=ix)&(z<zz-.02)
    edge[0]=edge[-1]=False; edge[:,0]=edge[:,-1]=False
    im[edge]=im[edge]*out*np.array([.9,.85,1.1]); return np.clip(im*255,0,255).astype(np.uint8)
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
class Pal:
    def __init__(s,ims,n=60):
        X=np.concatenate([cv2.cvtColor(i.astype(np.float32)/255,cv2.COLOR_RGB2LAB)[::2,::2].reshape(-1,3) for i in ims]); X=X[np.random.default_rng(0).choice(len(X),min(len(X),40000),False)]; cv2.setRNGSeed(3)
        _,_,c=cv2.kmeans(X.astype(np.float32),n,None,(3,30,.5),2,cv2.KMEANS_PP_CENTERS); s.c=c; s.rgb=np.clip(cv2.cvtColor(c[None].astype(np.float32),cv2.COLOR_LAB2RGB)[0]*255,0,255).astype(np.uint8)
        g=np.stack(np.meshgrid(*[np.arange(0,256,8)]*3,indexing='ij'),-1).reshape(1,-1,3).astype(np.float32)/255; L=cv2.cvtColor(g,cv2.COLOR_RGB2LAB)[0]; s.lut=np.concatenate([((L[i:i+4096,None]-c[None])**2).sum(2).argmin(1) for i in range(0,len(L),4096)]).reshape(32,32,32)
    def __call__(s,im,amp=9): d=np.tile(BAY,(H//4,W//4+1))[:H,:W,None]*amp; q=np.clip(im+d+4,0,255).astype(np.uint8)>>3; return s.rgb[s.lut[q[...,0],q[...,1],q[...,2]]]
from PIL import Image,ImageDraw,ImageFont
F8=ImageFont.truetype('/home/claude/px/Silkscreen.ttf',8); F16=ImageFont.truetype('/home/claude/px/Silkscreen.ttf',16); V16=ImageFont.truetype('/home/claude/px/jersey-10.ttf',19); F24=ImageFont.truetype('/home/claude/px/Silkscreen.ttf',24); V32=ImageFont.truetype('/home/claude/px/VT323.ttf',32)
def txt(d,xy,s,f,c,o=(14,12,24),anchor='mm',ow=1):
    x,y=xy
    if anchor[0]=='m': x-=d.textlength(s,font=f)/2; anchor='l'+anchor[1]
    x=round(x)
    if o:
        for a in range(-ow,ow+1):
            for b in range(-ow,ow+1):
                if a or b: d.text((x+a,y+b),s,font=f,fill=o,anchor=anchor)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
YE=(255,206,58); WH=(250,246,235)
def tag(d,x,y,a,b=None,to=None,u=1,f=None):
    "two-line label with a dotted leader, typed on with u 0..1"
    f=f or V16; A=a[:max(1,int(len(a)*min(1,u*2)))]; B=(b or '')[:int(len(b or '')*max(0,u*2-1))]; w=max(d.textlength(a,font=f),d.textlength(b or '',font=f))+11; h=31 if b else 18
    x0=round(max(13,min(W-14-w,x-w/2)))
    if to:
        n=int(math.hypot(to[0]-x,to[1]-y)/3)+1
        for i in range(int(n*u)): px_,py_=x+(to[0]-x)*i/n,y+(to[1]-y)*i/n; d.rectangle((px_,py_,px_+(i%2==0),py_+(i%2==0)),fill=YE if i%2==0 else (30,24,30))
        d.rectangle((to[0]-2,to[1]-2,to[0]+2,to[1]+2),fill=(12,10,20)); d.rectangle((to[0]-1,to[1]-1,to[0]+1,to[1]+1),fill=YE)
    d.rectangle((x0-1,y-1,x0+w,y+h),fill=(12,10,20)); d.rectangle((x0,y,x0+w-1,y+h-1),fill=(34,28,50)); d.text((x0+6,y-1),A,font=f,fill=WH); b and d.text((x0+6,y+12),B,font=f,fill=YE)
def endcard(d,u):
    y=ENDY[0]; k=ease(u/.35); y=round(y+(1-k)*(170 if y>60 else -100)); d.rectangle((14,y-1,W-15,y+53),fill=(12,10,20)); d.rectangle((15,y,W-16,y+52),fill=(34,28,50)); d.rectangle((15,y,W-16,y+2),fill=YE)
    txt(d,(W/2,y+16),'SCRIPT KIDDIES',F16,YE,None); txt(d,(W/2,y+32),'FULL GAME AND FREE DEMO',V16,WH,None); txt(d,(W/2,y+44),'ON ITCH.IO',V16,WH,None)
def title(d,lines,y=62,c=None,f=F16):
    for i,l in enumerate(lines): txt(d,(W/2,y+i*(f.size+3)),l,f,(c or {}).get(i,WH),ow=2)
def proj(p):
    from bpy_extras.object_utils import world_to_camera_view as v
    q=v(bpy.context.scene,bpy.context.scene.camera,Vector(p)); return (q.x*W,(1-q.y)*H)
def run(name,shots,sound,spp=6,world='#3a4a6a',ws=.5,only=None,pal=60,amp=9,relabel=False,keep=()):
    """only = list of times (s) to preview; relabel = redraw labels and sound on cached frames; keep = shot numbers whose cached frames are reused."""
    import pickle
    T=sum(s.dur for s in shots); D=f'/home/claude/px/frames/{name}'; os.makedirs(D,exist_ok=True); tm=time.time(); fr=[]; t0=0
    for si,sh in enumerate(shots):
        n0,n1=round(t0*FPS),round((t0+sh.dur)*FPS); cache=f'{D}/{si}.pkl'
        if only is None and (relabel or si in keep) and os.path.exists(cache):
            z=pickle.load(open(cache,'rb')); fr+=[(n0+j,j/FPS,sh,cv2.imdecode(b_,1)[...,::-1],p_) for j,(b_,p_) in enumerate(z)][:n1-n0]; t0+=sh.dur; continue
        want=[i for i in range(n0,n1) if only is None or any(abs(i/FPS-o)<.5/FPS for o in only)]; mine=[]
        if want:
            reset(); RIG.clear(); ALLR.clear(); GID[0]=1; scene(spp,world,ws); upd=sh.build()
            for i in want:
                u=(i-n0)/FPS; upd(u); resolve(); bpy.context.scene.render.filepath=f'{D}/f.exr'; sys.stdout.flush(); fd=os.dup(1); nul=os.open(os.devnull,os.O_WRONLY); os.dup2(nul,1); bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); os.dup2(fd,1); os.close(fd); os.close(nul)
                mine.append((i,u,sh,inked(*readexr(f'{D}/f.exr')),{k:proj(p) for k,p in getattr(upd,'pts',{}).items()}))
            if only is None: pickle.dump([(cv2.imencode('.png',m[3][...,::-1])[1],m[4]) for m in mine],open(cache,'wb'))
        fr+=mine; t0+=sh.dur
    P=Pal([f[3] for f in fr[::max(1,len(fr)//24)]],pal); out=[]
    for i,u,sh,im,pts in fr:
        g=Image.fromarray(P(im,amp)); d=ImageDraw.Draw(g); d.fontmode='1'
        if sh.lab: sh.lab(d,u,pts)
        if ENDT and i/FPS>T-ENDT: endcard(d,i/FPS-(T-ENDT))
        out.append(np.array(g))
    print(name,len(fr),'frames',round(time.time()-tm),'s',flush=True)
    if only is not None:
        cv2.imwrite(f'/home/claude/px/out/{name}_prev.png',np.hstack([cv2.resize(o,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST) if POST[0] is None else cv2.resize(POST[0](cv2.resize(o,(1080,1920),interpolation=cv2.INTER_NEAREST),f[0]/FPS),(540,960),interpolation=cv2.INTER_AREA) for o,f in zip(out,fr)])[...,::-1]); return
    encode(name,out,sound,T)
def encode(name,out,sound,T):
    from snd import Mix
    m=Mix(T); sound(m); w=f'/home/claude/px/out/{name}.wav'; m.save(w); subprocess.run(['ffmpeg','-y','-v','error','-i',w,'-af','loudnorm=I=-15:TP=-1.5','-ar','44100',w.replace('.wav','_n.wav')],check=True)
    po=POST[0]; sz=f'{W}x{H}' if po is None else '1080x1920'
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',sz,'-r',str(FPS),'-i','-','-i',w.replace('.wav','_n.wav'),'-vf','scale=1080:1920:flags=neighbor,fps=24','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(T),f'/home/claude/px/out/{name}.mp4'],stdin=subprocess.PIPE)
    for i,o in enumerate(out): ff.stdin.write((o if po is None else po(cv2.resize(o,(1080,1920),interpolation=cv2.INTER_NEAREST),i/FPS)).tobytes())
    ff.stdin.close(); ff.wait(); os.remove(w)
def main(name,shots,sound,**k):
    a=sys.argv[1:]
    if a and a[0]=='relabel': run(name,shots,sound,relabel=True,**k)
    elif a and a[0].startswith('keep='): run(name,shots,sound,keep=[int(x) for x in a[0][5:].split(',')],**k)
    else: run(name,shots,sound,only=[float(x) for x in a[0].split(',')] if a else None,**k)
