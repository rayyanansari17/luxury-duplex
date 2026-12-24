"""pano.py W spp mode node... : 360 view of each viewpoint (day / night)"""
import view,json,sys,os,time,bpy,math
from mathutils import Vector
W,spp,md=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; d=json.load(open('nodes.json'))['nodes']; OUT=os.environ.get('OUT','pano'); os.makedirs(OUT,exist_ok=True)
EV={'day':dict(out=.0,cov=.25,dbl=.35,room=.7,bath=.85,clo=1.25,bst=.85),'night':dict(out=1.0,cov=.8,dbl=.1,room=.45,bath=.6,clo=.95,bst=.8)}
def cls(k,q):
    x,y,z=q['p']; L=q['label'].lower()
    if 'lift' in L and x<1.7: return 'cov'
    if 'closet' in L: return 'clo'
    if 'back stairs' in L: return 'bst'
    if 'washroom' in L or 'bathroom' in L or 'closet' in L or 'store' in L or 'utility' in L: return 'bath'
    if x>8.7 and y>-8.2: return 'cov' if z<3 else 'out'
    if x>10.56 or y>-1.5 or y<-28.4: return 'out'
    if y>-8.7 or k in('sm','sl','u0','u1','d5'): return 'dbl'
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
