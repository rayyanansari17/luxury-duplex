import bpy,sys,math,os,json,time,mathutils
from mathutils import Vector,Matrix
S=None
def load():
    global S; bpy.ops.wm.open_mainfile(filepath=__import__('os').environ.get('BLEND','/home/claude/villa/house.blend')); S=bpy.context.scene
    r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    c.max_bounces=9; c.diffuse_bounces=4; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=32; c.sample_clamp_indirect=3.; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.4; c.use_light_tree=True; r.use_persistent_data=True
    S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); n=nt.nodes.new; o=n('ShaderNodeOutputWorld'); b=n('ShaderNodeBackground'); b.name='BG'; e=n('ShaderNodeTexEnvironment'); e.image=bpy.data.images.get('wasteland_clouds_puresky_2k.hdr') or bpy.data.images.load('/home/claude/assets/raw/wasteland_clouds_puresky_2k.hdr'); m=n('ShaderNodeMapping'); m.name='MP'; t=n('ShaderNodeTexCoord'); mx=n('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.name='TINT'; L=nt.links.new; L(t.outputs['Generated'],m.inputs[0]); L(m.outputs[0],e.inputs[0]); L(e.outputs[0],mx.inputs[6]); L(mx.outputs[2],b.inputs[0]); L(b.outputs[0],o.inputs[0])
    sd=bpy.data.lights.new('sun','SUN'); sd.angle=.009; so=bpy.data.objects.new('sun',sd); S.collection.objects.link(so)
def mode(k):
    nt=S.world.node_tree; day=k=='day'; nt.nodes['TINT'].inputs[7].default_value=(1.,1.,1.,1) if day else (.35,.52,1.,1); nt.nodes['BG'].inputs[1].default_value=1.9 if day else .055; nt.nodes['MP'].inputs['Rotation'].default_value=(0,0,math.radians(SUNROT))
    s=bpy.data.objects['sun']; az,el=math.radians(48),math.radians(33); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); s.rotation_euler=d.to_track_quat('Z','Y').to_euler(); s.data.energy=6.5 if day else .0; s.data.color=(1.,.90,.76); s.hide_render=not day
    for o in S.objects:
        if o.type=='LIGHT' and 'e' in o.data: o.data.energy=o.data['e']*(o.data['day'] if day else (4.5 if o.data['day']<=.31 else 1.))*LK
    for m in bpy.data.materials:
        if m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='EMISSION' and n.label.startswith('EM') and n.label[2:3].isdigit(): st=float(n.label[2:]); n.inputs[1].default_value=st*(.55 if day else 1.)*(.0 if (day and m.name in('farwin','nearwin')) else 1)
SUNROT=-60; LK=1.
def doors(opened):
    for o in S.objects:
        if 'leaf' in o: x,y,z,base,sw,op=o['leaf']; o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(base+(sw*op if opened else 0)),4,'Z')
def cam(c):
    k=bpy.data.cameras.get('cam') or bpy.data.cameras.new('cam'); o=bpy.data.objects.get('cam')
    if not o: o=bpy.data.objects.new('cam',k); S.collection.objects.link(o)
    k.type='PERSP'; k.lens=c.get('mm',20); k.sensor_width=36; k.clip_start=.03; k.clip_end=600; p,t=Vector(c['p']),Vector(c['t']); o.location=p; d=t-p; o.rotation_euler=Vector((d.x,d.y,0 if c.get('flat',1) else d.z)).to_track_quat('-Z','Y').to_euler(); k.shift_x=0; k.shift_y=c.get('sh',0 if not c.get('flat',1) else (d.z/Vector((d.x,d.y,0)).length)*k.lens/36); S.camera=o; S.view_settings.exposure=c.get('ev',0)
def shot(n,c,W,H,spp,out,md='day'):
    mode(md); doors(c.get('open',1)); cam(c)
    if md=='night': S.view_settings.exposure=c.get('evn',c.get('ev',0))
    S.render.resolution_x,S.render.resolution_y=W,H; S.cycles.samples=spp; S.render.filepath=out; t=time.time(); bpy.ops.render.render(write_still=True); print('RT',n,md,round(time.time()-t),flush=True)
q=.3048
def c(x,y,tx,ty,mm=17,z=1.5,tz=1.35,**k): return dict(p=(x*q,y*q,z),t=(tx*q,ty*q,tz),mm=mm,**k)
C=dict(
 hall=c(24.4,24.9,31.5,13.5,16,ev=1.0,evn=.6), hall2=c(33.6,23.0,25,19,17,ev=1.0,evn=.6), hall3=c(24.3,14.6,33,24.5,16,ev=1.0,evn=.6),
 living=c(20.6,26.7,12.5,37,16,ev=1.0,evn=.6), living2=c(9.4,27.0,20.5,33.5,16,ev=1.0,evn=.6),
 dining=c(23.4,16.4,15,10.8,17,ev=1.0,evn=.6), kitchen=c(22.2,18.0,14.5,23.5,15,ev=1.0,evn=.6), kitchen2=c(20.9,22.6,14,18.8,16,ev=1.0,evn=.6),
 bedgreen=c(10.9,24.9,2.0,16.0,15,ev=1.0,evn=.6), bedblue=c(12.3,9.9,4,1.5,16,ev=1.0,evn=.6), bedblue2=c(.9,10.0,10,1.0,16,ev=1.0,evn=.6),
 master=c(24.1,10.9,32,1,16,ev=1.0,evn=.6), master2=c(35.3,10.0,26,1.5,16,ev=1.0,evn=.6),
 bath=c(3.2,26.4,4.6,33,14,ev=1.05,evn=.75), bathb=c(16.9,7.4,14.4,.5,15,ev=1.05,evn=.75), powder=c(25.4,33.1,22.8,37,14,ev=1.05,evn=.75), dress=c(20.4,7.6,20.9,.5,15,ev=1.2,evn=1.),
 l1=c(31.5,28.9,29.9,26.0,15,ev=.8), l2=c(39.4,30.5,36.7,31.2,15,ev=.8), l3=c(33.0,28.9,33.0,34,18,ev=.8), mat=c(33.75,29.3,33.75,26.2,14,tz=.5,ev=.8), htv=c(32,21.5,23.6,20.1,15), ltv=c(13.5,31.0,21.1,33.4,15), dn=c(20.6,14.6,17.9,8.2,15), kt=c(19.8,20.3,21.4,25,15), ps=c(23.2,28.0,26.4,28.3,14), b2=c(9.0,20.6,8.6,25.4,15), b3=c(9.4,8.0,12.8,6.8,15), ms=c(26.6,8.6,36,7.6,15), dr2=c(21,3.6,18.5,5.75,14), bl=c(4.6,35.6,0,34.9,15), van=c(3.6,30.0,0,30.6,15),
 balcony=c(7.2,34.4,1.0,37.0,15,ev=.4), landing=c(39.6,27.4,28.4,28.6,16,ev=.8,evn=.6), stairs=c(28.6,26.3,28.3,37,17,tz=2.2,ev=.7,evn=.7),
 passage=c(39.5,37.4,33,27,15,ev=.5,evn=.6), stairs2=c(38.9,36.9,33,36.6,16,tz=.6,flat=0,ev=.7,evn=.7), lobby=c(24.4,16.9,16,10.8,16,ev=1.0,evn=.6), lobby2=c(16.5,8.9,17.5,17.0,16,ev=1.0,evn=.6), livingw=c(14,28,14,38,20,ev=1.0,evn=.6), balc=c(6.8,34.4,2.5,38,15,ev=.2,evn=.6), city=dict(p=(4,11.0,1.7),t=(4,40,-3),mm=22,flat=0,ev=-.3,evn=.8),
)
if __name__=='__main__':
    W,H,spp,md=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; load(); T_=os.environ.get('OUT','/home/claude/villa/t'); os.makedirs(T_,exist_ok=True)
    for n in (sys.argv[5:] or C): shot(n,C[n],W,H,spp,f'{T_}/{n}_{md}_{W}.png',md)
