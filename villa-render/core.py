import bpy,math,numpy as np,random
from mathutils import Vector,Matrix
A='/home/claude/assets/'; rng=np.random.default_rng(5); random.seed(5)
D=bpy.data
# ------------------------------------------------ node helper + materials
MAT={}
class N:
    def __init__(s,name):
        m=D.materials.new(name); m.use_nodes=True; s.m=m; s.nt=m.node_tree; s.nt.nodes.clear(); s.out=s.n('ShaderNodeOutputMaterial'); MAT[name]=m
    def n(s,t,**k):
        q=s.nt.nodes.new(t)
        for a,b in k.items(): setattr(q,a,b)
        return q
    def l(s,a,b): s.nt.links.new(a,b)
    def math(s,op,a,b=0.,c=None,clamp=False):
        q=s.n('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b)+((c,) if c is not None else ())):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: s.l(v,q.inputs[i])
        return q.outputs[0]
    def vm(s,op,a,b=None,scale=None):
        q=s.n('ShaderNodeVectorMath',operation=op)
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(tuple,list)): q.inputs[i].default_value=v
            else: s.l(v,q.inputs[i])
        if scale is not None: q.inputs['Scale'].default_value=scale
        return q.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        q=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode)
        for i,v in ((0,f),(6,a),(7,b)):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            elif isinstance(v,(tuple,list)): q.inputs[i].default_value=(*v,1)
            else: s.l(v,q.inputs[i])
        return q.outputs[2]
    def rng(s,v,a,b,c=0.,d=1.,smooth=True):
        q=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR'); s.l(v,q.inputs[0])
        for i,x in enumerate((a,b,c,d)): q.inputs[i+1].default_value=x
        return q.outputs[0]
    def noise(s,v,sc,det=4,rough=.55,dist=0.):
        q=s.n('ShaderNodeTexNoise'); s.l(v,q.inputs['Vector']); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=rough; q.inputs['Distortion'].default_value=dist; return q
    def pos(s): return s.n('ShaderNodeNewGeometry').outputs['Position']
    def uv(s): return s.n('ShaderNodeTexCoord').outputs['UV']
    def img(s,f,v,scale=(1,1,1),rot=0,data=False):
        mp=s.n('ShaderNodeMapping'); s.l(v,mp.inputs[0]); mp.inputs['Scale'].default_value=scale; mp.inputs['Rotation'].default_value=(0,0,rot); t=s.n('ShaderNodeTexImage'); t.image=D.images.load(f,check_existing=True); s.l(mp.outputs[0],t.inputs[0])
        if data: t.image.colorspace_settings.name='Non-Color'
        return t.outputs[0]
    def bump(s,h,st=.2,d=.002):
        q=s.n('ShaderNodeBump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=d; s.l(h,q.inputs['Height']); return q.outputs[0]
    def pbr(s,c=(.8,.8,.8),r=.5,metal=0.,nrm=None,out=True,**k):
        p=s.n('ShaderNodeBsdfPrincipled')
        for nm,v in (('Base Color',c),('Roughness',r),('Metallic',metal),('Normal',nrm),*k.items()):
            if v is None: continue
            nm=nm.replace('_',' ')
            if isinstance(v,(int,float)): p.inputs[nm].default_value=v
            elif isinstance(v,(tuple,list)): p.inputs[nm].default_value=(*v,1) if len(v)==3 else v
            else: s.l(v,p.inputs[nm])
        if out: s.l(p.outputs[0],s.out.inputs[0])
        return p.outputs[0]
def marble(name,base,v1,v2,size=(1.2,1.2),rough=.055,scale=1.,joint=(.62,.6,.57),jw=.0016,floor=True,w1=.018,w2=.03,cloud=(.93,.93,.94)):
    s=N(name); p=s.pos(); q=s.vm('MULTIPLY',p,(1/size[0],1/size[1],0. if floor else 1/size[1])); cell=s.vm('FLOOR',q); wn=s.n('ShaderNodeTexWhiteNoise',noise_dimensions='3D'); s.l(cell,wn.inputs[0]); off=s.vm('SCALE',wn.outputs['Color'],scale=23.); p2=s.vm('ADD',p,off)
    w=s.noise(p2,.55*scale,5,.6); warp=s.vm('SCALE',s.vm('SUBTRACT',w.outputs['Color'],(.5,.5,.5)),scale=2.6/scale); p3=s.vm('ADD',p2,warp)
    a=s.noise(p3,.42*scale,3,.45).outputs[0]; b=s.noise(s.vm('ADD',p3,(7.3,1.7,4.1)),1.25*scale,6,.6).outputs[0]
    va=s.rng(s.math('ABSOLUTE',s.math('SUBTRACT',a,.5)),0,w1,1,0); vaw=s.rng(s.math('ABSOLUTE',s.math('SUBTRACT',a,.5)),0,w1*5,1,0); vb=s.rng(s.math('ABSOLUTE',s.math('SUBTRACT',b,.5)),0,w2*.45,1,0)
    thin=s.noise(p2,1.1*scale,2).outputs[0]; ma=s.math('MULTIPLY',va,s.rng(thin,.35,.62)); mb=s.math('MULTIPLY',vb,s.rng(thin,.42,.7)); cl=s.noise(p3,.9*scale,6).outputs[0]
    c=s.mix(s.rng(cl,.35,.7),base,tuple(x*y for x,y in zip(base,cloud))); c=s.mix(s.math('MULTIPLY',vaw,.38),c,tuple(.5*x+.5*y for x,y in zip(base,v1))); c=s.mix(s.math('MULTIPLY',ma,.8),c,v1); c=s.mix(s.math('MULTIPLY',mb,.55),c,v2)
    if jw:
        f=s.vm('FRACTION',q); sp=s.n('ShaderNodeSeparateXYZ'); s.l(f,sp.inputs[0]); j=None
        for i,z in ((0,size[0]),(1,size[1])) if floor else ():
            e=s.math('MULTIPLY',s.math('MINIMUM',sp.outputs[i],s.math('SUBTRACT',1.,sp.outputs[i])),z); g=s.math('LESS_THAN',e,jw); j=g if j is None else s.math('MAXIMUM',j,g)
        if j is not None: c=s.mix(j,c,joint)
    s.pbr(c,s.rng(cl,.2,.8,rough*.8,rough*1.5),Specular_IOR_Level=.5,Coat_Weight=.3,Coat_Roughness=.03); return s.m
marble('calacatta',(.66,.645,.615),(.25,.225,.20),(.46,.33,.17),w1=.024)
marble('calawall',(.67,.655,.625),(.24,.215,.195),(.46,.32,.16),size=(50,50),floor=False,rough=.07,jw=0,scale=.8,w1=.02)
marble('emperador',(.115,.062,.036),(.55,.42,.30),(.34,.22,.13),size=(50,50),floor=False,jw=0,scale=1.3,w1=.010,w2=.02)
marble('nero',(.012,.012,.013),(.62,.58,.52),(.42,.30,.14),size=(50,50),floor=False,jw=0,scale=1.1,w1=.006,w2=.014)
marble('verde',(.012,.060,.045),(.55,.62,.55),(.10,.25,.19),size=(50,50),floor=False,jw=0,scale=1.4,w1=.008,w2=.03)
marble('stone',(.52,.48,.42),(.40,.36,.30),(.60,.56,.50),size=(.6,1.2),rough=.42,scale=1.6,jw=.003,joint=(.25,.23,.2))
marble('stonew',(.47,.415,.34),(.33,.275,.21),(.56,.50,.42),size=(50,50),floor=False,rough=.45,scale=2.2,jw=0,w1=.05,w2=.09,cloud=(.80,.79,.77))
def wood(name,f,sc,tint=(1,1,1),r=.32,rot=0,planks=False,sat=1.,val=1.,coat=.25):
    s=N(name); c=s.img(f,s.uv(),(sc[0],sc[1],1),rot); h=s.n('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=val; s.l(c,h.inputs['Color']); c2=s.mix(1.,h.outputs[0],tint,'MULTIPLY'); bw=s.n('ShaderNodeRGBToBW'); s.l(c,bw.inputs[0]); s.pbr(c2,s.rng(bw.outputs[0],.02,.5,r*1.2,r*.8,False),nrm=s.bump(bw.outputs[0],.12,.0012),Coat_Weight=coat,Coat_Roughness=.12); return s.m
T=A+'tex/'
import glob
g=lambda p:sorted(glob.glob(T+p))[0]
wood('walnut',g('salle-de-bain/1_*'),(1/1.6,1/1.07),(.78,.68,.60),.30,sat=.85,val=.72)
wood('walnutd',g('salle-de-bain/1_*'),(1/1.6,1/1.07),(.5,.42,.37),.34,sat=.7,val=.55)
wood('oakfloor',g('wooden-staircase/4_*'),(1/2.3,1/1.35),(.92,.86,.78),.28,sat=.72,val=.95)
wood('deck',g('salle-de-bain/2_*'),(1/2.0,1/1.5),(1.5,1.3,1.1),.5,sat=1.,coat=0)
wood('bedwood',g('salle-de-bain/1_*'),(1/1.6,1/1.07),(.6,.52,.46),.30,sat=.8,val=.62)
def simple(name,c,r=.5,metal=0.,nz=0.,bs=0,bst=.1,**k):
    s=N(name); col=c; nr=None
    if nz: q=s.noise(s.pos(),nz,4).outputs[0]; col=s.mix(s.rng(q,.3,.7),tuple(x*.93 for x in c),tuple(min(1,x*1.04) for x in c))
    if bs: nr=s.bump(s.noise(s.pos(),bs,3).outputs[0],bst,.002)
    s.pbr(col,r,metal,nr,**k); return s.m
simple('plaster',(.69,.655,.605),.75,nz=1.5,bs=160,bst=.05); simple('white',(.72,.70,.665),.5); simple('ceil',(.80,.79,.765),.85); simple('extw',(.74,.71,.66),.8,nz=2,bs=60,bst=.15)
simple('warmgrey',(.50,.465,.42),.7,nz=2,bs=140,bst=.05); simple('sage',(.30,.335,.275),.7,nz=2,bs=140,bst=.05); simple('teal',(.035,.095,.095),.6,nz=2)
simple('gold',(.78,.55,.27),.24,1.,bs=300,bst=.03); simple('goldp',(.86,.62,.30),.09,1.); simple('bronze',(.10,.075,.055),.35,1.); simple('black',(.012,.012,.013),.35,.0); simple('steel',(.62,.62,.62),.22,1.); simple('chrome',(.85,.85,.85),.05,1.)
simple('mirror',(.93,.94,.94),.005,1.); simple('ceramic',(.86,.86,.85),.07,Coat_Weight=.6,Coat_Roughness=.03); simple('soil',(.035,.022,.014),.95,bs=60,bst=1.); simple('planter',(.60,.565,.51),.6,nz=3,bs=90,bst=.15); simple('charcoal',(.045,.045,.047),.45)
simple('conc',(.42,.40,.37),.85,nz=.7); simple('asph',(.055,.055,.058),.9,nz=2); simple('lawn',(.05,.095,.022),.95,nz=.6)
def velvet(name,c,r=.85,sheen=.7,bs=420,bst=.12):
    s=N(name); q=s.noise(s.pos(),9,4).outputs[0]; col=s.mix(s.rng(q,.3,.7),tuple(x*.90 for x in c),tuple(min(1,x*1.08) for x in c)); s.pbr(col,r,nrm=s.bump(s.noise(s.pos(),bs,2).outputs[0],bst,.0015),Sheen_Weight=sheen,Sheen_Roughness=.35,Sheen_Tint=tuple(min(1,x*2+.15) for x in c)); return s.m
velvet('v_emerald',(.012,.095,.062)); velvet('v_ivory',(.70,.64,.55),sheen=.3); velvet('v_teal',(.018,.085,.105)); velvet('v_rust',(.36,.12,.045)); velvet('v_mustard',(.50,.30,.07)); velvet('v_blush',(.56,.36,.30)); velvet('v_taupe',(.30,.25,.20),sheen=.4); velvet('v_navy',(.018,.030,.075)); velvet('linen',(.74,.70,.62),.9,.15,250,.3); velvet('greyfab',(.33,.32,.31),.9,.2,260,.3)
def carpet(name,a,b,sc):
    s=N(name); p=s.pos(); w=s.noise(p,.9,4,.6); q=s.noise(s.vm('ADD',p,s.vm('SCALE',w.outputs['Color'],scale=1.4)),sc,3,.5).outputs[0]; c=s.mix(s.rng(q,.42,.58),a,b); f=s.noise(p,520,2).outputs[0]; s.pbr(s.mix(s.rng(f,.3,.7),s.mix(1.,c,(.8,.8,.8),'MULTIPLY'),c),.95,nrm=s.bump(f,.6,.004),Sheen_Weight=.3); return s.m
carpet('rug_ivory',(.62,.56,.47),(.46,.38,.28),1.1); carpet('rug_teal',(.10,.17,.165),(.42,.36,.27),1.3); carpet('rug_grey',(.40,.38,.35),(.56,.53,.48),1.2); carpet('rug_rose',(.42,.27,.22),(.58,.50,.42),1.2)
def glass(name,tint,refl=1.):
    s=N(name); t=s.n('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*tint,1); gl=s.n('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.0; gl.inputs[0].default_value=(1,1,1,1); f=s.n('ShaderNodeFresnel'); s.l(s.math('SUBTRACT',1.45,s.math('MULTIPLY',s.n('ShaderNodeNewGeometry').outputs['Backfacing'],.7603)),f.inputs[0]); m=s.n('ShaderNodeMixShader'); lp=s.n('ShaderNodeLightPath'); fac=s.math('MULTIPLY',s.math('MULTIPLY',f.outputs[0],refl),s.math('SUBTRACT',1.,s.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']))); s.l(fac,m.inputs[0]); s.l(t.outputs[0],m.inputs[1]); s.l(gl.outputs[0],m.inputs[2]); s.l(m.outputs[0],s.out.inputs[0]); return s.m
glass('glass',(.965,.985,.975)); glass('glassw',(.955,.975,.968),.8); simple('glassedge',(.10,.32,.26),.1,Transmission_Weight=.4,Emission_Color=(.2,.5,.42),Emission_Strength=.05)
def sheer():
    s=N('sheer'); d=s.n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.85,.82,.77,1); t=s.n('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(.88,.85,.80,1); a=s.n('ShaderNodeAddShader'); m0=s.n('ShaderNodeMixShader'); m0.inputs[0].default_value=.55; s.l(d.outputs[0],m0.inputs[1]); s.l(t.outputs[0],m0.inputs[2]); tr=s.n('ShaderNodeBsdfTransparent'); m=s.n('ShaderNodeMixShader'); m.inputs[0].default_value=.62; s.l(tr.outputs[0],m.inputs[1]); s.l(m0.outputs[0],m.inputs[2]); s.l(m.outputs[0],s.out.inputs[0])
sheer(); velvet('drapeA',(.50,.44,.36),.85,.4,300,.2); velvet('drapeT',(.045,.12,.115),.85,.6,300,.2)
def crystal():
    s=N('crystal'); g=s.n('ShaderNodeBsdfGlass'); g.inputs['IOR'].default_value=1.52; g.inputs['Roughness'].default_value=0; t=s.n('ShaderNodeBsdfTransparent'); lp=s.n('ShaderNodeLightPath'); m=s.n('ShaderNodeMixShader'); s.l(s.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),m.inputs[0]); s.l(g.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); e=s.n('ShaderNodeEmission'); e.inputs[0].default_value=(1,.86,.66,1); e.inputs[1].default_value=.25; a=s.n('ShaderNodeAddShader'); s.l(m.outputs[0],a.inputs[0]); s.l(e.outputs[0],a.inputs[1]); s.l(a.outputs[0],s.out.inputs[0]); EM.append((e,.25))
EM=[]   # (emission node, base strength) scaled for day / night
def emit(name,c,st):
    s=N(name); e=s.n('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=st; s.l(e.outputs[0],s.out.inputs[0]); EM.append((e,st)); return s.m
WARM=(1.,.83,.63); emit('led',WARM,14.); emit('ledsoft',WARM,5.); emit('bulb',(1.,.78,.52),22.); emit('shade',(1.,.80,.58),2.2); emit('niche',(1.,.80,.55),.75); emit('screen',(.02,.025,.03),.4); emit('farwin',(1.,.72,.42),1.2); crystal()
def art(name,seed,pal,mode=0):
    """abstract artwork painted here: layered washes, gold leaf, ink lines"""
    import cv2,os; f=f'/home/claude/villa/art/{name}.png'; os.makedirs('/home/claude/villa/art',exist_ok=True)
    if not os.path.exists(f):
        r=np.random.default_rng(seed); H,W=1000,1000
        def nz(k,o=5):
            q=np.zeros((H,W),np.float32); a=1.
            for i in range(o): q+=a*cv2.resize(r.random((k*2**i+2,k*2**i+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); a*=.5
            return (q-q.min())/(q.max()-q.min())
        y,x=np.mgrid[0:H,0:W].astype(np.float32)/1000; w=nz(2); w2=nz(3); 
        t=(.55*y+.45*w+.25*(w2-.5)) if mode==0 else (np.hypot(x-.5+.22*(w-.5),y-.52+.22*(w2-.5))*1.35 if mode==1 else (.6*x+.5*w-.15+.2*(w2-.5)))
        P=np.array(pal,np.float32); k=np.clip(t,0,.999)*(len(P)-1); i=k.astype(int); fr=(k-i); fr=np.clip((fr-.5)*2.6+.5,0,1)[...,None]; im=P[i]*(1-fr)+P[np.minimum(i+1,len(P)-1)]*fr
        im*=(.86+.28*nz(40,3))[...,None]; im*=(.93+.14*nz(6))[...,None]
        gl=np.abs(nz(3)-.5); mk=((gl<.010)|((nz(5)>.70)&(nz(150,2)>.66)))[...,None]; mk=cv2.GaussianBlur(mk.astype(np.float32),(0,0),.8)
        if mk.ndim==2: mk=mk[...,None]
        im=im*(1-mk)+np.array((196,146,64),np.float32)*(.75+.5*nz(80,2)[...,None])*mk
        cv2.imwrite(f,np.clip(im[...,::-1],0,255).astype('uint8'))
    s=N('art_'+name); c=s.img(f,s.uv()); bw=s.n('ShaderNodeRGBToBW'); s.l(c,bw.inputs[0]); s.pbr(c,.5,nrm=s.bump(bw.outputs[0],.35,.002)); return s.m
art('emerald',3,[(238,232,220),(206,214,200),(70,120,104),(16,58,50),(8,34,32),(150,170,150)]); art('dune',8,[(240,233,222),(222,202,174),(186,142,98),(120,78,52),(58,42,36),(214,190,160)],2); art('moon',15,[(236,226,208),(226,200,160),(180,130,80),(48,70,78),(16,34,46),(8,20,30)],1); art('tide',22,[(18,40,56),(30,78,96),(120,164,168),(230,226,214),(206,180,140),(90,70,56)]); art('blush',31,[(242,234,226),(232,206,194),(200,150,134),(140,90,84),(70,46,50),(228,214,200)],2); art('ink',44,[(240,238,232),(214,210,200),(150,146,138),(60,60,62),(24,24,28),(200,190,170)],1)
# ------------------------------------------------ geometry buffers, one mesh per material and group
B={}; GRP=['base']
def buf(m): return B.setdefault((GRP[-1],m),dict(v=[],f=[],uv=[],sm=[]))
def add(m,v,f,uv=None,smooth=False,M=None):
    b=buf(m); n=len(b['v']); v=[Vector(q) for q in v]
    if M is not None: v=[M@q for q in v]
    b['v']+=[tuple(q) for q in v]; b['f']+=[tuple(i+n for i in q) for q in f]; b['sm']+=[smooth]*len(f)
    if uv is None: uv=[[(0,0)]*len(q) for q in f]
    b['uv']+=[c for q in uv for c in q]
def box(x0,y0,z0,x1,y1,z1,m,grain=None,M=None,uvfit=None):
    if x0>x1:x0,x1=x1,x0
    if y0>y1:y0,y1=y1,y0
    if z0>z1:z0,z1=z1,z0
    v=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    F=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)]; AX=[(0,1),(0,1),(0,2),(0,2),(1,2),(1,2)]; d=(x1-x0,y1-y0,z1-z0); ga={'x':0,'y':1,'z':2}.get(grain,int(np.argmax(d))); o=(random.random()*7,random.random()*7); UV=[]
    for f,(a,b) in zip(F,AX):
        if ga==b: a,b=b,a
        UV.append([(v[i][a]+o[0],v[i][b]+o[1]) for i in f])
    add(m,v,F,UV,M=M)
def rbox(c,s,r,m,M=None,seg=3,puff=0.):
    """soft box (cushions, upholstery)"""
    n=seg; sx,sy,sz=[q/2 for q in s]; pts=[];fs=[]; import itertools
    k=12 if (r>=.04 and max(s)<1.3) else 6
    def sp(u): return u
    g=np.linspace(-1,1,k+1); idx={}
    def vid(p):
        key=tuple(np.round(p,4))
        if key not in idx:
            idx[key]=len(pts); q=np.array(p,float); h=np.array((sx,sy,sz)); e=q*h; inn=np.clip(e,-(h-r),h-r); dd=e-inn; L=np.linalg.norm(dd); e=inn+(dd/L*r if L>1e-9 else dd)
            if puff: e+=np.array([np.sign(q[i])*puff*(abs(q[i])>.999)*(1-q[(i+1)%3]**2)*(1-q[(i+2)%3]**2) for i in range(3)])
            pts.append(e+np.array(c))
        return idx[key]
    for ax in range(3):
        a,b=(ax+1)%3,(ax+2)%3
        for sg in(-1,1):
            for i in range(k):
                for j in range(k):
                    q=[]
                    for (u,w) in ((i,j),(i+1,j),(i+1,j+1),(i,j+1)):
                        p=[0,0,0]; p[ax]=sg; p[a]=g[u]; p[b]=g[w]; q.append(vid(p))
                    fs.append(tuple(q) if sg>0 else tuple(q[::-1]))
    add(m,pts,fs,[[(pts[i][0],pts[i][1]+pts[i][2]) for i in f] for f in fs],True,M)
def cyl(c,r,h,m,n=24,r2=None,M=None,cap=True):
    r2=r if r2 is None else r2; v=[(c[0]+r*math.cos(2*math.pi*i/n),c[1]+r*math.sin(2*math.pi*i/n),c[2]) for i in range(n)]+[(c[0]+r2*math.cos(2*math.pi*i/n),c[1]+r2*math.sin(2*math.pi*i/n),c[2]+h) for i in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; b=len(f); add(m,v,f,[[(i/n*6.28*r,0),((i+1)/n*6.28*r,0),((i+1)/n*6.28*r,h),(i/n*6.28*r,h)] for i in range(n)],True,M)
    if cap: add(m,v,[tuple(range(n))[::-1],tuple(range(n,2*n))],[[(v[i][0],v[i][1]) for i in range(n)][::-1],[(v[i][0],v[i][1]) for i in range(n,2*n)]],False,M)
def tube(pts,r,m,n=8,closed=False,M=None):
    P=[Vector(p) for p in pts]; k=len(P); v=[];f=[]; up=Vector((0,0,1))
    for i,p in enumerate(P):
        t=(P[(i+1)%k]-P[i-1] if closed else P[min(i+1,k-1)]-P[max(i-1,0)]).normalized(); s=t.cross(up)
        if s.length<1e-3: s=t.cross(Vector((1,0,0)))
        s.normalize(); u=s.cross(t); v+=[tuple(p+s*r*math.cos(2*math.pi*j/n)+u*r*math.sin(2*math.pi*j/n)) for j in range(n)]
    for i in range(k if closed else k-1):
        a=i*n; b=((i+1)%k)*n; f+=[(a+j,a+(j+1)%n,b+(j+1)%n,b+j) for j in range(n)]
    if not closed: f+=[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))]
    add(m,v,f,None,True,M)
def lathe(c,prof,m,n=28,M=None,sx=1.,sy=1.):
    v=[(c[0]+r*sx*math.cos(2*math.pi*i/n),c[1]+r*sy*math.sin(2*math.pi*i/n),c[2]+z) for r,z in prof for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]; add(m,v,f,None,True,M)
def quad(p,m,uv=((0,0),(1,0),(1,1),(0,1))): add(m,p,[(0,1,2,3)],[list(uv)])
BEVEL={'walnut':.004,'walnutd':.004,'gold':.0025,'goldp':.002,'calawall':.004,'emperador':.004,'nero':.004,'verde':.004,'white':.004,'planter':.008,'stone':.004,'bedwood':.004,'charcoal':.004,'black':.003,'bronze':.003,'plaster':0,'deck':.003}
def flush():
    for (g,m),b in B.items():
        me=D.meshes.new(f'{g}.{m}'); me.from_pydata(b['v'],[],b['f']); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array(b['uv'],np.float32).ravel()); me.polygons.foreach_set('use_smooth',np.array(b['sm'],bool)); me.materials.append(MAT[m]); me.update(); o=D.objects.new(f'{g}.{m}',me); col(g).objects.link(o)
        if BEVEL.get(m): q=o.modifiers.new('b','BEVEL'); q.width=BEVEL[m]; q.segments=2; q.limit_method='ANGLE'; q.angle_limit=.7; q.harden_normals=True
    B.clear()
def col(n):
    c=D.collections.get(n)
    if not c: c=D.collections.new(n); bpy.context.scene.collection.children.link(c)
    return c
# ------------------------------------------------ library pieces
LIBC={}
def loadlib():
    with D.libraries.load('/home/claude/duplex/lib.blend') as (a,b): b.collections=a.collections
    for c in b.collections: LIBC[c.name[2:]]=c.objects[0]
VAR={}
def put(name,x,y,z=0.,rot=0.,s=1.,mats=None,sz=None):
    """mats: {part of material name or '*': new material}"""
    o=LIBC[name]; me=o.data
    if mats:
        k=(name,tuple(sorted(mats.items())))
        if k not in VAR:
            me=me.copy()
            for i,m in enumerate(me.materials):
                for q,r in mats.items():
                    if q=='*' or q in m.name: me.materials[i]=MAT[r]; break
            VAR[k]=me
        me=VAR[k]
    q=D.objects.new(name,me); q.location=(x,y,z); q.rotation_euler=(0,0,math.radians(rot)); q.scale=(s,s,sz or s) if not isinstance(s,tuple) else s; col('furn').objects.link(q); return q
LIGHTS=[]
def light(kind,loc,e,size=.1,size2=None,rot=(0,0,0),c=WARM,spot=None,blend=.6,day=.35):
    l=D.lights.new('L',kind); l.energy=e; l.color=c
    if kind=='AREA': l.shape='RECTANGLE' if size2 else 'DISK'; l.size=size; l.size_y=size2 or size
    else: l.shadow_soft_size=size
    if spot: l.spot_size=math.radians(spot); l.spot_blend=blend
    o=D.objects.new('L',l); o.location=loc; o.rotation_euler=rot; col('lights').objects.link(o); l['e']=e; l['day']=day
    o.visible_camera=False; o.visible_glossy=False; LIGHTS.append(o); return o
