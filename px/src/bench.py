import sys; sys.argv=['x','0']
import toon
from px import *
import px,time,importlib
import re
src=open('unplug.py').read().split('\nENDY[0]')[0]; exec(src)
reset(); RIG.clear(); ALLR.clear(); scene(20,ws=.55); u=build()
s=bpy.context.scene; s.render.filepath='/tmp/b.exr'
def T(n,k=3):
    a=[]
    for i in range(k): u(5+i/12); t=time.time(); bpy.ops.render.render(write_still=True); a.append(round(time.time()-t,2))
    print('BB',n,a,len(bpy.data.objects),flush=True)
T('base'); s.cycles.samples=8; T('8spp'); s.cycles.samples=20; s.cycles.use_denoising=False; T('noden'); s.cycles.use_denoising=True; s.cycles.max_bounces=2; T('b2')
s.cycles.debug_use_spatial_splits=False; s.cycles.debug_bvh_type='DYNAMIC_BVH'; s.cycles.max_bounces=4; T('dyn')
s.view_layers[0].cycles.denoising_store_passes=False; s.cycles.denoising_prefilter='FAST'; T('fast')
s.cycles.denoising_input_passes='RGB'; T('rgb')
s.cycles.use_light_tree=False; T('nolt')
