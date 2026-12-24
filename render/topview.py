"""furnished top view of a floor, roof lifted off:  topview.py 3|4 pixels spp"""
import view,bpy,bmesh,sys,math,re,time
from mathutils import Vector,Matrix
fl,PX,spp=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); F=3.96; z0=F if fl==4 else 0.; cut=z0+2.35
view.load(); view.doors(True); view.mode('day'); S=view.S; S.view_settings.exposure=-.1
kill=[]
for o in list(S.objects):
    if o.type=='LIGHT':
        if o.name!='sun': kill.append(o)
        continue
    if o.type!='MESH': continue
    M=o.matrix_world; zs=[(M@Vector(c)).z for c in o.bound_box]; lo,hi=min(zs),max(zs); xs=[(M@Vector(c)) for c in o.bound_box]
    n=o.name.split('.')[0]
    if n=='out' or 'trees' in [c.name for c in o.users_collection] or min(v.x for v in xs)>14 or max(v.y for v in xs)<-31.5 or min(v.y for v in xs)>2.2 or max(v.x for v in xs)<-.6: kill.append(o); continue
    if lo>cut-.02 or (hi<z0-6): kill.append(o); continue
    if hi>cut and n in('pr','bl','rose','fl','lf','gr'): kill.append(o); continue
    if hi>cut and max(v.x for v in xs)-min(v.x for v in xs)>3 or (hi>cut and hi-lo>3) or (hi>cut and o.data.users==1):
        me=o.data.copy() if o.data.users>1 else o.data; o.data=me; bm=bmesh.new(); bm.from_mesh(me); I=M.inverted(); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=I@Vector((0,0,cut)),plane_no=(I.to_3x3()@Vector((0,0,1))).normalized(),clear_outer=True); bm.to_mesh(me); bm.free()
bpy.data.batch_remove(kill)
# solid tops for the cut walls
src=open('arch.py').read(); G={}; exec(open('plan.py').read().split('def svg')[0],G); WL,OL=G['W'],G['O']
cap=bpy.data.materials.new('cap'); cap.use_nodes=True; p=[n for n in cap.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; p.inputs['Base Color'].default_value=(.012,.045,.036,1); p.inputs['Roughness'].default_value=.6
v=[];f=[]
def cb(x0,y0,x1,y1): k=len(v); v.extend([(x0,y0,cut),(x1,y0,cut),(x1,y1,cut),(x0,y1,cut)]); f.append((k,k+1,k+2,k+3))
for ax,c,a,b,za,zb,t in WL:
    if za<=z0+1 and zb>=cut or (za<=z0+.1 and zb>=z0+2.5):
        seg=[(a,b)]
        for (ax2,c2,a2,b2,zz0,zz1,k) in OL:
            if ax2==ax and abs(c2-c)<.22 and zz0<cut<zz1: seg=[(s,e) for q,w in seg for s,e in((q,min(w,a2)),(max(q,b2),w)) if e-s>.01]
        for s,e in seg: cb(s,c-t-.02,e,c+t+.02) if ax=='x' else cb(c-t-.02,s,c+t+.02,e)
me=bpy.data.meshes.new('cap'); me.from_pydata(v,[],f); me.materials.append(cap); S.collection.objects.link(bpy.data.objects.new('cap',me))
s=bpy.data.objects['sun']; d=Vector((.45,.35,1.)).normalized(); s.rotation_euler=d.to_track_quat('Z','Y').to_euler(); s.data.energy=3.4; s.data.angle=.06; s.data.color=(1.,.95,.88); S.world.node_tree.nodes['BG'].inputs[1].default_value=.95
k=bpy.data.cameras.new('top'); k.type='ORTHO'; k.ortho_scale=33.6; k.clip_end=200; o=bpy.data.objects.new('top',k); S.collection.objects.link(o); S.camera=o; o.location=(6.62,-14.75,60); o.rotation_euler=(0,0,math.radians(-90))   # front of the house points to the left... x axis of picture = -Y
S.render.film_transparent=True; S.render.image_settings.color_mode='RGBA'; S.render.resolution_x=PX; S.render.resolution_y=int(PX*14.4/33.6); S.cycles.samples=spp; S.cycles.max_bounces=6; S.render.filepath=f'/home/claude/duplex/top{fl}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('RT top',fl,round(time.time()-t))
