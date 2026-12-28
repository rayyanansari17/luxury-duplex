"""pano.py W spp mode node... : 360 view of each viewpoint (day / night)"""
import view,json,sys,os,time,bpy,math
from mathutils import Vector
W,spp,md=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; d=json.load(open('nodes.json'))['nodes']; OUT=os.environ.get('OUT','pano'); os.makedirs(OUT,exist_ok=True)
EV={'day':dict(out=-.45,cov=.55,room=1.0,bath=1.05,clo=1.2),'night':dict(out=.95,cov=.55,room=.6,bath=.7,clo=.95)}
def cls(k,q):
    L=q['label'].lower()
    if k in('g0','e0'): return 'out'
    if k in('p0','p1','bal'): return 'cov'
    if 'dressing' in L: return 'clo'
    if 'bathroom' in L or 'powder' in L: return 'bath'
    return 'room'
view.load(); S=view.S; view.doors(True); view.mode(md); k=bpy.data.cameras.new('pano'); k.type='PANO'
try: k.panorama_type='EQUIRECTANGULAR'
except Exception: k.cycles.panorama_type='EQUIRECTANGULAR'
k.clip_start=.02; k.clip_end=700; o=bpy.data.objects.new('pano',k); S.collection.objects.link(o); S.camera=o; o.rotation_euler=(math.pi/2,0,0)   # centre of the picture looks towards +Y
r=S.render; r.resolution_x,r.resolution_y=W,W//2; r.image_settings.file_format='PNG' if os.environ.get('PNG') else 'JPEG'; r.image_settings.quality=96; S.cycles.samples=spp
for n in sys.argv[4:] or d:
    q=d[n]; f=f'{OUT}/{n}_{md}.'+('png' if os.environ.get('PNG') else 'jpg')
    if os.path.exists(f): continue
    if int(os.environ.get('TIER2W','0') or 0) and q['t']==2: r.resolution_x=int(os.environ['TIER2W']); r.resolution_y=r.resolution_x//2
    else: r.resolution_x,r.resolution_y=W,W//2
    o.location=q['p']; S.view_settings.exposure=EV[md][cls(n,q)]; r.filepath=f; t=time.time(); bpy.ops.render.render(write_still=True); print('RT',n,md,round(time.time()-t),flush=True)
