import sys; from kit import *
def imgmat(p,em=1.5):
    m=bpy.data.materials.new('img'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p); t.interpolation='Closest'; n.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Strength'].default_value=em; b.inputs['Roughness'].default_value=.4; return m
def quad(x,y,z,w,h,m):
    "picture facing -y, centre x, bottom z"
    d=bpy.data.meshes.new('q'); d.from_pydata([(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)],[],[(0,1,2,3)]); u=d.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)])]; return link(d,m)
def gamecrt(s=1,em=1.5):
    with at(k=s): crt('#0a1512',.1,1,0); quad(0,-.19,.122,.42,.32,imgmat('/home/claude/case/gametex.png',em)); point(0,-.4,.3,2.2*s*s,'#ffd9a0',.12)
FE='#5a3416'
def oc(look=0,sit=True): cat('#e08b3a',sit,look=look,feet=FE)     # always the same orange cat with muddy feet
def police(P,A): return None
def args(): a=sys.argv; return a[1],float(a[2]),float(a[3]),float(a[4]),int(a[5])
