import bpy,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load('/home/claude/duplex/lib.blend') as (a,b): b.collections=a.collections
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=20; S.cycles.use_denoising=True; S.render.resolution_x=340; S.render.resolution_y=300; S.view_settings.view_transform='AgX'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
L=bpy.data.lights.new('s','SUN'); L.energy=2.5; L.angle=.2; o=bpy.data.objects.new('s',L); o.rotation_euler=(.7,.3,.5); S.collection.objects.link(o)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.clip_end=500
for c in list(bpy.data.collections):
    if len(sys.argv)>1 and c.name[2:] not in sys.argv[1:]: continue
    S.collection.children.link(c); bpy.context.view_layer.update(); o=c.objects[0]; P=[Vector(x) for x in o.bound_box]; lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); d=(hi-lo).length; v=Vector((.55,-1,.45)).normalized(); co.location=(lo+hi)/2+v*d*1.5; co.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'/tmp/lp/{c.name}.png'; bpy.ops.render.render(write_still=True); S.collection.children.unlink(c)
