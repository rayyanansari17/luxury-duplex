import bpy
bpy.ops.wm.open_mainfile(filepath='/home/claude/duplex/house.blend')
# keep only what is used, embed every texture
for c in list(bpy.data.collections):
    if c.name.startswith('P_'): bpy.data.collections.remove(c)
bpy.data.images.load('/home/claude/assets/raw/wasteland_clouds_puresky_2k.hdr').use_fake_user=True
for m in bpy.data.materials: m.use_fake_user=False
bpy.ops.outliner.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath='/home/claude/duplex/pack.blend',compress=False); print('PACKED',len(bpy.data.images),[i.name for i in bpy.data.images if not i.packed_file and i.source=='FILE'])
