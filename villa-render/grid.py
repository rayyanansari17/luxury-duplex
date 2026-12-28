"""free-walking map: which 5 cm cells a person can stand in, and which cells block the eye"""
import view,bpy,json,numpy as np,cv2
from mathutils import Vector
view.load(); view.doors(True); S=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
c=.05; X0,Y0=-.3,-.3; W,H=int(12.9/c),int(12.3/c); q=.3048
SKIP=('pleaf','leaf','p_','crystal','sheer','blade'); SEE=('glass','fluted')
def scan(zs,eye):
    occ=np.zeros((H,W),np.uint8)
    def run(o,d,L):
        t=0; n=0
        while t<L and n<80:
            h,p,nr,i,ob,m=S.ray_cast(dg,o+d*t,d,distance=L-t); n+=1
            if not h: break
            me=ob.data; mt=me.materials[me.polygons[i].material_index].name if ob.type=='MESH' and i<len(me.polygons) and me.materials and me.materials[me.polygons[i].material_index] else ''
            t=(p-o).length+.002
            if mt.startswith(SKIP) or (eye and mt.startswith(SEE)) or ob.name.startswith(('fern','areca')) : continue
            a,b=int((p.x-X0)/c),int((p.y-Y0)/c)
            if 0<=a<W and 0<=b<H: occ[b,a]=255
    for z in zs:
        for j in range(H*2): run(Vector((X0,Y0+c*(j+.5)/2,z)),Vector((1,0,0)),W*c)
        for i in range(W*2): run(Vector((X0+c*(i+.5)/2,Y0,z)),Vector((0,1,0)),H*c)
    return occ
low=scan((.12,.25,.42,.6,.74,.95,1.3,1.6),False); eye=scan((1.48,1.58),True)
xy=lambda x,y:(int((x*q-X0)/c),int((y*q-Y0)/c))
# stairs are looked at, not walked on
for (a,b,d,e) in((26.9,29.75,30.0,38.3),(29.9,35.2,36.35,38.3)): p,r_=xy(a,b),xy(d,e); cv2.rectangle(low,p,r_,255,-1)
R=.17; k=int(round(R/c))*2+1; fat=cv2.dilate(low,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))); free=(fat==0).astype(np.uint8); n,l,s,ce=cv2.connectedComponentsWithStats(free,connectivity=4)
seeds=dict(landing=(33.6,27.85),hall=(28,22),passage=(24.4,27.8),living=(16,27.4),balcony=(6,35.6),lobby=(18,11.5),kitchen=(18.6,21),green=(10,19.4),bathL=(4.2,28.3),blue=(10,9.7),master=(25.2,9),bath=(16.4,6.2),dress=(20.6,5.3),powder=(24.2,34.6),lane=(9.1,31),common=(38.5,33))
main=l[xy(28,22)[1],xy(28,22)[0]]; print('area m2',round(s[main][4]*c*c,1))
for m,(x,y) in seeds.items(): a,b=xy(x,y); print(m,'reached' if l[b,a]==main else 'CUT OFF (%d)'%l[b,a],end='; ')
walk=(l==main).astype(np.uint8)*255; cv2.imwrite('walk.png',walk); cv2.imwrite('eye.png',eye); cv2.imwrite('low.png',low); json.dump(dict(c=c,x0=X0,y0=Y0,w=W,h=H),open('grid.json','w'))
v=np.zeros((H,W,3),np.uint8)+40; v[walk>0]=(120,200,120); v[low>0]=(200,200,200); v[eye>0]=(60,60,230); cv2.imwrite('t/grid.png',cv2.resize(v[::-1],None,fx=4,fy=4,interpolation=0))
