"""distance map around each viewpoint, from the renderer's depth pass (glass is seen through)"""
import view,json,math,bpy,numpy as np,cv2,os,time,sys,OpenEXR
view.load(); view.doors(True); view.mode('day'); d=json.load(open('nodes.json'))['nodes']; S=view.S; os.makedirs('depth',exist_ok=True)
vl=S.view_layers[0]; vl.use_pass_z=True; vl.pass_alpha_threshold=.5; S.cycles.samples=1; S.cycles.use_denoising=False; S.cycles.use_adaptive_sampling=False; S.cycles.max_bounces=0; S.cycles.pixel_filter_type='BOX'; S.cycles.filter_width=.01
k=bpy.data.cameras.new('dep'); k.type='PANO'
try: k.panorama_type='EQUIRECTANGULAR'
except Exception: k.cycles.panorama_type='EQUIRECTANGULAR'
k.clip_start=.02; k.clip_end=700; o=bpy.data.objects.new('dep',k); S.collection.objects.link(o); S.camera=o; o.rotation_euler=(math.pi/2,0,0); r=S.render; r.resolution_x,r.resolution_y=1024,512
try: r.image_settings.media_type='MULTI_LAYER_IMAGE'
except Exception as e: pass
r.image_settings.file_format='OPEN_EXR_MULTILAYER'
m=bpy.data.materials.get('glassw'); nt=m.node_tree; out=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0]; e=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(e.outputs[0],out.inputs[0])
for g in('glass',):
    m=bpy.data.materials.get(g)
    if m: nt=m.node_tree; out=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0]; tr=[x for x in nt.nodes if x.type=='BSDF_TRANSPARENT'][0]; nt.links.new(tr.outputs[0],out.inputs[0])
for n in sys.argv[1:] or d:
    if os.path.exists(f'depth/{n}.png'): continue
    t=time.time(); o.location=d[n]['p']; r.filepath='/tmp/dep.exr'; bpy.ops.render.render(write_still=True); f=OpenEXR.File('/tmp/dep.exr',separate_channels=True); D=None
    for p in f.parts:
        for c,ch in p.channels.items():
            if 'depth' in c.lower() or c.endswith('.Z'): D=np.array(ch.pixels,np.float32)
    assert D is not None,[list(p.channels) for p in f.parts]
    D=np.where((D>80)|(D<=0)|~np.isfinite(D),80,D); D=D.reshape(256,2,512,2).transpose(0,2,1,3).reshape(256,512,4); D=np.sort(D,-1)[...,1]; q=np.clip(9830.25/np.maximum(D,.15),0,65535).astype(np.uint16); cv2.imwrite(f'depth/{n}.png',cv2.merge([(q&255).astype(np.uint8),(q>>8).astype(np.uint8),np.zeros_like(q,np.uint8)])); print('D',n,round(time.time()-t,1),round(float(D.min()),2),round(float(D.max()),1),flush=True)
