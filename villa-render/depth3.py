"""distance map around each viewpoint, from the renderer's depth pass (glass is seen through)"""
import view,json,math,bpy,numpy as np,cv2,os,time,sys,OpenEXR
view.load(); view.doors(True); view.mode('day'); d=json.load(open('nodes.json'))['nodes']; S=view.S; os.makedirs('d3',exist_ok=True)
vl=S.view_layers[0]; vl.use_pass_z=True; vl.pass_alpha_threshold=.5; S.cycles.samples=1; S.cycles.use_denoising=False; S.cycles.use_adaptive_sampling=False; S.cycles.max_bounces=0; S.cycles.pixel_filter_type='BOX'; S.cycles.filter_width=.01
k=bpy.data.cameras.new('dep'); k.type='PANO'
try: k.panorama_type='EQUIRECTANGULAR'
except Exception: k.cycles.panorama_type='EQUIRECTANGULAR'
k.clip_start=.02; k.clip_end=700; o=bpy.data.objects.new('dep',k); S.collection.objects.link(o); S.camera=o; o.rotation_euler=(math.pi/2,0,0); r=S.render; r.resolution_x,r.resolution_y=2048,1024
try: r.image_settings.media_type='MULTI_LAYER_IMAGE'
except Exception as e: pass
r.image_settings.file_format='OPEN_EXR_MULTILAYER'
m=bpy.data.materials.get('glassw'); nt=m.node_tree; out=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0]; e=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(e.outputs[0],out.inputs[0])
for g in('glass',):
    m=bpy.data.materials.get(g)
    if m: nt=m.node_tree; out=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0]; tr=[x for x in nt.nodes if x.type=='BSDF_TRANSPARENT'][0]; nt.links.new(tr.outputs[0],out.inputs[0])
# clean stand-ins, for the distance map only: chandeliers become smooth shells, plants become rounded shapes, screens and curtains become flat
import numpy as _n
from mathutils import Matrix
for g in('jali','jaliw','sheer','fluted'):
    m=bpy.data.materials.get(g)
    if m: nt=m.node_tree; out=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0]; e=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(e.outputs[0],out.inputs[0])
P=[]; PL=[]
for ob in list(S.objects):
    b=ob.name.split('.')[0]
    if b in('pr','bl','b'):
        if b=='pr': P.append(tuple(ob.matrix_world.translation)+(ob.matrix_world.to_scale().x,))
        ob.hide_render=True
    elif b in('fern','areca'): PL.append((b,tuple(ob.matrix_world.translation),ob.matrix_world.to_scale().x)); ob.hide_render=True
    elif b=='palm' : pass
P=_n.array(P); V=[];F=[]
def tubeshell(c,prof,n=64):
    b=len(V)
    for r_,z in prof:
        for i in range(n): a=6.28318*i/n; V.append((c[0]+r_*math.cos(a),c[1]+r_*math.sin(a),z))
    k=len(prof)
    for j in range(k):
        for i in range(n): F.append((b+j*n+i,b+j*n+(i+1)%n,b+((j+1)%k)*n+(i+1)%n,b+((j+1)%k)*n+i))
cl=[]
for p in P:   # group crystals by chandelier, then by ring
    for c in cl:
        if (c[0][0]-p[0])**2+(c[0][1]-p[1])**2<1.6: c.append(p); break
    else: cl.append([p])
for c in cl:
    c=_n.array(c); ce=(c[:,:2].min(0)+c[:,:2].max(0))/2; rr=_n.hypot(*(c[:,:2]-ce).T)
    for z in sorted(set(_n.round(c[:,2],2))):
        q=_n.abs(c[:,2]-z)<.012
        if q.sum()<12: continue
        R=rr[q].max()
        if False: pass
        s_=c[q][:,3].mean()
        if (_n.abs(rr[q]-R)<.01).sum()<12: continue
        if any(abs(z-zz)<.05 and RR>R for zz,RR in getattr(tubeshell,'done',{}).get(tuple(_n.round(ce,1)),[])): continue
        tubeshell.done=getattr(tubeshell,'done',{}); tubeshell.done.setdefault(tuple(_n.round(ce,1)),[]).append((z,R)); zb=z-.24*s_; tubeshell(ce,[(R*.84,zb),(R+.012,zb),(R+.013,z+.06),(R*.84,z+.06)])
for b,p,s_ in PL:
    h,w,z0=(1.02,.33,.02) if b=='fern' else (.95,.36,.05); H=[]
    for j in range(13): t=j/12; H.append((max(.004,w*s_*math.sin(math.pi*(.04+.92*t))**.7),p[2]+(z0+h*t)*s_))
    n=24; b0=len(V)
    for r_,z in H:
        for i in range(n): a=6.28318*i/n; V.append((p[0]+r_*math.cos(a),p[1]+r_*math.sin(a),z))
    for j in range(12):
        for i in range(n): F.append((b0+j*n+i,b0+j*n+(i+1)%n,b0+(j+1)*n+(i+1)%n,b0+(j+1)*n+i))
me=bpy.data.meshes.new('sh'); me.from_pydata(V,[],F); mm=bpy.data.materials.new('sh'); me.materials.append(mm); S.collection.objects.link(bpy.data.objects.new('sh',me)); print('D shells',len(cl),len(PL),len(F))
for n in sys.argv[1:] or d:
    if os.path.exists(f'd3/{n}.png'): continue
    t=time.time(); o.location=d[n]['p']; r.filepath='/tmp/dep.exr'; bpy.ops.render.render(write_still=True); f=OpenEXR.File('/tmp/dep.exr',separate_channels=True); D=None
    for p in f.parts:
        for c,ch in p.channels.items():
            if 'depth' in c.lower() or c.endswith('.Z'): D=np.array(ch.pixels,np.float32)
    assert D is not None,[list(p.channels) for p in f.parts]
    D=np.where((D>80)|(D<=0)|~np.isfinite(D),80,D); D=D.reshape(512,2,1024,2).transpose(0,2,1,3).reshape(512,1024,4); D=np.sort(D,-1)[...,1]; q=np.clip(9830.25/np.maximum(D,.15),0,65535).astype(np.uint16); cv2.imwrite(f'd3/{n}.png',cv2.merge([(q&255).astype(np.uint8),(q>>8).astype(np.uint8),np.zeros_like(q,np.uint8)])); print('D',n,round(time.time()-t,1),round(float(D.min()),2),round(float(D.max()),1),flush=True)
