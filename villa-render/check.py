import view,json,math,bpy
from mathutils import Vector
view.load(); view.doors(True); d=json.load(open('nodes.json')); S=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get(); SK=('glass','glassw','sheer','glassedge','drape')
def ray(o,v,L):
    o=Vector(o); v=Vector(v).normalized(); t=0
    for _ in range(12):
        h,p,n,i,ob,m=S.ray_cast(dg,o,v,distance=L-t)
        if not h: return None
        me=ob.data; mt=me.materials[me.polygons[i].material_index].name if ob.type=='MESH' and i<len(me.polygons) and me.materials else ''
        if mt.startswith(SK) and mt!='drapeA': t+=(p-o).length+.004; o=p+v*.004; continue
        return (t+(p-o).length,ob.name,mt)
for k,q in d['nodes'].items():
    b=[]
    for hh in(0,-.5,-.9):
        for a in range(0,360,20):
            r=ray((q['p'][0],q['p'][1],q['p'][2]+hh),(math.cos(math.radians(a)),math.sin(math.radians(a)),0),.27)
            if r: b.append((hh,a,round(r[0],2),r[1][:14],r[2]))
    if b: print('NEAR',k,len(b),b[:3])
for a,b in d['edges']:
    p,q=Vector(d['nodes'][a]['p']),Vector(d['nodes'][b]['p'])
    for hh in(0,-.45): 
        r=ray(p+Vector((0,0,hh)),q-p,(q-p).length)
        if r: print('EDGE',a,b,hh,round(r[0],2),r[1],r[2])
