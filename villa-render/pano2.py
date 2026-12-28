"""pano2.py node... : each viewpoint at double sharpness: 8192 px middle band, 4096 px ceiling and floor"""
import view,json,sys,os,time,bpy,math
from mathutils import Vector
md='day'; d=json.load(open('nodes.json'))['nodes']; OUT=os.environ.get('OUT','pano'); os.makedirs(OUT,exist_ok=True)
EV={'day':dict(out=-.45,cov=.55,room=1.0,bath=1.05,clo=1.2),'night':dict(out=.95,cov=.55,room=.6,bath=.7,clo=.95)}
def cls(k,q):
    L=q['label'].lower()
    if 'landing' in L: return 'cov'
    if 'balcony' in L: return 'bal'
    if 'dressing' in L: return 'clo'
    if 'bathroom' in L or 'powder' in L: return 'bath'
    return 'room'
EV['day']=dict(cov=.45,bal=.25,room=.95,bath=1.05,clo=1.15)
view.load(); S=view.S; view.doors(True); view.mode(md); k=bpy.data.cameras.new('pano'); k.type='PANO'
try: k.panorama_type='EQUIRECTANGULAR'
except Exception: k.cycles.panorama_type='EQUIRECTANGULAR'
k.clip_start=.02; k.clip_end=700; o=bpy.data.objects.new('pano',k); S.collection.objects.link(o); S.camera=o; o.rotation_euler=(math.pi/2,0,0)   # centre of the picture looks towards +Y
r=S.render; r.image_settings.file_format='JPEG'; r.image_settings.quality=97; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x=0,1
LOW=int(os.environ.get('LOW','0'))
for a_ in sys.argv[1:] or d:
    n,_,PARTS=a_.partition(':'); q=d[n]; o.location=q['p']; S.view_settings.exposure=EV[md][cls(n,q)]
    for part,W,spp,a,b in((('all',LOW,8,0,1),) if LOW else (('band',8192,int(os.environ.get('SPP','6')),.24,.76),('top',4096,8,.71,1.),('bot',4096,8,0.,.29))):
        if PARTS and part not in PARTS.split('+'): continue
        f=f'{OUT}/{n}_{part}.jpg'
        if os.path.exists(f): continue
        r.resolution_x,r.resolution_y=W,W//2; S.cycles.samples=spp; r.border_min_y,r.border_max_y=a,b; r.filepath=f; t=time.time(); bpy.ops.render.render(write_still=True); print('RT',n,part,round(time.time()-t),flush=True)
