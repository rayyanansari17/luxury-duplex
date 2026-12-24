import bpy,json,numpy as np,sys,math
from mathutils import Vector,Matrix
A='/home/claude/assets/'
bpy.ops.wm.read_factory_settings(use_empty=True)
def wbb(o):
    P=np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]); return P.min(0),P.max(0)
def imp(f):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A+'glb/'+f+'.glb'); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in b]
def islands(o,box,skip=()):
    """copy of the loose parts of o whose bounds lie inside box"""
    me=o.data; n=len(me.vertices); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world); v=v@M[:3,:3].T+M[:3,3]
    _,w=np.unique(np.round(v,3),axis=0,return_inverse=True); w=w.ravel(); m=w.max()+1
    e=np.empty(len(me.edges)*2,np.int64); me.edges.foreach_get('vertices',e); e=w[e.reshape(-1,2)]
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    k,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(m,m)),directed=False); lv=lab[w]
    lo=np.full((k,3),9e9); hi=np.full((k,3),-9e9); np.minimum.at(lo,lv,v); np.maximum.at(hi,lv,v)
    ok=np.ones(k,bool)
    for i in range(3): ok&=(lo[:,i]>=box[0][i])&(hi[:,i]<=box[1][i])
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); sel=ok[lv]
    bmesh.ops.delete(bm,geom=[q for q in bm.verts if not sel[q.index]],context='VERTS')
    if skip:
        idx=[i for i,mt in enumerate(me.materials) if any(mt.name.endswith(s) for s in skip)]; bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in idx],context='FACES')
    nm=me.copy(); bm.to_mesh(nm); bm.free(); q=bpy.data.objects.new('isl',nm); q.matrix_world=o.matrix_world.copy(); bpy.context.scene.collection.objects.link(q); return q
def pack(name,objs,scale=1.,rot=0,base=True,ctr=True,to=None):
    """join, put on the floor centred at the origin, front facing -Y"""
    bpy.context.view_layer.update(); objs=[o for o in objs if o.type=='MESH']; assert objs,name
    dup=[]
    for o in objs:
        q=o.copy(); q.data=o.data.copy(); q.parent=None; q.matrix_world=o.matrix_world.copy(); bpy.context.scene.collection.objects.link(q)
        q.data.transform(q.matrix_world); q.matrix_world=Matrix(); dup.append(q)
    bpy.ops.object.select_all(action='DESELECT')
    for q in dup: q.select_set(True)
    bpy.context.view_layer.objects.active=dup[0]
    if len(dup)>1: bpy.ops.object.join()
    q=bpy.context.view_layer.objects.active; q.name=name; q.data.name=name; q.data.transform(Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Scale(scale,4))
    v=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); lo,hi=v.min(0),v.max(0)
    q.data.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2] if base else -hi[2]))); 
    c=bpy.data.collections.new('P_'+name); LIB.append(c); bpy.context.scene.collection.objects.unlink(q); c.objects.link(q); print('P',name,np.round(hi-lo,2),len(q.data.polygons),flush=True); return q
LIB=[]
def wipe(objs):
    for o in objs: bpy.data.objects.remove(o)
pick=lambda O,names=(),box=None:[o for o in O if o.type=='MESH' and (not names or any(o.name.startswith(n) for n in names)) and (box is None or (all(wbb(o)[0][i]>=box[0][i] and wbb(o)[1][i]<=box[1][i] for i in range(3))))]
for n,f,s in(('royal','sofa-patricia',.00115),('curve','GlamVelvetSofa',1.18),('leather','SheenWoodLeatherSofa',1.),('pouf','SpecularSilkPouf',1.),('lounge','SheenChair',1.05),('swing','WickerChair',1.05),('flowers','GlassVaseFlowers',1.5)):
    O=imp(f); pack(n,O,s); wipe(O)
O=imp('DiffuseTransmissionPlant'); pack('caladium',[o for o in O if 'fly' not in o.name.lower()],1.25); wipe(O)
O=imp('bedroom')
pack('bed',pick(O,('Bedsheets','Matress','WoodFurniture_0006','WoodFurniture_0007','StainlessSmooth_0005')),1.18)
pack('night',pick(O,('WoodFurniture_0001','StainlessSmooth_0001','Aluminium_0003','Aluminium_0004','Aluminium_0005','LampGlass_0001','LampGlass_0004','LampMetal_0002','LampEmitter_0002')),1.15)
pack('dresser',pick(O,('WoodFurniture_0004','StainlessSmooth_0003','Aluminium_0002','DecoPlant','Vase_','Rocks','Glass','WoodFurniture_0002','Mirror_0001')),1.25,-90)
pack('shag',pick(O,('Carpet',)),1.3); wipe(O)
O=imp('contemporary-bathroom')
pack('vanity',pick(O,box=((-2.6,1.85,-.1),(0,2.6,2.6))),1.); 
pack('tub',pick(O,('Bathtube','Foam','StainlessRough'))+pick(O,box=((-2.5,.1,-.1),(-.6,1.05,1.05)),names=('Stainless',)),1.05)
wipe(O)
O=imp('salle-de-bain'); pack('vanity2',[o for o in pick(O,box=((-17.1,-22.3,0),(-7,7,25))) if not o.name.startswith(('Wall','Bin'))],.088,90); wipe(O)
O=imp('grey-and-white-room'); pack('fern',pick(O,('PlantPot','Dirt','Branches','Leaves'),((.3,-.6,-.1),(1.4,.4,1))),1.45); wipe(O)
O=imp('country-kitchen')
pack('cooker',pick(O,('Cooker','Burners')),1.); pack('hood',pick(O,('ExtractorHood',)),1.); pack('pots',pick(O,('SteelPot','PotHandles')),1.); pack('kettle',pick(O,('Kettle',)),1.); pack('microwave',pick(O,('Microwave',)),1.)
pack('board',pick(O,('Sliced','Mushroom','Tomato','Pepper','Chopping','Carrots')),1.); pack('place',pick(O,('Plates','Cutlery','TableMats','WineGlasses'),((-.5,.8,.8),(.8,2.4,1.3))),1.); pack('utensils',pick(O,('Utensils',)),1.); wipe(O)
O=imp('interior-scene'); o=[x for x in O if x.type=='MESH'][0]; s=.088
def I(n,box,skip=(),sc=s,**k): q=islands(o,box,skip); pack(n,[q],sc,**k); bpy.data.objects.remove(q)
I('sofa',((-16,17.3,-16.5),(16,31.8,-3.5)),('34',)); I('table',((-6.6,2.4,-16.4),(6.6,15.6,-7)),('75',)); I('side',((16,22,-16.4),(25,31.6,-4)),('62','75')); I('vases',((22.3,15.5,-16.4),(28.6,25,-9)),())
I('globes',((-6,-3,7),(9.2,6.5,21.8)),('87','42','75'),sc=.12,base=False); I('drape',((27,19,-16.2),(31.6,31.7,21.8)),('45','42','75'),sc=.0805)
wipe(O)
def treemat(n,img,bark=False,tint=(1,1,1),trans=.35):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1); nt.links.new(t.outputs[0],mx.inputs[6]); nt.links.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.9 if bark else .45
    if not bark:
        tr=nt.nodes.new('ShaderNodeBsdfTranslucent'); nt.links.new(mx.outputs[2],tr.inputs[0]); a=nt.nodes.new('ShaderNodeMixShader'); a.inputs[0].default_value=trans; tp=nt.nodes.new('ShaderNodeBsdfTransparent'); b=nt.nodes.new('ShaderNodeMixShader'); g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.5; L=nt.links.new; L(t.outputs[1],g.inputs[0]); L(p.outputs[0],a.inputs[1]); L(tr.outputs[0],a.inputs[2]); L(g.outputs[0],b.inputs[0]); L(tp.outputs[0],b.inputs[1]); L(a.outputs[0],b.inputs[2]); L(b.outputs[0],nt.nodes['Material Output'].inputs[0])
    return m
Z=A+'npm/node_modules/@dgreenheck/ez-tree/src/lib/assets/'
BK=treemat('bark',Z+'bark/oak_color_1k.jpg',True); LM={k:treemat('leaf_'+k,Z+f'leaves/{k}_color.png',tint=t) for k,t in(('ash',(.75,.95,.6)),('aspen',(.7,1,.6)),('oak',(.72,.9,.55)),('pine',(.6,.9,.6)))}
for n,h in(('ash_s',3.0),('ash_m',7.5),('aspen_s',2.7),('aspen_m',7.),('oak_s',2.6),('oak_m',7.),('bush1',1.0),('bush2',.95),('bush3',.75)):
    j=json.load(open(A+f'trees/{n}.json')); obs=[]
    for part,mt in((j['b'],BK),(j['l'],LM[j['lt']])):
        v=np.array(part['p']).reshape(-1,3)[:,[0,2,1]]*np.array((1,-1,1)); i=np.array(part['i']); me=bpy.data.meshes.new(n); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(len(i)); me.loops.foreach_set('vertex_index',i); f=len(i)//3; me.polygons.add(f); me.polygons.foreach_set('loop_start',np.arange(f)*3); me.polygons.foreach_set('loop_total',np.full(f,3)); uv=me.uv_layers.new(); uv.data.foreach_set('uv',np.array(part['u']).reshape(-1,2)[i].ravel()); me.materials.append(mt); me.polygons.foreach_set('use_smooth',np.ones(f,bool)); me.update(); me.validate(); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); obs.append(o)
    H=max(o.dimensions.z for o in obs); bpy.context.view_layer.update(); H=max(wbb(o)[1][2] for o in obs)-min(wbb(o)[0][2] for o in obs); pack(n,obs,h/H); wipe(obs)
for m in bpy.data.materials: m.use_fake_user=True
bpy.data.libraries.write('/home/claude/duplex/lib.blend',set(LIB),fake_user=True,path_remap='ABSOLUTE',compress=False); 
