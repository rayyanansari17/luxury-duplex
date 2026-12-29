"""modern Italian interior pieces"""
from kit import *
from mathutils import noise as MN
def statu(name,base,v1,v2,sc=1.,tile=None,rough=.06,k1=.85,k2=.6,kg=.55,cloud=.90,joint=(.50,.47,.43),jw=.0012):
    """polished Italian marble: long diagonal veins, fine side veins and a touch of gold"""
    s=N(name); p=s.pos(); fr=None
    if tile:
        q=s.vm('MULTIPLY',p,(1/tile[0],1/tile[1],0.)); cell=s.vm('FLOOR',q); wn=s.n('ShaderNodeTexWhiteNoise',noise_dimensions='3D'); s.l(cell,wn.inputs[0]); p=s.vm('ADD',p,s.vm('SCALE',wn.outputs['Color'],scale=17.)); fr=q
    m=s.n('ShaderNodeMapping',vector_type='TEXTURE'); s.l(p,m.inputs['Vector']); m.inputs['Rotation'].default_value=(.62,.70,.35); m.inputs['Scale'].default_value=(1.,1.,2.7); p2=m.outputs[0]
    w=s.noise(p2,.9*sc,6,.58); p3=s.vm('ADD',p2,s.vm('SCALE',s.vm('SUBTRACT',w.outputs['Color'],(.5,.5,.5)),scale=1.25/sc)); wf=s.noise(p,7*sc,4,.6); p3=s.vm('ADD',p3,s.vm('SCALE',s.vm('SUBTRACT',wf.outputs['Color'],(.5,.5,.5)),scale=.07/sc))
    r=lambda v,f,d=2: s.math('ABSOLUTE',s.math('SUBTRACT',s.noise(s.vm('ADD',p3,v),f*sc,d,.4).outputs[0],.5))
    a,b,g=r((0,0,0),.85),r((5.1,2.7,9.3),1.9),r((1.7,8.2,3.9),1.25); t=s.noise(p2,.75*sc,2).outputs[0]; t2=s.noise(s.vm('ADD',p2,(4.,7.,1.)),1.1*sc,2).outputs[0]; cl=s.noise(p3,.8*sc,5).outputs[0]
    core=s.math('MULTIPLY',s.rng(a,.002,.020,1,0),s.rng(t,.38,.56)); soft=s.math('MULTIPLY',s.rng(a,0,.075,1,0),s.rng(t,.36,.60)); fine=s.math('MULTIPLY',s.rng(b,.001,.011,1,0),s.rng(t2,.44,.62)); au=s.math('MULTIPLY',s.rng(g,.001,.010,1,0),s.rng(t2,.40,.56,1,0))
    c=s.mix(s.rng(cl,.35,.68),base,tuple(x*cloud for x in base)); mid=tuple(.45*x+.55*y for x,y in zip(base,v1)); c=s.mix(s.math('MULTIPLY',soft,.50),c,mid); c=s.mix(s.math('MULTIPLY',au,kg),c,v2); c=s.mix(s.math('MULTIPLY',fine,k2),c,mid); c=s.mix(s.math('MULTIPLY',core,k1),c,v1)
    if tile:
        f=s.vm('FRACTION',fr); sp=s.n('ShaderNodeSeparateXYZ'); s.l(f,sp.inputs[0]); jj=None
        for i,z in((0,tile[0]),(1,tile[1])):
            e=s.math('MULTIPLY',s.math('MINIMUM',sp.outputs[i],s.math('SUBTRACT',1.,sp.outputs[i])),z); g_=s.math('LESS_THAN',e,jw); jj=g_ if jj is None else s.math('MAXIMUM',jj,g_)
        c=s.mix(jj,c,joint)
    s.pbr(c,rough,Specular_IOR_Level=.5,Coat_Weight=.3,Coat_Roughness=.03); return s.m
statu('calf',(.70,.675,.635),(.30,.265,.235),(.50,.36,.20),.62,(1.2,2.4),.055,k1=.7,k2=.4,kg=.45)
statu('calb',(.70,.68,.645),(.17,.155,.145),(.52,.35,.17),.95)
statu('greyst',(.40,.375,.345),(.74,.70,.64),(.24,.21,.185),1.1,None,.22,k1=.75,k2=.6,kg=.5,cloud=.84)
simple('silk',(.74,.71,.66),.55,nz=1.2,bs=160,bst=.03); simple('stairw',(.47,.42,.355),.6,nz=1.2,bs=160,bst=.03); simple('taupel',(.33,.285,.235),.38,nz=1.); simple('greige_l',(.50,.455,.395),.40,nz=1.); simple('bronzeb',(.23,.155,.095),.28,1.); simple('brush',(.80,.60,.34),.26,1.,bs=300,bst=.03); simple('gun',(.085,.08,.075),.28,1.); simple('matw',(.80,.785,.755),.42); simple('hobg',(.010,.010,.011),.05)
simple('sheet',(.83,.82,.795),.9,bs=700,bst=.10); simple('duvetw',(.80,.78,.745),.92,bs=520,bst=.18)
glass('glassbz',(.84,.74,.63),1.); emit('opal',(1.,.87,.70),4.2)
s=N('mirrorbz'); s.pbr((.62,.50,.40),.01,1.)
boucle('v_greige',(.46,.40,.335)); boucle('v_stone',(.62,.565,.49)); boucle('v_coal',(.085,.080,.075)); velvet('v_cognac',(.34,.135,.052)); velvet('v_forest',(.020,.085,.058)); velvet('v_ink',(.030,.052,.105)); velvet('v_sandy',(.50,.405,.30),.9,.35); velvet('drapeK',(.36,.30,.235),.85,.4,300,.2); velvet('drapeI',(.60,.54,.46),.85,.35,300,.2)
carpet('rugs',(.62,.575,.505),(.46,.41,.345),1.1); carpet('rugt_',(.50,.44,.365),(.33,.28,.225),1.3); carpet('rugn',(.56,.53,.485),(.30,.31,.345),1.0)
# ------------------------------------------------ walls
def panels(ax,c,d,a,b,z0,z1,m='silk',n=None,j='bronzeb',skirt=True,grain='z'):
    """large flush panels with slim shadow lines"""
    a,b=min(a,b),max(a,b); n=n or max(1,round((b-a)/1.15)); 
    for p,q,s,e in rects(ax,c,a,b,z0,z1): wb(ax,c,c+d*.016,p,q,s,e,m,grain)
    for i in range(1,n):
        x=a+(b-a)*i/n
        for p,q,s,e in rects(ax,c,a,b,z0,z1):
            if p+.03<x<q-.03: wb(ax,c,c+d*.0172,x-.004,x+.004,s,e,j)
    if skirt:
        for p,q,s,e in rects(ax,c,a,b,z0,z0+.07): wb(ax,c,c+d*.022,p,q,s,e,j)
def ledv(ax,c,d,a,z0,z1): wb(ax,c,c+d*.020,a-.014,a+.014,z0,z1,'bronzeb'); wb(ax,c,c+d*.0215,a-.007,a+.007,z0+.01,z1-.01,'ledsoft')
def slab(ax,c,d,a,b,z0,z1,m='calb',th=.028,halo=True):
    if halo: wb(ax,c+d*.001,c+d*.008,a-.05,b+.05,z0-.05,z1+.05,'ledsoft')
    wb(ax,c+d*.008,c+d*(.008+th),a,b,z0,z1,m)
# ------------------------------------------------ lights
def halo(x,y,top,rings,e=34.,m='brush'):
    """slim floating light rings, each hung on fine wires"""
    lathe((x,y,top),[(0,-.035),(.13,-.035),(.135,0)],m,48)
    for (R,z,tx,ty,dx,dy) in rings:
        M=Tm(x+dx,y+dy,z,0,1.,tx,ty); lathe((0,0,0),[(R-.011,0),(R+.011,0),(R+.011,.050),(R-.011,.050),(R-.011,0)],m,120,M=M); lathe((0,0,0),[(R-.0122,.008),(R-.0122,.042)],'led',120,M=M); lathe((0,0,0),[(R-.008,-.0012),(R+.008,-.0012)],'led',120,M=M)
        for i in range(3): a=6.283*(i+.2)/3; p=M@Vector((R*math.cos(a),R*math.sin(a),.05)); tube([tuple(p),(x+.09*math.cos(a),y+.09*math.sin(a),top-.03)],.0016,m,6)
        light('POINT',(x+dx,y+dy,z-.03),e*R/.45,R*.6,day=.5)
def sph(x,y,z,r,m,n=36): lathe((x,y,z),[(max(.0005,r*math.sin(math.pi*t/18)),-r*math.cos(math.pi*t/18)) for t in range(19)],m,n)
def globes(x,y,top,items,e=9.,m='brush',can=.16):
    """opal glass globes on fine drops"""
    lathe((x,y,top),[(0,-.03),(can,-.03),(can+.004,0)],m,56)
    for (dx,dy,z,r) in items: tube([(x+dx*.55,y+dy*.55,top-.02),(x+dx*.55,y+dy*.55,top-.06),(x+dx,y+dy,min(top-.12,z+r+.35)),(x+dx,y+dy,z+r)],.0028,m,8); cyl((x+dx,y+dy,z+r*.86),r*.34,r*.42,m,24); sph(x+dx,y+dy,z,r,'opal'); light('POINT',(x+dx,y+dy,z-r-.02),e*(r/.08),r,day=.5)
def barlight(x,y,top,z,Lg,ax='x',m='gun'):
    dx,dy=(1,0) if ax=='x' else (0,1); P=lambda t,w,h0,h1,mm: box(x-dx*Lg/2-dy*w+0*t,y-dy*Lg/2-dx*w,h0,x+dx*Lg/2+dy*w,y+dy*Lg/2+dx*w,h1,mm); P(0,.012,z,z+.045,m); P(0,.008,z-.0015,z,'led')
    for s_ in(-1,1): tube([(x+dx*s_*Lg*.40,y+dy*s_*Lg*.40,z+.045),(x+dx*s_*Lg*.40,y+dy*s_*Lg*.40,top)],.0018,m,6); cyl((x+dx*s_*Lg*.40,y+dy*s_*Lg*.40,top-.02),.03,.02,m,24)
    light('AREA',(x,y,z-.01),46.,Lg if ax=='x' else .05,.05 if ax=='x' else Lg,day=.5)
def cylpend(x,y,top,z,m='brush'): tube([(x,y,z+.26),(x,y,top)],.0018,m,6); cyl((x,y,z),.026,.26,m,32); cyl((x,y,z-.001),.020,.002,'led',24); cyl((x,y,top-.02),.035,.02,m,28); light('SPOT',(x,y,z-.01),16.,.03,spot=110,day=.5)
def globelamp(x,y,z,r=.095,m='brush',e=8.): cyl((x,y,z),.055,.018,m,36); tube([(x,y,z+.01),(x,y,z+.07)],.010,m,12); sph(x,y,z+.07+r,r,'opal'); light('POINT',(x,y,z+.09+2*r),e,r,day=.4)
def msconce(ax,c,d,a,z,h=.62,m='brush'):
    """slim vertical light bar"""
    wb(ax,c,c+d*.018,a-.02,a+.02,z-.05,z+.05,m); wb(ax,c+d*.018,c+d*.05,a-.011,a+.011,z-h/2,z+h/2,m); wb(ax,c+d*.05,c+d*.0515,a-.006,a+.006,z-h/2+.01,z+h/2-.01,'led'); p=(a,c+d*.09,z) if ax=='x' else (c+d*.09,a,z); light('POINT',p,9.,.08,day=.5)
# ------------------------------------------------ seating
def mrun(M,w,m='v_cream',dep=.92,n=2,arml=True,armr=True):
    """low Italian modular sofa: back at y=0, seats towards -y"""
    al,ar=(.15 if arml else 0),(.15 if armr else 0); rbox((w/2,-dep/2,.19),(w-.004,dep-.01,.15),.035,m,M); L_=w-al-ar; k=L_/n
    for x in(.09,w-.09):
        for y in(-.10,-dep+.10): box(x-.045,y-.008,0,x+.045,y+.008,.118,'gun',M=M)
    box(.06,-dep+.08,.100,w-.06,-.08,.116,'gun',M=M)
    rbox((w/2,-.085,.43),(w-.004,.165,.40),.055,m,M)
    for a,x in((al,.075),(ar,w-.075)):
        if a: rbox((x,-dep/2,.365),(.15,dep-.01,.27),.055,m,M,puff=.004)
    for i in range(n):
        x=al+k*(i+.5); rbox((x,-dep/2-.075,.345),(k*.994,dep-.17,.17),.055,m,M,puff=.018); rbox((0,0,.19),(k*.95,.18,.38),.080,m,M@Tm(x,-.255,.42,0,1,-13),puff=.032)
def ctable(x,y,r=.42,h=.32,top='calb',base='bronzeb'):
    lathe((x,y,0),[(0,0),(r*.62,0),(r*.62,.012),(r*.50,.03),(r*.44,h*.5),(r*.50,h-.05),(r*.60,h-.034),(0,h-.034)],base,72); lathe((x,y,0),[(0,h-.034),(r-.004,h-.034),(r,h-.030),(r,h-.004),(r-.004,h),(0,h)],top,96)
def books(x,y,z,rot=0,cols=('linen','v_cognac','charcoal')):
    for i,c in enumerate(cols): w=.26-.02*i; rbox((0,0,0),(w,.19-.012*i,.026),.004,c,Tm(x,y,z+.013+.027*i,rot+7*i))
def bowl(x,y,z,r=.11,m='bronzeb'): lathe((x,y,z),[(0,.0),(r*.4,0),(r*.8,.03),(r,.07),(r*.97,.07),(r*.76,.038),(0,.012)],m,48)
def mvase(x,y,z,h=.24,m='matw',cols=('p_white','p_blush'),r=.12): lathe((x,y,z),[(0,0),(.05,0),(.075,h*.18),(.08,h*.45),(.055,h*.78),(.030,h*.9),(.032,h),(.026,h)],m,40); cols and bouquet(x,y,z+h+r*.5,r,cols,26)
def mpot(x,y,z=0.,h=.40,r=.17,m='planter',s=.8,kind='fern'):
    lathe((x,y,z),[(0,0),(r*.80,0),(r*.92,.03),(r,h*.5),(r,h-.012),(r-.01,h),(r*.9,h),(r*.88,h-.05),(0,h-.05)],m,56); cyl((x,y,z+h-.06),r*.86,.012,'soil',26)
    if kind=='areca':
        for i in range(2): inst(ARECA,'areca',Tm(x+.03*(i*2-1),y,z+h-.06,random.random()*360,s*(1-.18*i)))
    else: put(kind,x,y,z+h-.10,random.random()*360,s)
# ------------------------------------------------ beds
def cloth(M,w,y0,y1,top,drop,foot,m,seed=0,amp=.010,puffy=.018,nx=90,ny=80):
    """draped fabric over a mattress, with soft folds"""
    U=np.linspace(-w/2-drop,w/2+drop,nx+1); Vv=np.linspace(0,(y0-y1)+foot,ny+1); v=[];L_=y0-y1; r=.045
    def edge(t,lim):   # distance past the edge -> (in-plane position, fall)
        if t<=lim-r: return t,0.
        s_=t-(lim-r); a=min(s_/r,math.pi/2); return lim-r+r*math.sin(a),r*(1-math.cos(a))+max(0,s_-r*math.pi/2)
    for vv in Vv:
        py,fy=edge(vv,L_) if foot else (vv,0.)
        for u in U:
            px,fx=edge(abs(u),w/2); fx_=max(fx,fy); sgn=1 if u>=0 else -1; yy=y0-vv; P=Vector((u*2.1+seed*3.1,yy*2.1,seed*1.7)); f1=MN.noise(P); f2=abs(MN.noise(P*2.3+Vector((3,1,7)))); f3=MN.noise(P*5.3)
            h=puffy*f1+amp*(1-2.4*f2)+amp*.45*f3; side=min(1.,fx/.08); sf=min(1.,fy/.08); wave=.015*(1+math.sin(yy*21+3*f1))*side*min(1,fx/.22); wv=.015*(1+math.sin(u*21+3*f1))*sf*min(1,fy/.22)
            v.append((sgn*(px+wave+abs(h)*.5*side),y0-py-wv-abs(h)*.5*sf,top-fx_+h*(1-max(side,sf))))
    f=[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(ny) for i in range(nx)]; add(m,v,f,[[(v[i][0]*1.,v[i][1]) for i in q_] for q_ in f],True,M)
def pillow(M,x,y,z,w,h,t,m,tilt,rot=0):
    n=26; v=[]; M2=M@Tm(x,y,z,rot,1.,tilt)
    for s_ in(1,-1):
        for j in range(n+1):
            for i in range(n+1):
                a,b=2*i/n-1,2*j/n-1; e=(1-abs(a)**3.2)*(1-abs(b)**3.2); g=max(0,e)**.42; pin=1-.045*(abs(a)**4*(1-b*b)+0); pin2=1-.045*(abs(b)**4*(1-a*a)); nz=MN.noise(Vector((a*2.2+x*5,b*2.2+y*3,s_*2.+z)))*.05; v.append((a*w/2*pin2*(1 if 1 else 0),s_*(t/2*g*(1+nz*2)),(b+1)*h/2*pin+(1-pin)*h/2))
    W=n+1; f=[]
    for k in(0,1):
        o=k*W*W
        for j in range(n):
            for i in range(n): q_=(o+j*W+i,o+j*W+i+1,o+(j+1)*W+i+1,o+(j+1)*W+i); f.append(q_[::-1] if k==0 else q_)
    add(m,v,f,[[(v[i][0],v[i][2]) for i in q_] for q_ in f],True,M2)
def mbed(x,y,rot,vel,throw,W_=2.95,w=1.72,l=2.02,cush=('v_cognac',)):
    """upholstered platform bed with a wall-wide headboard, floating side drawers and slim pendants"""
    M=L(x,y,rot); box(-W_/2,-.030,.06,W_/2,0,1.225,'walnut','x',M=M); box(-W_/2,-.050,1.205,W_/2,0,1.222,'brush',M=M); n=6; k=(W_-.02)/n
    for i in range(n): rbox((-W_/2+.01+k*(i+.5),-.080,.665),(k-.008,.10,1.07),.028,vel,M,puff=.006)
    box(-w/2+.14,-l+.04,0,w/2-.14,-.12,.085,'black',M=M); box(-w/2+.11,-l+.01,.070,w/2-.11,-.12,.084,'ledsoft',M=M); rbox((0,-l/2-.04,.205),(w-.005,l-.03,.235),.03,vel,M); rbox((0,-l/2-.09,.415),(w,l-.04,.24),.07,'sheet',M)
    cloth(M,w+.03,-.66,-l-.075,.572,.33,.33,'duvetw',seed=x); cloth(M,w+.055,-.62,-.92,.590,.26,0,'sheet',seed=x,ny=22); cloth(M,w+.070,-1.36,-1.90,.588,.37,0,throw,seed=x,ny=44)
    for sg in(-1,1): pillow(M,sg*.43,-.285,.545,.76,.50,.20,'sheet',-21); pillow(M,sg*.42,-.44,.550,.68,.44,.19,'duvetw',-30,sg*2)
    for i,c in enumerate(cush): pillow(M,(-.0 if len(cush)==1 else (.26 if i else -.26)),-.60,.560,.56 if len(cush)==1 else .46,.34 if len(cush)==1 else .42,.16,c,-34,4*(i*2-1))
    for sg in(-1,1):
        sx=sg*(w/2+.33); p=M@Vector((sx,-.30,0)); a_=(sx-.235,-.50); rr=(sx-.235,-.50,sx+.235,-.12); box(rr[0],rr[1],.30,rr[2],rr[3],.52,'walnut','x',M=M); box(rr[0]-.006,rr[1]-.006,.52,rr[2]+.006,rr[3],.54,'calb',M=M); box(rr[0]+.004,rr[1]-.004,.405,rr[2]-.004,rr[1]+.0,.412,'brush',M=M); box(rr[0]+.03,rr[1]+.03,.293,rr[2]-.03,rr[3]-.03,.2995,'ledsoft',M=M)
        g=M@Vector((sx,-.27,0)); cylpend(g.x,g.y,H-.02,1.02); b_=M@Vector((sx-.02*sg,-.36,.54)); 
        if sg>0: books(b_.x,b_.y,.54,rot+12)
        else: mvase(b_.x,b_.y,.54,.15,'matw',('p_white',),.065)
    return M
def msettee(M,w=1.45,m='v_cream'):
    """slim bed-end sofa with a low curved back"""
    rbox((w/2,-.27,.345),(w-.02,.52,.15),.055,m,M,puff=.010); rbox((w/2,-.055,.53),(w-.02,.11,.34),.050,m,M)
    for x in(.065,w-.065): rbox((x,-.25,.475),(.11,.46,.24),.048,m,M)
    for x in(.14,w-.14):
        for y in(-.45,-.09): cyl((x,y,0),.010,.28,'gun',14,M=M)
# ------------------------------------------------ wardrobes
def mrobe(ax,c,d,a,b,pat='gsg',h=2.98,seed=1,lac='greige_l'):
    """sliding wardrobe: bronze glass doors with a lit interior, and plain lacquer or mirror doors"""
    a,b=min(a,b),max(a,b); wardrobe(ax,c,d,a,b,0,h,.44,seed=seed); n=len(pat); w=(b-a)/n; wb(ax,c,c+d*.50,a,b,h,h+.035,'gun'); wb(ax,c+d*.445,c+d*.50,a,b,0,.03,'gun')
    for r in((a-.014,a-.001),(b+.001,b+.014)): wb(ax,c,c+d*.50,*r,0,h,'walnut','z')
    for i,k in enumerate(pat):
        p,q_=a+w*i+.002,a+w*(i+1)-.002; o=.462 if i%2 else .484
        if k=='g':
            for u in((p+.014,p+.026),(q_-.026,q_-.014)): wb(ax,c+d*.415,c+d*.435,*u,.12,h-.08,'led')
        if k=='g':
            P=[(p,c+d*o,.05),(q_,c+d*o,.05),(q_,c+d*o,h-.02),(p,c+d*o,h-.02)]; P=P if ax=='x' else [(y_,x_,z_) for x_,y_,z_ in P]; quad(P,'glassbz')
            for r in((p,p+.020,.03,h),(q_-.020,q_,.03,h),(p+.02,q_-.02,.03,.055),(p+.02,q_-.02,h-.025,h)): wb(ax,c+d*(o-.010),c+d*(o+.010),*r,'gun')
        else:
            wb(ax,c+d*(o-.010),c+d*(o+.010),p,q_,.03,h,{'s':lac,'m':'mirrorbz','w':'walnut'}[k],'z')
            for r in((p,p+.007),(q_-.007,q_)): wb(ax,c+d*(o-.010),c+d*(o+.0125),*r,.03,h,'gun')
        x=(q_-.045) if i<n/2 else (p+.045); wb(ax,c+d*(o+.010),c+d*(o+.026),x-.005,x+.005,.80,1.70,'brush')
# ------------------------------------------------ bathrooms
def rrect(w,h,r,n=8):
    P=[]
    for (cx,cz,a0) in((w/2-r,r,-90),(w/2-r,h-r,0),(-w/2+r,h-r,90),(-w/2+r,r,180)):
        for i in range(n+1): a=math.radians(a0+90*i/n); P.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    return P
def mvanity(x,y,rot,w=.95,mz=(1.02,2.08),top='calb',mw=None,front='walnut',tall=False):
    """floating fluted vanity, thick marble top, stone basin, wall tap and a wide lit mirror"""
    M=Tm(x,y,0,rot); dp=.48; box(-w/2,-dp+.02,.40,w/2,0,.735,'walnutd',M=M); n=int(w/.030)
    for i in range(n): cyl((-w/2+w*(i+.5)/n,-dp+.02,.405),.0135,.325,front,10,M=M,cap=False)
    box(-w/2-.004,-dp-.004,.735,w/2+.004,0,.815,top,M=M); box(-w/2+.03,-dp+.05,.392,w/2-.03,-.05,.399,'led',M=M)
    lathe((0,-.255,.815),[(0,.018),(.10,.018),(.150,.045),(.168,.105),(.180,.108),(.184,.100),(.178,.045),(.155,.0),(0,0)],'matw',64,M=M,sx=1.18,sy=.92); lathe((0,-.255,.815),[(0,.0195),(.018,.0195)],'brush',20,M=M)
    tube([(0,-.004,1.0),(0,-.17,1.0),(0,-.185,.985)],.011,'brush',14,M=M); box(-.12,-.012,.965,-.05,0,1.035,'brush',M=M); tube([(-.085,-.01,1.0),(-.085,-.05,1.0),(-.085,-.05,1.045)],.006,'brush',10,M=M); box(-.035,-.010,.965,.035,0,1.035,'brush',M=M)
    mw=mw or w-.02; h=mz[1]-mz[0]-.10; P=rrect(mw,h,.055); z0=mz[0]+.10; add('ledsoft',[(p*(1+.05/mw),-.006,z0+h/2+(z_-h/2)*(1+.05/h)) for p,z_ in P],[tuple(range(len(P)))],None,False,M); add('mirror',[(p,-.030,z0+z_) for p,z_ in P],[tuple(range(len(P)))],None,False,M); tube([(p,-.026,z0+z_) for p,z_ in P],.005,'gun',8,closed=True,M=M)
    mirrorsign(M,mw/2-.105,-.0315,z0+.13,.17)
    p=M@Vector((0,-.34,2.15)); light('POINT',tuple(p),10.,.1,day=.6); v_=M@Vector((w/2-.10,-.13,.815))
    if w>.6: mvase(v_.x,v_.y,.815,.12,'matw',('p_white',),.055)
    u=M@Vector((-w/2+.08,-.12,.815)); cyl((u.x,u.y,.815),.028,.12,'v_cognac' if 0 else 'bronzeb',28); cyl((u.x,u.y,.935),.008,.04,'brush',12)
def mwc(x,y,rot,box_m='calb'):
    """wall-hung toilet with a marble boxing and flush plate"""
    M=Tm(x,y,0,rot); box(-.34,0,0,.34,.16,1.10,box_m,M=M); box(-.345,-.006,1.10,.345,.165,1.118,'bronzeb',M=M); box(-.105,-.010,.90,.105,0,1.03,'gun',M=M); box(-.098,-.0135,.907,-.004,-.010,1.023,'brush',M=M); box(.004,-.0135,.907,.098,-.010,1.023,'brush',M=M)
    v=[];n=48; prof=((.11,.18,.12),(.155,.235,.17),(.178,.265,.27),(.182,.272,.385),(.182,.272,.40),(.176,.264,.418),(.0,.0,.420))
    for (a,b,zz) in prof:
        for i in range(n): t=6.283*i/n; cx,cy=math.cos(t),math.sin(t); v.append((a*np.sign(cx)*abs(cx)**.75,-.275+(b*np.sign(cy)*abs(cy)**.85 if cy<0 else min(b,.275)*abs(cy)**.45),zz))
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]; add('ceramic',v,f,None,True,M)
def mshower(x0,x1,y0,y1,sides,rain,floor='calb'):
    for ax,c,a,b,gap in sides:
        e=b-gap; P=[(a,c,.02),(e,c,.02),(e,c,2.25),(a,c,2.25)] if ax=='x' else [(c,a,.02),(c,e,.02),(c,e,2.25),(c,a,2.25)]; quad(P,'glassf'); wb(ax,c-.007,c+.007,a,e,0,.022,'gun'); wb(ax,c-.007,c+.007,a,b,2.25,2.272,'gun'); wb(ax,c-.005,c+.005,e-.005,e+.005,.02,2.25,'gun')
    x,y=rain; box(x-.15,y-.15,2.38,x+.15,y+.15,2.392,'brush'); tube([(x,y,2.39),(x,y,H)],.010,'brush',10); box(x0,y0,0,x1,y1,.010,floor); box((x0+x1)/2-.20,y1-.09,.010,(x0+x1)/2+.20,y1-.05,.012,'gun')
def niche(ax,c,d,a,b,z0,z1,m='calb'):
    """lit shelf recess, built as a shallow framed box"""
    wb(ax,c,c+d*.012,a,b,z0,z1,'niche'); 
    for r in((a-.02,a,z0-.02,z1+.02),(b,b+.02,z0-.02,z1+.02),(a,b,z0-.02,z0),(a,b,z1,z1+.02),(a,b,(z0+z1)/2-.008,(z0+z1)/2+.008)): wb(ax,c,c+d*.10,*r,'bronzeb')
    for i,z_ in enumerate((z0,(z0+z1)/2+.008)):
        for k in range(3): u=a+(b-a)*(k+.6)/3.2; p=(u,c+d*.055) if ax=='x' else (c+d*.055,u); cyl((*p,z_),.022,.10+.03*((k+i)%2),('matw','bronzeb','greige_l')[(k+i)%3],22)
def towels(ax,c,d,a,z,cols=('v_stone','v_greige')):
    P=lambda u,o,zz:(u,c+d*o,zz) if ax=='x' else (c+d*o,u,zz); tube([P(a-.26,.07,z),P(a+.26,.07,z)],.008,'brush',10)
    for s_ in(-1,1): tube([P(a+s_*.24,0,z),P(a+s_*.24,.07,z)],.007,'brush',10)
    for i,m in enumerate(cols): u=a-.115+.23*i; rbox(P(u,.07,z-.27),(.20,.035,.58) if ax=='x' else (.035,.20,.58),.012,m)
# ------------------------------------------------ Landmark Constructions branding
import re as _re
_LG={}
def _logomesh(dep):
    """the real logo artwork, cut as solid metal: 1 m tall, centred, facing +z of its own frame"""
    if dep in _LG: return _LG[dep]
    d_=_re.search(r' d="([^"]+)"',open('/home/claude/villa/web/logo_w.svg').read())[1]; cu=D.curves.new('lg','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=dep/2
    for sub in d_.split('M')[1:]:
        pts=[tuple(map(float,p.split(','))) for p in _re.split('[LZz ]+',sub) if ',' in p]
        if len(pts)<3: continue
        s=cu.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=True
        for p,(a,b) in zip(s.points,pts): p.co=((a-1268)/3094,(1547-b)/3094,0,1)
    o=D.objects.new('lg',cu); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=D.meshes.new_from_object(o.evaluated_get(dg)); D.objects.remove(o); me.materials.clear(); _LG[dep]=me; return me
def _sf(ax,c,d,u,z):   # frame on a wall: x = viewer's right, y = up, z = out of the wall
    r=Vector((-d,0,0)) if ax=='x' else Vector((0,d,0)); n=Vector((0,d,0)) if ax=='x' else Vector((d,0,0)); p=Vector((u,c,z)) if ax=='x' else Vector((c,u,z)); return Matrix(((r.x,0,n.x,p.x),(r.y,0,n.y,p.y),(0,1,0,p.z),(0,0,0,1)))
def _lgobj(M,h,dep,off,m):
    k=(dep,m)
    if k not in _LG: q_=_logomesh(dep).copy(); q_.materials.append(MAT[m]); _LG[k]=q_
    o=D.objects.new('landmark',_LG[k]); o.matrix_world=M@Matrix.Translation((0,0,off))@Matrix.Diagonal((h,h,1,1)); bpy.context.scene.collection.objects.link(o)
def sign(ax,c,d,u,z,h,m='brush',lit=False):
    """raised metal logo on a wall, optionally glowing from behind"""
    if __import__('os').environ.get('DEPTH'): return
    M=_sf(ax,c,d,u,z)
    if lit: _lgobj(M,h,.010,.027,m); _lgobj(M,h,.002,.018,'led')
    else: _lgobj(M,h,.008,.006,m)
def _pic(name,st=None):
    s=N(name); t=s.img(f'/home/claude/villa/art/{name}.png',s.uv())
    if st: e=s.n('ShaderNodeEmission'); s.l(t,e.inputs[0]); e.inputs[1].default_value=st; s.l(e.outputs[0],s.out.inputs[0])
    else: s.pbr(t,.95,nrm=s.bump(s.noise(s.pos(),420,2).outputs[0],.6,.004))
_pic('tv_logo',1.6); _pic('mat_logo')
def tvsign(ax,c,d,u,z,w): M=_sf(ax,c+d*.068,d,u,z+w*.565/2); a,b=w/2-.010,w*.565/2-.010; add('tv_logo',[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)],[(0,1,2,3)],[((0,0),(1,0),(1,1),(0,1))],False,M)
def mirrorsign(M,x,y,z,h): _lgobj(M@Matrix(((1,0,0,x),(0,0,-1,y),(0,1,0,z),(0,0,0,1))),h,.001,.0005,'matw')
