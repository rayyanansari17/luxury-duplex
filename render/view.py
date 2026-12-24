import bpy,sys,math,os,json,time,mathutils
from mathutils import Vector,Matrix
S=None
def load():
    global S; bpy.ops.wm.open_mainfile(filepath='/home/claude/duplex/house.blend'); S=bpy.context.scene
    r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    c.max_bounces=9; c.diffuse_bounces=4; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=32; c.sample_clamp_indirect=3.; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.4; c.use_light_tree=True; r.use_persistent_data=True
    S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); n=nt.nodes.new; o=n('ShaderNodeOutputWorld'); b=n('ShaderNodeBackground'); b.name='BG'; e=n('ShaderNodeTexEnvironment'); e.image=bpy.data.images.get('wasteland_clouds_puresky_2k.hdr') or bpy.data.images.load('/home/claude/assets/raw/wasteland_clouds_puresky_2k.hdr'); m=n('ShaderNodeMapping'); m.name='MP'; t=n('ShaderNodeTexCoord'); mx=n('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.name='TINT'; L=nt.links.new; L(t.outputs['Generated'],m.inputs[0]); L(m.outputs[0],e.inputs[0]); L(e.outputs[0],mx.inputs[6]); L(mx.outputs[2],b.inputs[0]); L(b.outputs[0],o.inputs[0])
    sd=bpy.data.lights.new('sun','SUN'); sd.angle=.009; so=bpy.data.objects.new('sun',sd); S.collection.objects.link(so)
def mode(k):
    nt=S.world.node_tree; day=k=='day'; nt.nodes['TINT'].inputs[7].default_value=(1.,1.,1.,1) if day else (.35,.52,1.,1); nt.nodes['BG'].inputs[1].default_value=1.0 if day else .055; nt.nodes['MP'].inputs['Rotation'].default_value=(0,0,math.radians(SUNROT))
    s=bpy.data.objects['sun']; az,el=math.radians(48),math.radians(33); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); s.rotation_euler=d.to_track_quat('Z','Y').to_euler(); s.data.energy=5.2 if day else .0; s.data.color=(1.,.86,.68); s.hide_render=not day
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
F=3.96; E=1.6
C=dict(
 arrive=dict(evn=.9,p=(2.05,-.5,E),t=(9,-.35,1.45),mm=17),
 lift=dict(ev=.35,evn=.9,p=(1.45,-1.28,1.55),t=(-.6,.85,1.5),mm=15),
 lifto=dict(ev=.2,evn=.8,p=(6.3,.45,1.55),t=(.9,-.8,1.6),mm=22),
 sitout=dict(ev=.2,evn=.8,p=(9.0,-1.25,1.6),t=(11.7,-6.2,1.35),mm=16),
 lounge=dict(ev=.2,evn=.8,p=(9.0,-4.6,1.6),t=(12.0,.0,1.35),mm=17),
 sitview=dict(ev=.2,evn=.8,p=(10.95,-7.85,1.65),t=(10.75,-1.0,1.35),mm=17),
 door7=dict(p=(12.0,-4.9,1.6),t=(8.75,-3.85,1.75),mm=16,open=0),
 drawing=dict(p=(7.9,-7.4,E),t=(3.6,-3.6,2.5),mm=17,ev=.35),
 drawing2=dict(p=(8.2,-3.95,E),t=(1.0,-5.2,3.0),mm=16,ev=.35),
 stairs=dict(p=(5.6,-6.9,1.6),t=(.6,-6.2,2.3),mm=18,ev=.35),
 mirror=dict(p=(10.2,-9.36,1.6),t=(6.6,-9.36,1.6),mm=21,ev=.8),
 living=dict(p=(5.1,-11.2,1.6),t=(9.2,-14.6,1.45),mm=18,ev=.75),
 dining=dict(p=(5.3,-19.6,1.6),t=(9.2,-21.6,1.4),mm=18,ev=.75),
 namaz=dict(p=(10.1,-16.3,1.6),t=(6.7,-18.0,1.6),mm=18,ev=.75),
 kitchen=dict(p=(7.95,-25.7,1.6),t=(9.9,-23.2,1.35),mm=16,ev=.75),
 master=dict(p=(4.2,-22.0,1.55),t=(1.3,-18.2,1.4),mm=18,ev=.75),
 bath=dict(p=(2.35,-22.75,1.5),t=(.3,-23.3,1.35),mm=16,ev=.75),
 walk=dict(evn=.9,p=(11.75,-22.6,1.6),t=(11.55,-9,1.5),mm=19),
 walk4=dict(evn=.9,p=(11.6,-9.0,F+1.6),t=(11.6,-22,F+1.5),mm=19),
 void4=dict(p=(6.2,-8.6,F+1.6),t=(3.6,-3.4,F+.4),mm=17,ev=.35),
 terrace=dict(evn=.6,p=(10.75,.35,F+1.6),t=(10.15,-8,F+1.55),mm=17,open=0),
 living4=dict(p=(9.6,-8.8,F+1.6),t=(6.3,-14.4,F+1.4),mm=18,ev=.75),
 bed2=dict(p=(9.9,-20.9,F+1.6),t=(5.2,-23.6,F+1.4),mm=18,ev=.75),
 grasst=dict(p=(4.2,-.85,1.2),t=(5.6,-.9,0),mm=24,flat=0),
 guest=dict(p=(3.5,-15.35,1.55),t=(1.75,-11.2,1.4),mm=15,ev=.75),
 bed3=dict(p=(3.75,-14.0,F+1.55),t=(1.75,-10.0,F+1.4),mm=16,ev=.75),
 pantry=dict(p=(5.2,-20.0,F+1.6),t=(9.9,-18.2,F+1.35),mm=17,ev=.75),
 dressing=dict(p=(7.0,-25.6,F+1.6),t=(9.6,-28.0,F+1.3),mm=16,ev=1.2),

 master4=dict(p=(4.2,-22.0,F+1.55),t=(1.3,-18.2,F+1.4),mm=18,ev=.75),
 bstair=dict(ev=.45,evn=.7,p=(1.42,-30.45,1.6),t=(1.2,-24.5,1.95),mm=20),
 bstair2=dict(ev=.6,evn=.7,p=(2.0,-24.25,3.75),t=(.6,-28.2,2.3),mm=15,flat=0),
 bstair3=dict(ev=.55,evn=.7,p=(1.85,-29.6,F+1.62),t=(.95,-24.3,F+.55),mm=18,flat=0),
 facade2=dict(p=(33,19,3.0),t=(7.2,-12.2,.9),mm=34,flat=0,evn=.9),
 facade=dict(p=(27,15.5,-2.5),t=(7.5,-6,1.6),mm=26,flat=0,evn=.5),
)
if __name__=='__main__':
    W,H,spp,md=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; load(); T_=os.environ.get('OUT','/home/claude/duplex/t'); os.makedirs(T_,exist_ok=True)
    for n in (sys.argv[5:] or C): shot(n,C[n],W,H,spp,f'{T_}/{n}_{md}_{W}.png',md)
