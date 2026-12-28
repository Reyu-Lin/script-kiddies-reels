import sys; sys.argv=['x','0']
from px import *
import time
src=open('unplug.py').read().split('\nENDY[0]')[0]; exec(src)
reset(); RIG.clear(); ALLR.clear(); scene(ws=.55); u=build(); s=bpy.context.scene; s.render.filepath='/tmp/b.exr'
def T(n,k=4):
    a=[]
    for i in range(k): u(1+i/12); t=time.time(); bpy.ops.render.render(write_still=True); a.append(round(time.time()-t,2))
    print('BB',n,a,flush=True); im=inked(*readexr('/tmp/b.exr')); cv2.imwrite(f'/tmp/b_{n}.png',im[...,::-1])
T('base'); s.cycles.max_bounces=2; s.cycles.diffuse_bounces=1; T('b2')
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
T('noem'); s.cycles.samples=6; T('6spp'); s.cycles.samples=1; T('1spp'); s.cycles.use_denoising=False; T('1nd')
