from px import *
reset(); scene(4)
box(0,0,0,1,1,1,'#ff0000'); cam((0,-5,1),(0,0,0),3)
s=bpy.context.scene; i=s.render.image_settings; print('PASS',i.media_type,i.file_format)
v=s.view_layers[0]; v.use_pass_normal=True; v.use_pass_diffuse_color=True
import OpenEXR
def go(n):
    s.render.filepath='/tmp/x.exr'; bpy.ops.render.render(write_still=True)
    with OpenEXR.File('/tmp/x.exr',separate_channels=True) as f: print('CH',n,list(f.channels()))
go('base')
s.render.use_compositing=False; s.render.use_sequencer=False; go('nocomp')
print('PASS',[a.identifier for a in v.bl_rna.properties if 'pass' in a.identifier][:60])
s.cycles.use_adaptive_sampling=True; s.cycles.samples=16; go('ad')
v.update_render_passes(); go('upd')
s.cycles.use_denoising=False; go('noden')
try:
    r=bpy.data.images['Render Result']; print('PASS',r.type,r.size[:],len(r.render_slots))
except Exception as e: print('PASS',e)
# the render engine writes its own full result
s.render.use_compositing=True
t=bpy.data.node_groups.new('c','CompositorNodeTree'); s.compositing_node_group=t; rl=t.nodes.new('CompositorNodeRLayers'); print('PASS',[o.name for o in rl.outputs if o.enabled])
