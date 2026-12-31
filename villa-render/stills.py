"""python3 stills.py W H spp name...   name = scene.camera[.theme][.clay|.night]"""
import sys,os
W,H,spp=map(int,sys.argv[1:4]); JOBS=sys.argv[4:]
import view,bpy
from view import c
def O(x,y,tx,ty,mm=17,z=1.45,tz=1.3,**k): return dict(p=(x,y,z),t=(tx,ty,tz),mm=mm,**k)
C=dict(view.C); C.update(board=O(6.6,.75,1.2,4.6,16,ev=.9),board2=O(.75,5.3,6.4,1.4,16,ev=.9),recep=O(7.75,4.9,14.0,2.35,17,ev=.9),recep2=O(13.3,4.95,8.4,1.0,16,ev=.9),
 lvw=c(9.6,27.4,20.2,33.6,16,z=1.35,tz=1.2,ev=1.0),lv3=c(19.6,27.0,12.0,36.2,17,z=1.35,tz=1.2,ev=1.0),ms=c(24.3,10.6,32.4,1,16,ev=1.0))
def pr(m): return [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
def hsv(name,h=.5,s=1.,v=1.):
    m=bpy.data.materials.get(name)
    if not m: print('no',name); return
    nt=m.node_tree
    for p in pr(m):
        i=p.inputs['Base Color']; n=nt.nodes.new('ShaderNodeHueSaturation'); n.inputs['Hue'].default_value=h; n.inputs['Saturation'].default_value=s; n.inputs['Value'].default_value=v
        if i.links: nt.links.new(i.links[0].from_socket,n.inputs['Color'])
        else: n.inputs['Color'].default_value=i.default_value
        nt.links.new(n.outputs[0],i)
def col(name,rgb,rough=None):
    m=bpy.data.materials.get(name)
    if not m: print('no',name); return
    for p in pr(m):
        i=p.inputs['Base Color']
        for l in list(i.links): m.node_tree.links.remove(l)
        i.default_value=(*rgb,1)
        if rough is not None and not p.inputs['Roughness'].links: p.inputs['Roughness'].default_value=rough
def swap(a,b):
    A,B=bpy.data.materials.get(a),bpy.data.materials.get(b)
    if not A or not B: print('no swap',a,b); return
    for me in bpy.data.meshes:
        for i,m in enumerate(me.materials):
            if m==A: me.materials[i]=B
WOOD=('walnut','walnutd')
def theme(k):
    if k=='midnight':
        for w in WOOD: hsv(w,.5,.35,.42)
        swap('calb','nero'); swap('emperador','nero'); col('silk',(.105,.098,.090)); col('v_greige',(.40,.36,.31)); col('v_cream',(.40,.36,.31)); col('v_stone',(.62,.57,.50)); col('v_forest',(.30,.095,.03)); hsv('rugt_',.5,.6,.42); hsv('rugs',.5,.6,.42); col('drapeK',(.13,.12,.11)); hsv('drapeK'); col('greige_l',(.10,.095,.09)); hsv('oakfloor',.5,.6,.45)
    if k=='oak':
        for w in WOOD: hsv(w,.515,.62,4.2)
        swap('calf','oakfloor'); hsv('oakfloor',.51,.55,2.1); hsv('emperador',.51,.45,3.2); col('v_greige',(.66,.61,.53)); col('v_cognac',(.40,.43,.33)); col('v_forest',(.27,.33,.24)); hsv('nero',.52,.4,9.); col('drapeK',(.62,.56,.47)); hsv('calb',.505,1.1,1.)
    if k=='emerald':
        swap('calb','verde'); col('silk',(.175,.225,.190)); col('v_greige',(.018,.115,.075)); col('v_cream',(.60,.54,.45)); col('v_cognac',(.56,.33,.07)); col('v_forest',(.56,.33,.07)); col('v_stone',(.60,.54,.45)); swap('emperador','verde'); hsv('rugt_',.5,.8,.8)
def clay():
    m=bpy.data.materials.new('clay'); m.use_nodes=True; p=pr(m)[0]; p.inputs['Base Color'].default_value=(.62,.60,.57,1); p.inputs['Roughness'].default_value=.75
    for me in bpy.data.meshes:
        for i,x in enumerate(me.materials):
            if x and not any(x.name.startswith(k) for k in('glass','sheer','led','opal','mirror','p_','leaf','crystal')) and x.name not in('ledsoft','ledc'): me.materials[i]=m
if __name__=='__main__':
    out=os.environ.get('OUT','/home/claude/villa/st'); os.makedirs(out,exist_ok=True); B=os.path.dirname(os.path.abspath(__file__)); import fin,cv2
    for j in JOBS:
        a=j.split('.'); os.environ['BLEND']=f'/home/claude/villa/{"office" if a[0]=="office" else "house"}.blend'; view.load()
        for t in a[2:]:
            if t=='clay': clay()
            elif t!='night': theme(t)
        f=f'{out}/{j.replace(".","_")}.png'; view.shot(j,C[a[1]],W,H,spp,f,'night' if 'night' in a else 'day'); im=cv2.imread(f); cv2.imwrite(f[:-3]+'jpg',im if 'clay' in a else fin.fin(im,con=.26,lift=.05),[1,95]); os.remove(f)
