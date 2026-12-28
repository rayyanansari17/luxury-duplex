from arch import *
import cv2
def inst(me,name,M,c='furn'): o=D.objects.new(name,me); o.matrix_world=M; col(c).objects.link(o); return o
def mesh(name,v,f,mats,mi=None,smooth=True):
    me=D.meshes.new(name); me.from_pydata([tuple(q) for q in v],[],f)
    for m in mats: me.materials.append(MAT[m])
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    me.polygons.foreach_set('use_smooth',[smooth]*len(f)); me.update(); return me
def Tm(x,y,z,rot=0,s=1.,tx=0,ty=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(tx),4,'X')@Matrix.Rotation(math.radians(ty),4,'Y')@Matrix.Scale(s,4)
def L(x,y,rot=0,z=0.): return Tm(x,y,z,rot)
# ---- flowers
def petal(name,c): N_=N(name); d=N_.pbr(c,.6,out=False,Sheen_Weight=.3); t=N_.n('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(*c,1); m=N_.n('ShaderNodeMixShader'); m.inputs[0].default_value=.35; N_.l(d,m.inputs[1]); N_.l(t.outputs[0],m.inputs[2]); N_.l(m.outputs[0],N_.out.inputs[0])
for n,c in(('p_white',(.82,.78,.70)),('p_blush',(.78,.42,.38)),('p_rose',(.62,.06,.10)),('p_magenta',(.60,.03,.24)),('p_peach',(.86,.48,.26)),('p_yellow',(.85,.55,.06)),('leafg',(.035,.105,.025)),('leafd',(.018,.062,.022))): petal(n,c)
def rose(m):
    v=[];f=[]; r=np.random.default_rng(3)
    for k in range(17):
        a=k*2.399; t=k/16; R0=.008+.030*t; tilt=.25+.95*t; h=.052-.018*t; w=.020+.022*t; n=len(v)
        for i in range(4):
            q=i/3
            for j in range(5):
                u=(j/4-.5)*2; ww=w*math.sin(math.pi*min(1,.25+.62*q))*u; out=R0*.4+math.sin(tilt)*h*q+.010*t*q*q-abs(u)**2*.010*(1-t*.5); z=math.cos(tilt*.8)*h*q+(.012*(1-t)); 
                x_,y_=out,ww; v.append((x_*math.cos(a)-y_*math.sin(a),x_*math.sin(a)+y_*math.cos(a),z))
        f+=[(n+i*5+j,n+i*5+j+1,n+i*5+j+6,n+i*5+j+5) for i in range(3) for j in range(4)]
    return mesh('rose_'+m,v,f,[m])
ROSE={m:rose(m) for m in('p_white','p_blush','p_rose','p_magenta','p_peach','p_yellow')}
def leafmesh(name,Lg=.12,Wd=.05,m='leafg',n=1,curl=.35):
    v=[];f=[]
    for i in range(7):
        t=i/6; w=Wd*math.sin(math.pi*min(1,t*.94+.06))**.8; z=curl*Lg*(t-t*t*1.5); v+=[(t*Lg,-w/2,z+w*.18),(t*Lg,0,z),(t*Lg,w/2,z+w*.18)]
    f=[(i*3+j,i*3+j+3,i*3+j+4,i*3+j+1) for i in range(6) for j in range(2)]; return mesh(name,v,f,[m])
LF=[leafmesh('lf1'),leafmesh('lf2',.16,.07,'leafd'),leafmesh('lf3',.09,.035,'leafg')]
def bouquet(x,y,z,r=.22,cols=('p_white','p_blush'),n=46,s=1.,flat=.85):
    for i in range(n):
        t=(i+.5)/n; ph=math.acos(1-1.25*t); a=i*2.399; d=Vector((math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a),math.cos(ph)*flat)); p=Vector((x,y,z))+d*r*random.uniform(.9,1.05); q=d.to_track_quat('Z','Y').to_matrix().to_4x4(); inst(ROSE[random.choice(cols)],'rose',Matrix.Translation(p)@q@Matrix.Rotation(random.random()*6,4,'Z')@Matrix.Scale(random.uniform(.85,1.35)*s*r/.22,4))
    for i in range(int(n*.9)):
        a=random.random()*6.28; e=random.uniform(-.5,.9); d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)*flat)); inst(random.choice(LF),'lf',Matrix.Translation(Vector((x,y,z))+d*r*.72)@d.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Rotation(random.uniform(-.8,.8),4,'X')@Matrix.Scale(random.uniform(.8,1.5)*r/.22,4))
def urn(x,y,z,h=.75,m='goldp',cols=('p_white','p_blush'),r=.30):
    lathe((x,y,z),[(0,0),(.13,0),(.14,.02),(.10,.05),(.055,.10),(.05,.16),(.12,.26),(.17,.40),(.175,.52),(.15,.62),(.16,.70),(.185,.75),(.17,.75),(.12,.6)],m,40,sx=h/.75,sy=h/.75,M=Matrix.Translation((0,0,z))@Matrix.Diagonal((1,1,h/.75,1))@Matrix.Translation((0,0,-z))); bouquet(x,y,z+h+r*.45,r,cols,70)
def vasefl(x,y,z,m='ceramic',h=.24,cols=('p_white',),r=.13): lathe((x,y,z),[(0,0),(.045,0),(.07,h*.35),(.06,h*.7),(.035,h*.9),(.042,h),(.036,h)],m,28); bouquet(x,y,z+h+r*.5,r,cols,26)
# ---- soft goods
def curtain(ax,c,a,b,z0,z1,m,fold=.13,amp=.045,rod=True,seed=0):
    a,b=min(a,b),max(a,b); L_=b-a; n=max(8,int(L_/fold*9)); r=random.Random(seed+int(a*100)); ph=[r.random()*6 for _ in range(4)]; v=[];f=[];uv=[]
    rows=7
    for j in range(rows+1):
        t=j/rows; z=z1+(z0-z1)*t
        for i in range(n+1):
            s=i/n; x=a+L_*s; w=2*math.pi*L_/fold*s; k=amp*(.75+.45*t)*(1+.35*math.sin(w*.23+ph[0])); d=k*math.sin(w+.5*math.sin(w*.31+ph[1])+.25*t*math.sin(w*.5+ph[2]))+.012*t*math.sin(w*.13+ph[3]); v.append((x,c+d,z) if ax=='x' else (c+d,x,z))
    f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(rows) for i in range(n)]; add(m,v,f,None,True)
def dress(ax,c,a,b,z0,z1,m='drapeA',w=.55,rodz=None,sheer=True,side=0,seed=0):
    """sheers with heavy side drapes and a gold rod, c = plane inside the room"""
    a,b=min(a,b),max(a,b); d=side*.09
    if sheer: curtain(ax,c,a-.1,b+.1,z0,z1,'sheer',.11,.03,seed=seed)
    curtain(ax,c+d,a-.3,a-.3+w,z0,z1,m,.14,.05,seed=seed+1); curtain(ax,c+d,b+.3-w,b+.3,z0,z1,m,.14,.05,seed=seed+2)
    p=((a-.38,c+d*.5,z1+.03),(b+.38,c+d*.5,z1+.03)) if ax=='x' else ((c+d*.5,a-.38,z1+.03),(c+d*.5,b+.38,z1+.03)); tube(p,.014,'goldp',12)
def cushion(x,y,z,rot,m,s=.46,tilt=18,t=.13): rbox((0,0,s/2),(s,t,s),.055,m,Tm(x,y,z,rot,1,-tilt),puff=.022)
def rug(x,y,w,l,m,z=0.,rot=0): rbox((0,0,.009),(w,l,.018),.008,m,Tm(x,y,z,rot)); 
def lamp(x,y,z,h=.62,m='ceramic',e=16.):
    lathe((x,y,z),[(0,0),(.07,0),(.075,.015),(.03,.03),(.055,h*.18),(.075,h*.32),(.045,h*.5),(.014,h*.58),(.012,h*.66)],m,28); lathe((x,y,z),[(.15,h*.60),(.115,h)],'shade',32); lathe((x,y,z),[(.151,h*.60),(.1515,h*.615)],'goldp',32); light('POINT',(x,y,z+h*.78),e,.07,day=.4)
def floorlamp(x,y,z=0.,h=1.65,e=30.): cyl((x,y,z),.15,.02,'goldp',32); tube([(x,y,z),(x,y,z+h-.1)],.010,'goldp',12); lathe((x,y,z),[(.21,h-.30),(.17,h)],'shade',36); light('POINT',(x,y,z+h-.14),e,.09,day=.4)
def frameart(ax,c,d,a0,z0,w,h,art,fm='goldp',fw=.022,mat=.0):
    """picture on a wall at c, sticking out in direction d"""
    a,b=a0-w/2,a0+w/2
    for r in((a-fw,a,z0-fw,z0+h+fw),(b,b+fw,z0-fw,z0+h+fw),(a,b,z0-fw,z0),(a,b,z0+h,z0+h+fw)): wb(ax,c,c+d*.045,r[0],r[1],r[2],r[3],fm)
    y=c+d*.030; P=[(a,y,z0),(b,y,z0),(b,y,z0+h),(a,y,z0+h)] if ax=='x' else [(y,a,z0),(y,b,z0),(y,b,z0+h),(y,a,z0+h)]; asp=w/h; u=(.5-min(1,asp)/2,.5+min(1,asp)/2); vv=(.5-min(1,1/asp)/2,.5+min(1,1/asp)/2); quad(P,'art_'+art,((u[0],vv[0]),(u[1],vv[0]),(u[1],vv[1]),(u[0],vv[1])))
    q=c+d*.5; light('SPOT',(a0,q,z0+h+.55) if ax=='x' else (q,a0,z0+h+.55),14*max(1,w*h),.03,rot=((math.radians(38)*(1 if d>0 else -1)*-1,0,0) if ax=='x' else (0,math.radians(38)*(1 if d>0 else -1),0)),spot=70,day=.4)
def rug_tbl(): pass
def drum(x,y,z,r,h,top='calawall',base='goldp',flute=True):
    lathe((x,y,z),[(0,h-.035),(r,h-.035),(r+.012,h-.024),(r+.012,h-.010),(r,h),(0,h)],top,64)
    if flute:
        n=int(2*math.pi*r*.82/.035); 
        for i in range(n): a=2*math.pi*i/n; cyl((x+r*.80*math.cos(a),y+r*.80*math.sin(a),z+.02),.0135,h-.055,base,10,cap=False)
        cyl((x,y,z),r*.86,.02,base,48); cyl((x,y,z+.02),r*.78,h-.055,'bronze',48)
def chair(x,y,rot,m='v_emerald',z=0.):
    M=Tm(x,y,z,rot); rbox((0,-.01,.455),(.50,.50,.11),.045,m,M,puff=.012); v=[];f=[]; n=22; 
    for k,(r,sg) in enumerate(((.265,0),(.215,1))):
        for j in range(6):
            t=j/5
            for i in range(n+1): a=math.radians(-8+196*i/n); hh=.36+.10*math.sin(math.pi*i/n); rr=r+.035*t*math.sin(math.pi*i/n); v.append((rr*math.cos(a),rr*math.sin(a)*.98+.0,.46+hh*t))
    W=n+1
    for k in range(2): f+=[(k*6*W+j*W+i,k*6*W+j*W+i+1,k*6*W+(j+1)*W+i+1,k*6*W+(j+1)*W+i)[::1 if k==0 else -1] for j in range(5) for i in range(n)]
    f+=[(5*W+i,5*W+i+1,11*W+i+1,11*W+i) for i in range(n)]+[(j*W,(j+1)*W,(6+j+1)*W,(6+j)*W) for j in range(5)]+[(j*W+n,(6+j)*W+n,(6+j+1)*W+n,(j+1)*W+n) for j in range(5)]
    add(m,v,f,[[(v[i][0]*2,v[i][2]) for i in q] for q in f],True,M)
    for sx in(-1,1):
        for sy in(-1,1): tube([(sx*.17,sy*.17,.42),(sx*.225,sy*.225,0)],.0115,'goldp',10,M=M)
def tufted(ax,c,d,a,b,z0,z1,m,w=.17):
    n=max(2,round(abs(b-a)/w)); w=(b-a)/n; 
    for i in range(n): x=a+w*(i+.5); s=(abs(w)*.995,.10,z1-z0) if ax=='x' else (.10,abs(w)*.995,z1-z0); rbox((x,c+d*.05,(z0+z1)/2) if ax=='x' else (c+d*.05,x,(z0+z1)/2),s,.045,m)
def gridplant(x,y,z,k='fern',s=1.,pot=None,rot=None): put(k,x,y,z,random.random()*360 if rot is None else rot,s)
def bigpot(x,y,z,tree='ash_s',s=.62,r=.24,h=.46,m='planter'):
    lathe((x,y,z),[(0,0),(r*.74,0),(r*.80,.02),(r,h-.03),(r,h),(r*.9,h),(r*.88,h-.05),(0,h-.05)],m,40); cyl((x,y,z+h-.06),r*.88,.012,'soil',30); put(tree,x,y,z+h-.06,random.random()*360,s); 
    for i in range(3): a=i*2.1; put('bush3',x+r*.35*math.cos(a),y+r*.35*math.sin(a),z+h-.08,random.random()*360,.30)
# ---- chandeliers
def prism(L_=.16,r=.013,n=6):
    v=[(0,0,0)]+[(r*math.cos(6.283*i/n),r*math.sin(6.283*i/n),-L_*.22) for i in range(n)]+[(r*.8*math.cos(6.283*i/n),r*.8*math.sin(6.283*i/n),-L_*.82) for i in range(n)]+[(0,0,-L_)]
    f=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+i,1+(i+1)%n,1+n+(i+1)%n,1+n+i) for i in range(n)]+[(1+n+i,1+n+(i+1)%n,1+2*n) for i in range(n)]; return mesh('prism',v,[q[::-1] for q in f],['crystal'],smooth=False)
PR=prism(); PRL=prism(.30,.016)
def balls(r=.024): 
    import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r); me=D.meshes.new('ball'); bm.to_mesh(me); bm.free(); me.materials.append(MAT['crystal']); return me
BL=balls()
def ring(x,y,z,R,h=.075,drops=True,L_=1.,top=None,e=40.):
    lathe((x,y,z),[(R-.012,0),(R+.012,0),(R+.012,h),(R-.012,h),(R-.012,0)],'goldp',96); lathe((x,y,z),[(R-.0135,h*.2),(R-.0135,h*.8)],'led',96); lathe((x,y,z),[(R+.0135,h*.2),(R+.0135,h*.8)],'led',96)
    if drops:
        n=int(6.283*R/.034)
        for i in range(n): a=6.283*i/n; inst(PR if i%2 else PRL,'pr',Matrix.Translation((x+R*math.cos(a),y+R*math.sin(a),z-.004))@Matrix.Rotation(a,4,'Z')@Matrix.Scale(L_,4))
        m=int(6.283*R*.8/.05)
        for i in range(m): a=6.283*i/m; inst(PR,'pr',Matrix.Translation((x+R*.86*math.cos(a),y+R*.86*math.sin(a),z+.02))@Matrix.Scale(L_*.8,4))
    if top:
        for i in range(4): a=6.283*(i+.12)/4; tube([(x+R*math.cos(a),y+R*math.sin(a),z+h),(x+R*.25*math.cos(a),y+R*.25*math.sin(a),top)],.0022,'goldp',6)
    light('POINT',(x,y,z-.02),e,R*.55,day=.5)
def grand_chandelier(x,y,top,bottom):
    lathe((x,y,top),[(0,-.09),(.62,-.09),(.66,-.07),(.66,0),(0,0)],'goldp',80); lathe((x,y,top),[(.60,-.0915),(.52,-.0915)],'led',80)
    H_=top-bottom
    for k,(R_,q,l) in enumerate(((1.18,.50,1.),(.92,.66,1.),(.66,.80,1.),(.40,.92,1.),(.80,.30,.8))): ring(x,y,bottom+H_*(1-q),R_,L_=l,top=top-.05,e=75.)
    r=random.Random(4)
    for i in range(96):   # crystal rain through the middle
        t=i/96; a=i*2.399; R_=.46*math.sqrt(r.random()); z1=top-.09; zz=bottom+.1+(H_-1.3)*r.random()**1.4; px,py=x+R_*math.cos(a),y+R_*math.sin(a); tube([(px,py,z1),(px,py,zz)],.0011,'goldp',4)
        for j in range(3): inst(BL if j else PRL,'bl',Matrix.Translation((px,py,zz+j*.16))@Matrix.Scale(1.+.4*(j==1),4))
    light('POINT',(x,y,bottom+H_*.75),90.,.3,day=.5)
def small_chandelier(x,y,top,z,R_=.55,tiers=2):
    lathe((x,y,top),[(0,-.05),(.16,-.05),(.18,0)],'goldp',48); tube([(x,y,top),(x,y,z+.3)],.009,'goldp',10)
    for k in range(tiers): ring(x,y,z+.20*k,R_*(1-.38*k),.055,L_=.85,top=top-.04 if k==0 else None,e=42. if k==0 else 22.)
def linear_chandelier(x,y,top,z,Lg,ax='x'):
    d=(1,0) if ax=='x' else (0,1); box(x-d[0]*Lg/2-d[1]*.03,y-d[1]*Lg/2-d[0]*.03,z,x+d[0]*Lg/2+d[1]*.03,y+d[1]*Lg/2+d[0]*.03,z+.035,'goldp'); box(x-d[0]*Lg/2-d[1]*.018,y-d[1]*Lg/2-d[0]*.018,z-.004,x+d[0]*Lg/2+d[1]*.018,y+d[1]*Lg/2+d[0]*.018,z+.001,'led')
    for i in range(int(Lg/.03)):
        t=-Lg/2+Lg*(i+.5)/int(Lg/.03)
        for s in(-1,1): inst(PRL if (i+(s>0))%2 else PR,'pr',Matrix.Translation((x+d[0]*t+d[1]*s*.026,y+d[1]*t+d[0]*s*.026,z)))
    for s in(-1,1): tube([(x+d[0]*s*Lg*.38,y+d[1]*s*Lg*.38,z),(x+d[0]*s*Lg*.38,y+d[1]*s*Lg*.38,top)],.004,'goldp',8)
    light('AREA',(x,y,z-.33),70.,Lg if ax=='x' else .1,.1 if ax=='x' else Lg,day=.5)
def sconce(ax,c,d,a,z,e=9.,day=.5):
    """slim up-down wall light with a crystal-lined gold frame"""
    wb(ax,c,c+d*.015,a-.055,a+.055,z-.21,z+.21,'goldp'); wb(ax,c+d*.015,c+d*.075,a-.035,a+.035,z-.15,z+.15,'shade')
    for s in(-1,1): wb(ax,c+d*.015,c+d*.090,a-.045,a+.045,z+s*.155-.006,z+s*.155+.006,'goldp')
    for q in(-.045,.040): wb(ax,c+d*.080,c+d*.088,a+q,a+q+.005,z-.15,z+.15,'goldp')
    p=lambda q:(a,c+d*.11,q) if ax=='x' else (c+d*.11,a,q)
    light('SPOT',p(z+.2),e*2,.03,rot=(math.pi,0,0),spot=95,day=day); light('SPOT',p(z-.2),e*2,.03,spot=95,day=day)
# ---- green
def tuft(n,sz,h0,h1,m,w=.0032,seed=1):
    r=np.random.default_rng(seed); p=np.c_[(r.random((n,2))-.5)*sz,np.zeros(n)]; h=r.uniform(h0,h1,n); a=r.random(n)*6.283; ln=r.normal(0,.35,(n,2))*h[:,None]; s=np.c_[np.cos(a),np.sin(a),np.zeros(n)]*w; mid=p+np.c_[ln*.35,h*.6]; tip=p+np.c_[ln,h]; v=np.stack([p-s,p+s,mid+s*.8,mid-s*.8,tip],1).reshape(-1,3); f=[]
    for i in range(n): k=i*5; f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    return mesh('tuft',v,f,[m])
petal('blade',(.062,.150,.026)); petal('blade2',(.095,.175,.035))
TF=[tuft(4200,.54,.018,.040,'blade',seed=i+5) for i in range(2)]+[tuft(1300,.54,.02,.043,'blade2',seed=9)]
def grass(x0,x1,y0,y1,z):
    box(x0,y1,z-.03,x1,y0,z+.004,'soil'); nx,ny=max(1,round((x1-x0)/.5)),max(1,round((y0-y1)/.5)); sx,sy=(x1-x0)/nx,(y0-y1)/ny
    for i in range(nx):
        for j in range(ny):
            c=(x0+sx*(i+.5),y1+sy*(j+.5),z)
            for t in(0,1,2): inst(TF[t],'gr',Matrix.Translation(c)@Matrix.Rotation(random.randint(0,3)*math.pi/2,4,'Z')@Matrix.Diagonal((sx/.5,sy/.5,1,1)),'green')
BOUG=('p_magenta','p_blush','p_white')
def hedge(x0,x1,y0,y1,z,h=.45,box_h=.42,flowers=('p_white',),dens=1.,m='planter',fl=10,trees=(),inner=True):
    """stone planter filled with leafy bushes, flowers and optional small trees"""
    box(x0,y1,z,x1,y0,z+box_h,m); box(x0+.03,y1+.03,z+box_h-.03,x1-.03,y0-.03,z+box_h+.004,'soil'); box(x0-.006,y1-.006,z+box_h-.05,x1+.006,y0+.006,z+box_h-.044,'goldp'); Lx,Ly=x1-x0,y0-y1; n=max(1,int(max(Lx,Ly)/.30*dens)); W=min(Lx,Ly)
    for i in range(n):
        t=(i+.5)/n; cx=x0+Lx*(t if Lx>Ly else .5)+random.uniform(-.04,.04); cy=y1+Ly*(t if Ly>=Lx else .5)+random.uniform(-.04,.04); k=random.choice(('bush1','bush3','bush1')); s=h*random.uniform(.85,1.2)*(1. if k=='bush1' else 1.15); q=put(k,cx,cy,z+box_h-.04,random.random()*360,s); col('furn').objects.unlink(q); col('green').objects.link(q)
        for j in range(fl):
            a=random.random()*6.28; r_=random.random()**.5*W*.5; inst(ROSE[random.choice(flowers)],'fl',Tm(cx+r_*math.cos(a)*(1.5 if Lx>Ly else 1),cy+r_*math.sin(a)*(1.5 if Ly>Lx else 1),z+box_h+s*random.uniform(.55,.98),random.random()*360,random.uniform(.55,.95),random.uniform(-40,40)),'green')
    for (tx,ty,k,s) in trees: q=put(k,tx,ty,z+box_h-.05,random.random()*360,s); col('furn').objects.unlink(q); col('green').objects.link(q)
# ---- wardrobes and baths
def wardrobe(ax,c,d,a,b,z,h=2.7,dep=.58,cl=True,seed=0):
    a,b=min(a,b),max(a,b); r=random.Random(seed); n=max(1,round((b-a)/.85)); w=(b-a)/n; f=lambda u0,u1,a0,a1,z0,z1,m,g=None: wb(ax,c+d*u0,c+d*u1,a0,a1,z0,z1,m,g)
    f(0,.02,a,b,z,z+h,'walnutd','z'); f(0,dep,a,b,z,z+.08,'walnutd'); f(0,dep,a,b,z+h-.05,z+h,'walnut')
    for i in range(n+1): x=a+w*i; f(0,dep,max(a,x-.0125),min(b,x+.0125),z+.08,z+h-.05,'walnut','z')
    for i in range(n):
        p,q=a+w*i+.0125,a+w*(i+1)-.0125; f(.02,.035,p,q,z+h-.065,z+h-.055,'led'); 
        if i%2==0:
            f(.02,dep-.02,p,q,z+.62,z+.64,'walnut'); 
            for k in range(3): f(dep-.04,dep-.015,p+.01,q-.01,z+.09+k*.177,z+.26+k*.177,'walnut'); f(dep-.015,dep-.005,(p+q)/2-.08,(p+q)/2+.08,z+.17+k*.177,z+.18+k*.177,'goldp')
            y=c+d*dep*.5; zr=z+h-.32; tube(((p,y,zr),(q,y,zr)) if ax=='x' else ((y,p,zr),(y,q,zr)),.012,'goldp',10); 
            for k in range(int((q-p)/.055)):
                t=p+.04+k*.055; ln=r.uniform(.75,1.15); m=r.choice(['linen','v_ivory','greyfab','v_navy','v_taupe','white','v_teal','v_rust']); s=(.028,.42,ln) if ax=='x' else (.42,.028,ln); rbox((t,y,zr-.05-ln/2) if ax=='x' else (y,t,zr-.05-ln/2),s,.012,m)
        else:
            for k in range(6):
                zz=z+.08+k*(h-.13)/6; f(.02,dep-.02,p,q,zz,zz+.02,'walnut'); f(.03,.04,p,q,zz+(h-.13)/6-.012,zz+(h-.13)/6-.004,'led')
                for j in range(2): 
                    t=p+(q-p)*(j+.5)/2; ww=.30
                    if r.random()<.75: 
                        for e in range(r.randint(2,4)): s=(ww,.32,.045) if ax=='x' else (.32,ww,.045); rbox((t,c+d*.28,zz+.045+e*.046) if ax=='x' else (c+d*.28,t,zz+.045+e*.046),s,.018,r.choice(['linen','v_ivory','greyfab','v_navy','v_blush','v_taupe']))
                    else: s=(.26,.14,.20) if ax=='x' else (.14,.26,.20); rbox((t,c+d*.28,zz+.12) if ax=='x' else (c+d*.28,t,zz+.12),s,.03,r.choice(['v_rust','walnutd','black','v_mustard']))
def wc(x,y,rot,z):
    M=Tm(x,y,z,rot); box(-.32,.0,0,.32,.16,1.12,'emperador',M=M); box(-.33,-.01,1.12,.33,.165,1.135,'goldp',M=M); box(-.12,-.012,.93,.12,0,1.05,'goldp',M=M)
    v=[];f=[];n=36; prof=((.10,.16,.14),(.155,.23,.20),(.18,.265,.34),(.185,.275,.40),(.185,.275,.415),(.155,.24,.43),(.0,.0,.432))
    for (a,b,zz) in prof:
        for i in range(n): t=6.283*i/n; cx,cy=math.cos(t),math.sin(t); v.append((a*np.sign(cx)*abs(cx)**.8,-.27+b*np.sign(cy)*abs(cy)**.85 if cy<0 else -.27+min(b,.27)*abs(cy)**.6,zz))
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]; add('ceramic',v,f,None,True,M)
def vanity(x,y,rot,z,w=1.0,mir='arch',top='calawall'):
    M=Tm(x,y,z,rot); box(-w/2,-.50,.42,w/2,0,.80,'walnut','x',M=M); box(-w/2-.01,-.51,.80,w/2+.01,0,.835,top,M=M); 
    for k in(0,1): box(-w/2+.01,-.505,.60,w/2-.01,-.500,.604,'goldp',M=M)
    lathe((0,-.26,.835),[(.0,.005),(.12,.005),(.17,.05),(.20,.13),(.205,.135),(.19,.13),(.155,.055),(.11,.025),(0,.02)],'ceramic',40,M=M); tube([(0,-.045,.835),(0,-.045,1.10),(0,-.09,1.13),(0,-.19,1.12)],.012,'goldp',12,M=M); 
    n=28; R_=min(.36,w*.36); v=[(-R_,-.03,.98),(R_,-.03,.98)]+[(R_*math.cos(math.pi*i/n),-.03,1.72+R_*math.sin(math.pi*i/n)) for i in range(n+1)]; add('mirror',v,[tuple(range(len(v)))],None,False,M); tube([(p[0]*1.02,-.02,p[2] if p[2]>1 else .97) for p in v],.011,'goldp',8,closed=True,M=M)
    v2=[(p[0]*1.16,-.008,(p[2]-1.4)*1.09+1.4) for p in v]; add('ledsoft',v2,[tuple(range(len(v2)))],None,False,M)
    box(-w/2+.05,-.4,.405,w/2-.05,-.37,.415,'led',M=M); p=M@Vector((0,-.3,2.1)); light('POINT',tuple(p),10.,.1,day=.6); vv=M@Vector((w/2-.14,-.2,.835)); vasefl(vv.x,vv.y,vv.z,'ceramic',.13,('p_white','p_blush'),.06)
    for s in(-1,1): q=M@Vector((s*(R_+.16),-.0,1.55)); 
def shower(x0,x1,y0,y1,z,gl,h=2.55):
    """glass screen on side gl ('N','S','E','W'), brass rain head"""
    cx,cy=(x0+x1)/2,(y0+y1)/2; k={'E':('y',x1),'W':('y',x0),'N':('x',y0),'S':('x',y1)}[gl]; a,b=(min(y0,y1),max(y0,y1)) if k[0]=='y' else (x0,x1); L_=b-a
    P=lambda s,e:[(k[1],s,z),(k[1],e,z),(k[1],e,z+2.15),(k[1],s,z+2.15)] if k[0]=='y' else [(s,k[1],z),(e,k[1],z),(e,k[1],z+2.15),(s,k[1],z+2.15)]
    quad(P(a,a+L_*.58),'glass'); wb(k[0],k[1]-.012,k[1]+.012,a,a+L_*.58,z+2.14,z+2.17,'goldp'); wb(k[0],k[1]-.012,k[1]+.012,a+L_*.58-.01,a+L_*.58+.01,z,z+2.17,'goldp'); wb(k[0],k[1]-.03,k[1]+.03,a,b,z,z+.03,'nero')
    cyl((cx,cy,z+2.28),.16,.015,'goldp',40); tube([(cx,cy,z+2.29),(cx,cy,z+h+.6)],.012,'goldp',10)
def tv(ax,c,d,a0,z,w=1.9):
    h=w*.565; wb(ax,c+d*.03,c+d*.065,a0-w/2,a0+w/2,z,z+h,'black'); y=c+d*.0665; quad([(a0-w/2+.008,y,z+.008),(a0+w/2-.008,y,z+.008),(a0+w/2-.008,y,z+h-.008),(a0-w/2+.008,y,z+h-.008)] if ax=='x' else [(y,a0-w/2+.008,z+.008),(y,a0+w/2-.008,z+.008),(y,a0+w/2-.008,z+h-.008),(y,a0-w/2+.008,z+h-.008)],'screen')
def console(ax,c,d,a0,w,z=0.,m='nero'):
    wb(ax,c+d*.01,c+d*.40,a0-w/2,a0+w/2,z+.80,z+.84,m)
    for s in(-1,1):
        for (u0,u1) in((.02,.045),(.36,.385)): wb(ax,c+d*u0,c+d*u1,a0+s*(w/2-.05)-.0125,a0+s*(w/2-.05)+.0125,z,z+.80,'goldp')
        wb(ax,c+d*.02,c+d*.385,a0+s*(w/2-.05)-.0125,a0+s*(w/2-.05)+.0125,z,z+.02,'goldp')
    wb(ax,c+d*.045,c+d*.36,a0-w/2+.05,a0+w/2-.05,z+.15,z+.165,'glass')
