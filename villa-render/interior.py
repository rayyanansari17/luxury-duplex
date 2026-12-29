# ================= modern Italian interior =================
CR=dict(floor='calf',skirt=None,drop=.17,band=.42)
FL=lambda ax,c,d,a,b,m='walnut',z1=H-.03: line(ax,c,d,a,b,0,z1,'flute:'+m,None)
MB=lambda ax,c,d,a,b,m='calb',z1=H: line(ax,c,d,a,b,0,z1,'marble:'+m,None)
def bigmirror(ax,c,d,a,b,z0,z1,n=1):
    wb(ax,c+d*.001,c+d*.008,a-.045,b+.045,z0-.045,z1+.045,'ledsoft'); wb(ax,c+d*.008,c+d*.030,a,b,z0,z1,'mirror')
    for r in((a-.012,a,z0-.012,z1+.012),(b,b+.012,z0-.012,z1+.012),(a,b,z0-.012,z0),(a,b,z1,z1+.012)): wb(ax,c,c+d*.036,*r,'gun')
    for i in range(1,n): x=a+(b-a)*i/n; wb(ax,c+d*.028,c+d*.0312,x-.0025,x+.0025,z0,z1,'gun')
# ---------- hall
GRP[0]='hall'
R(23.58,36,25.5,13.08,N=None,S=None,E=None,W=None,dl=20.,**CR)
y0,y1=17.33*q,25.5*q; X=23.58*q; S0=13.08*q; Yn=25.5*q; XE=36*q
MB('y',X,1,18.35*q,22.0*q,'emperador'); FL('y',X,1,y0,18.33*q); FL('y',X,1,22.02*q,22.95*q); panels('y',X,1,22.97*q,y1,0,H,n=1)
panels('y',XE,-1,S0,Yn,0,H); MB('x',S0,1,X,XE,'calb'); panels('x',Yn,-1,X,27.2*q,0,H,n=1); panels('x',Yn,-1,31.1*q,XE,0,H,n=1); FL('x',Yn,-1,27.2*q,31.1*q)
YT=20.1*q; tv('y',X+.02,1,YT,.98,1.36); wb('y',X+.02,X+.38,17.75*q,22.6*q,.30,.50,'walnut','y'); wb('y',X+.02,X+.386,17.73*q,22.62*q,.50,.525,'nero'); wb('y',X+.05,X+.35,17.85*q,22.5*q,.288,.298,'led')
for y in(18.96,20.17,21.38): wb('y',X+.38,X+.3815,y*q-.003,y*q+.003,.31,.49,'black')
mvase(X+.20,22.1*q,.525,.20,'matw',('p_white','p_blush'),.10); books(X+.20,18.35*q,.525,80); bowl(X+.20,19.0*q,.525,.085)
ES=35.15*q; M=L(ES,S0+.05,180); LS=ES-25.45*q; mrun(M,LS,'v_cream',.92,3,False,True)
def pil(M,x,m,s=.48,rot=0,y=-.40,z=.42,t=-22): pillow(M,x,y,z,s,s,.17,m,t,rot)
pil(M,.40,'v_cognac',rot=-24); pil(M,.80,'v_stone',.44,rot=-6); pil(M,1.62,'v_forest',.46,rot=4); pil(M,2.56,'v_cognac',.44,rot=10); pil(M,2.24,'v_sandy',.40,rot=-4,y=-.46)
M=L(ES,20.1*q,-90); mrun(M,20.1*q-S0-.97+.02,'v_cream',.92,1,True,False); pil(M,.42,'v_forest',rot=-8); pil(M,.78,'v_stone',.42,rot=4,y=-.46)
wb('y',ES+.02,XE-.018,13.3*q,20.4*q,0,.76,'walnut','z'); wb('y',ES+.005,XE-.018,13.2*q,20.45*q,.76,.79,'nero'); globelamp((ES+XE)/2,14.0*q,.79,.10); mvase((ES+XE)/2,19.6*q,.79,.24,'matw',('p_white','p_blush'),.12); books((ES+XE)/2,17.2*q,.79,86,('charcoal','linen')); bowl((ES+XE)/2,16.3*q,.79,.09)
rug(29.6*q,17.75*q,2.9,2.3,'rugs'); ctable(29.7*q,17.7*q,.44,.31,'calb'); ctable(29.7*q+.50,17.7*q+.36,.25,.42,'nero','brush'); books(29.7*q-.10,17.7*q-.12,.31,20); bouquet(29.7*q+.14,17.7*q+.08,.44,.10,('p_white','p_blush'),22); lathe((29.7*q+.14,17.7*q+.08,.31),[(0,0),(.05,0),(.06,.05),(.045,.10),(.04,.10)],'matw',36); bowl(29.7*q+.50,17.7*q+.36,.42,.08,'brush')
bigmirror('x',S0+.024,1,26.1*q,34.75*q,1.0,2.70,3)
halo(29.8*q,18.6*q,H-.02,[(.58,2.22,7,0,0,0),(.40,2.46,-9,5,.06,.03),(.25,2.68,8,-6,-.04,0)],46.)
wb('x',Yn-.036,Yn-.34,27.7*q,30.6*q,.62,.78,'nero'); wb('x',Yn-.034,Yn-.33,27.72*q,30.58*q,.612,.62,'brush'); wb('x',Yn-.05,Yn-.30,27.8*q,30.5*q,.602,.611,'led'); frameart('x',Yn-.036,-1,29.15*q,1.02,.92,1.20,'moon','gun'); globelamp(27.98*q,Yn-.20,.78,.08); mvase(30.3*q,Yn-.20,.78,.20,'bronzeb',('p_white','p_peach'),.10); books(29.1*q,Yn-.20,.78,0,('linen','v_cognac'))
for x in(26.85,31.45): msconce('x',Yn-.016,-1,x*q,1.75)
dress('y',XE-.13,21.75*q,24.6*q,.02,3.06,'v_forest' if 0 else 'drapeK',.34,side=-1); mpot(35.15*q,21.0*q+.06,0,.42,.17,'planter',.78)
# ---------- living room
GRP[0]='living'
R(8.08,21.16,38.17,26,N=None,S=None,E=None,W=None,dl=20.,**CR)
XW,XE_=8.08*q,21.16*q; FL('y',XW,1,26*q,33.55*q); panels('y',XW,1,33.57*q,38.17*q,0,H,n=1)
for y in(28.5,31.0): ledv('y',XW+.036,1,y*q,.0,H-.05)
MB('y',XE_,-1,31.0*q,36.5*q,'calb'); FL('y',XE_,-1,29.42*q,30.98*q); FL('y',XE_,-1,36.52*q,38.17*q); panels('x',26*q,1,XW,23.7*q-.12,0,H); panels('x',38.17*q,-1,XW,XE_,0,H,n=1)
YC=33.75*q; tv('y',XE_-.022,-1,YC,1.0,1.42); wb('y',XE_-.02,XE_-.38,29.9*q,37.5*q,.28,.48,'walnut','y'); wb('y',XE_-.02,XE_-.386,29.88*q,37.52*q,.48,.505,'nero'); wb('y',XE_-.05,XE_-.35,30.0*q,37.4*q,.268,.278,'led')
for y in(31.8,33.7,35.6): wb('y',XE_-.38,XE_-.3815,y*q-.003,y*q+.003,.29,.47,'black')
mvase(XE_-.20,30.6*q,.505,.24,'bronzeb',('p_white','p_peach'),.11); books(XE_-.20,36.8*q,.505,85); bowl(XE_-.20,36.0*q,.505,.085,'brush'); mpot(XE_-.22,29.45*q,0,.40,.14,'planter',.55)
SX=10.55*q; NY=38.17*q-.12; M=L(SX,NY,0); mrun(M,18.95*q-SX,'v_greige',.92,3,False,True); pil(M,.40,'v_cream',rot=24); pil(M,.80,'v_cognac',.44,rot=6); pil(M,1.45,'v_stone',.44,rot=-4); pil(M,2.14,'v_forest',.46,rot=-8); pil(M,1.84,'v_cream',.40,rot=6,y=-.46)
M=L(SX,29.3*q,90); mrun(M,NY-.92-29.3*q+.02,'v_greige',.92,2,True,False); pil(M,.42,'v_cognac',rot=8); pil(M,.76,'v_cream',.42,rot=-4,y=-.46)
wb('y',SX-.02,SX-.19,29.35*q,33.5*q,0,.70,'walnut','z'); wb('y',SX-.012,SX-.20,29.3*q,33.55*q,.70,.725,'nero'); globelamp(SX-.105,29.9*q,.725,.075); mvase(SX-.105,32.9*q,.725,.18,'matw',('p_white',),.09); books(SX-.105,31.4*q,.725,88,('linen','charcoal'))
rug(15.6*q,31.6*q,2.9,2.3,'rugt_'); ctable(15.4*q,31.9*q,.46,.31,'nero','brush'); ctable(15.4*q+.52,31.9*q-.36,.26,.42,'calb'); books(15.4*q-.08,31.9*q+.10,.31,-15,('linen','v_forest')); bowl(15.4*q+.12,31.9*q-.14,.31,.10,'brush'); lathe((15.4*q+.52,31.9*q-.36,.42),[(0,0),(.04,0),(.055,.06),(.032,.12),(.03,.12)],'matw',32); bouquet(15.4*q+.52,31.9*q-.36,.56,.075,('p_white','p_blush'),16)
globes(15.3*q,31.7*q,H-.02,[(0,0,2.18,.115),(.28,.12,2.42,.085),(-.25,.16,2.34,.095),(.10,-.28,2.52,.075),(-.17,-.23,2.62,.065),(.33,-.14,2.70,.06),(-.36,-.06,2.76,.055)],9.)
dress('x',38.17*q-.07,9.4*q,20.6*q,.02,3.06,'drapeK',.40,side=-1); frameart('x',26*q+.018,1,16.8*q,1.02,1.70,1.10,'dune','gun'); frameart('x',26*q+.018,1,11.5*q,1.02,.80,1.10,'moon','gun')
# ---------- passage
GRP[0]='pass'
R(21.16,26.41,32.08,26,N=None,S=None,E=None,W=None,ceil='flat',down=1.5,dl=9.,floor='calf',skirt=None); panels('x',32.08*q,-1,22.16*q,26.41*q,0,H,n=1); panels('y',26.41*q,-1,26*q,32.08*q,0,H,n=1); FL('y',22.16*q,1,29.4*q,32.08*q); FL('x',29.4*q,-1,21.16*q,22.16*q); bigmirror('y',22.16*q+.036,1,30.1*q,31.45*q,.18,2.62); msconce('y',26.41*q-.016,-1,30.6*q,1.75)
# ---------- powder room
GRP[0]='wet'
BR=dict(N=None,S=None,E=None,W=None,skirt=None,ceil='flat',down=1.1)
R(22.16,26.41,38.17,32.58,floor='calf',dl=11.,**BR); MB('y',22.16*q,1,32.58*q,38.17*q,'emperador'); MB('x',38.17*q,-1,22.16*q,26.41*q); MB('x',32.58*q,1,22.16*q,26.41*q); MB('y',26.41*q,-1,32.58*q,38.17*q)
mvanity(22.16*q+.024,34.4*q,90,.66,(1.02,2.25),'nero'); mwc(26.41*q-.024,36.7*q,-90,'emperador'); towels('y',22.16*q+.022,1,36.6*q,1.25)
# ---------- large bathroom
R(0,7.58,32.92,26,floor='greyst',dl=14.,**BR); MB('y',0,1,26*q,32.92*q,'greyst'); MB('x',32.92*q,-1,0,4.75*q,'greyst'); MB('x',32.92*q,-1,4.75*q,7.58*q,'calb'); MB('y',7.58*q,-1,29.9*q,32.92*q,'calb'); FL('y',7.58*q,-1,26*q,29.88*q); MB('x',26*q,1,0,7.58*q,'greyst')
mvanity(.024,30.35*q,90,1.02,(1.02,2.16)); mwc(.024,27.45*q,90,'greyst'); mshower(4.75*q,7.5*q,29.9*q,32.85*q,(('x',29.9*q,4.75*q,7.5*q,.50),('y',4.75*q,29.9*q,32.85*q,0)),(6.2*q,31.5*q)); niche('y',7.58*q-.024,-1,30.9*q,32.1*q,1.10,1.60); towels('x',32.92*q-.022,-1,3.75*q,1.22)
cyl((0,0,0),.045,.02,'brush',24,M=Matrix.Translation((7.58*q-.045,30.4*q,1.1))@Matrix.Rotation(-math.pi/2,4,'Y'))
# ---------- bathroom beside the dressing room
R(13.33,17.91,7.83,0,floor='calf',dl=14.,**BR); MB('x',7.83*q,-1,13.33*q,17.91*q); MB('x',0,1,13.33*q,17.91*q,'verde'); MB('y',13.33*q,1,0,7.83*q); MB('y',17.91*q,-1,0,7.83*q)
mvanity(17.91*q-.024,6.2*q,-90,.80,(1.02,2.25)); mwc(17.91*q-.024,2.35*q,-90,'calb'); mshower(13.37*q,15.35*q,.03,3.75*q,(('y',15.35*q,.03,3.75*q,.50),('x',3.75*q,13.37*q,15.35*q,0)),(14.35*q,1.7*q)); niche('y',13.33*q+.024,1,1.2*q,2.6*q,1.10,1.60); towels('y',13.33*q+.022,1,4.7*q,1.22,('v_stone',)) if 0 else None
# ---------- dressing room
R(18.42,23.0,7.83,0,floor='oakfloor',dl=12.,**BR); panels('x',7.83*q,-1,18.42*q,23*q,0,H,n=1); panels('x',0,1,18.42*q,23*q,0,H,n=1); FL('y',18.42*q,1,0,4.6*q); panels('y',18.42*q,1,4.6*q,7.83*q,0,H,n=1); panels('y',23*q,-1,0,7.83*q,0,H,n=1)
wardrobe('y',23.0*q-.018,-1,.2*q,7.6*q,0,2.98,.42,seed=3); bigmirror('y',18.42*q+.036,1,.9*q,3.5*q,.16,2.62); rug(20.0*q,2.2*q,.90,1.15,'rugs'); lathe((20.0*q,2.0*q,0),[(0,.0),(.17,0),(.17,.03),(.19,.03)],'gun',56); lathe((20.0*q,2.0*q,0),[(.19,.03),(.215,.05),(.22,.20),(.22,.34),(.20,.40),(.15,.425),(0,.432)],'v_cognac',56); halo(20.5*q,4.2*q,H-.02,[(.24,2.72,0,0,0,0)],22.); frameart('y',18.42*q+.018,1,5.75*q,1.05,.55,.95,'moon','gun')
# ---------- balcony
GRP[0]='balc'
R(0,7.58,38.17,33.59,N=None,S=None,E=None,W=None,floor='deck',skirt=None,ceil='flat',down=1.3,dl=10.); line('x',38.17*q,-1,0,7.58*q,0,H,'tex:stonew',None); line('x',33.59*q,1,0,7.58*q,0,H,'tex:stonew',None); line('y',7.58*q,-1,33.59*q,38.17*q,0,H,'tex:stonew',None); FL('y',0,1,33.59*q,38.17*q); ledv('y',.036,1,35.9*q,0,H-.05)
put('lounge',.66,34.95*q,0,122,1.,{'abric':'v_cream','heen':'v_cream'}); rug(.95,35.55*q,1.25,.95,'rugs'); ctable(1.32,34.5*q,.17,.42,'nero','brush'); mpot(.34,37.35*q,0,.50,.19,'matw',.95,'areca'); mpot(7.05*q,34.1*q if 0 else 37.55*q,0,.36,.15,'charcoal',.60)
# ---------- kitchen
GRP[0]='kit'
R(13.33,23.17,25.5,17.67,N=None,S=None,E=None,W=None,dl=20.,**CR); kx0,kx1,ky0,ky1=13.33*q,23.17*q,17.67*q,25.5*q; XF=20.75*q; XT=XF
MB('x',ky1,-1,kx0,kx1); MB('y',kx0,1,ky0,ky1); panels('x',ky0,1,kx0,kx1,0,H,n=2); panels('y',kx1,-1,ky0,ky1,0,H,n=2)
def base(ax,c,d,a,b,dep,n,m='walnut',only=None):   # handleless base units with a recessed grip and brass line
    a,b=min(a,b),max(a,b); wb(ax,c,c+d*(dep-.06),a,b,0,.10,'black'); wb(ax,c,c+d*(dep-.022),a,b,.10,.855,'black'); w=(b-a)/n
    for i in range(n): wb(ax,c+d*(dep-.022),c+d*dep,a+w*i+.0015,a+w*(i+1)-.0015,.10,.805,(only or {}).get(i,m),'z')
    wb(ax,c+d*(dep-.022),c+d*(dep+.001),a,b,.803,.809,'brush'); wb(ax,c+d*(dep-.05),c+d*(dep-.045),a,b,.835,.842,'led')
sy=20.45*q; hy=22.15*q
base('y',kx0+.024,1,ky0+.02,ky1-.02,.58,4); base('x',ky1-.024,-1,kx0+.604,XF,.58,3); base('x',ky0+.018,1,kx0+.604,19.55*q,.50,2)
wb('y',kx0+.60,kx0+.6085,hy-.29,hy+.29,.14,.72,'hobg'); wb('y',kx0+.6085,kx0+.630,hy-.24,hy+.24,.655,.668,'brush'); wb('y',kx0+.6085,kx0+.6095,hy-.10,hy+.10,.685,.70,'screen')   # oven under the hob
CT='calb'; bx=lambda *r: box(r[0],r[1],.855,r[2],r[3],.90,CT); s0,s1,u0,u1=sy-.26,sy+.26,kx0+.13,kx0+.52
bx(kx0+.02,ky0+.018,kx0+.625,s0); bx(kx0+.02,s1,kx0+.625,ky1-.02); bx(kx0+.02,s0,u0,s1); bx(u1,s0,kx0+.625,s1); bx(kx0+.625,ky1-.625,XF,ky1-.02); bx(kx0+.625,ky0+.018,19.56*q,ky0+.54); box(19.56*q,ky0+.018,0,19.56*q+.03,ky0+.54,.90,CT)
for r in((u0-.002,s0,.68,u0,s1,.857),(u1,s0,.68,u1+.002,s1,.857),(u0,s0-.002,.68,u1,s0,.857),(u0,s1,.68,u1,s1+.002,.857),(u0,s0,.678,u1,s1,.682)): box(*r,'steel')
cyl(((u0+u1)/2,sy,.682),.035,.003,'gun',28); tube([(kx0+.075,sy,.90),(kx0+.075,sy,1.20)]+[(kx0+.075+.10*(1-math.cos(math.pi*i/14)),sy,1.20+.10*math.sin(math.pi*i/14)) for i in range(1,15)]+[(kx0+.275,sy,1.12)],.011,'brush',14); tube([(kx0+.075,sy+.02,.96),(kx0+.075,sy+.075,.985)],.006,'brush',10)
box(kx0+.09,hy-.30,.900,kx0+.56,hy+.30,.906,'hobg')
for dx,dy,r_ in((.21,-.15,.085),(.21,.15,.105),(.43,-.15,.105),(.43,.15,.08)): lathe((kx0+dx,hy+dy,.9062),[(r_,0),(r_+.0025,.0003),(r_+.005,0)],'steel',56)
put('pots',kx0+.27,hy+.0,.907,90,.70)
def upper(ax,c,d,a,b,z0,z1,n,pat,dep=.34):   # lit bronze-glass and lacquer wall units
    w=(b-a)/n; r=random.Random(int(a*77)); wb(ax,c,c+d*.012,a,b,z0,z1,'walnutd'); f=lambda o0,o1,p,q_,s_,e,m,g=None: wb(ax,c+d*o0,c+d*o1,p,q_,s_,e,m,g)
    for z_ in(z0,z1-.018): f(0,dep-.022,a,b,z_,z_+.018,'greige_l' if pat=='s' else 'walnut')
    for i in range(n+1): x=min(max(a+w*i,a+.009),b-.009); f(0,dep-.022,x-.009,x+.009,z0+.018,z1-.018,'greige_l' if pat=='s' else 'walnut','z')
    for i,k in enumerate(pat):
        p,e=a+w*i,a+w*(i+1)
        if k=='g':
            P=[(p+.002,c+d*(dep-.008),z0),(e-.002,c+d*(dep-.008),z0),(e-.002,c+d*(dep-.008),z1),(p+.002,c+d*(dep-.008),z1)]; P=P if ax=='x' else [(y_,x_,z_) for x_,y_,z_ in P]; quad(P,'glassbz')
            for rr in((p+.002,p+.018,z0,z1),(e-.018,e-.002,z0,z1),(p+.018,e-.018,z0,z0+.016),(p+.018,e-.018,z1-.016,z1)): f(dep-.020,dep,*rr,'gun')
            zs=[z0+.018+(z1-z0-.036)*t for t in(1/3,2/3)]
            for z_ in zs: f(.012,dep-.05,p+.01,e-.01,z_,z_+.008,'glassf'); f(.013,.020,p+.01,e-.01,z_-.010,z_-.002,'led')
            f(.014,.022,p+.02,e-.02,z1-.034,z1-.026,'led'); f(.014,.020,p+.02,e-.02,z0+.020,z0+.026,'led')
            for z_ in(z0+.02,zs[0]+.008,zs[1]+.008):
                for t in(.28,.55,.80):
                    x=p+(e-p)*t; u,v=(x,c+d*.16) if ax=='x' else (c+d*.16,x); g=r.random()
                    if g<.40: lathe((u,v,z_),[(0,0),(.028,0),(.034,.09),(.031,.09),(.025,.006),(0,.006)],r.choice(('glassf','matw')),22)
                    elif g<.80:
                        for s_ in range(5): lathe((u,v,z_+.012*s_),[(0,.003),(.05,.003),(.075,.014),(.077,.014),(.052,0)],'matw',26)
                    else: lathe((u,v,z_),[(0,0),(.04,0),(.055,.07),(.030,.13),(.032,.14)],'bronzeb',26)
        else: f(dep-.022,dep,p+.0015,e-.0015,z0,z1,'greige_l','z')
upper('y',kx0+.024,1,ky0+.02,hy-.40,1.48,2.46,2,'gg'); upper('y',kx0+.024,1,hy-.40,hy+.40,1.62,2.46,1,'s',.40); upper('y',kx0+.024,1,hy+.40,ky1-.02,1.48,2.46,1,'s'); upper('x',ky1-.024,-1,kx0+.364,XF-.005,1.48,2.46,4,'gsgg' if 0 else 'gggg')
wb('y',kx0+.05,kx0+.40,hy-.36,hy+.36,1.612,1.62,'hobg'); wb('y',kx0+.08,kx0+.10,hy-.30,hy+.30,1.606,1.612,'led')
wb('y',kx0+.024,kx0+.364,ky0+.02,ky1-.02,2.475,H-.18,'greige_l','z'); wb('x',ky1-.024,ky1-.364,kx0+.364,XF,2.475,H-.18,'greige_l','z')
for i in range(1,5): x=kx0+.364+(XF-kx0-.369)*i/4; wb('x',ky1-.364,ky1-.3645,x-.0015,x+.0015,2.475,H-.18,'black')
wb('x',ky1-.03,ky1-.345,kx0+.38,XF-.01,1.470,1.478,'led'); wb('y',kx0+.03,kx0+.345,ky0+.03,hy-.42,1.470,1.478,'led')
wb('x',ky1-.02,ky1-.66,XF,kx1-.018,0,H-.18,'gun'); xm=(XF+kx1)/2-.01   # tall units: hidden fridge and freezer behind lacquer doors
for (p,e) in((XF+.004,xm-.002),(xm+.002,kx1-.022)):
    for (s_,t) in((.10,.86),(.864,2.44),(2.444,H-.182)): wb('x',ky1-.66,ky1-.682,p,e,s_,t,'greige_l','z')
for s_ in(-1,1): x=xm+s_*.035; wb('x',ky1-.682,ky1-.700,x-.007,x+.007,.95,2.10,'brush')
mvase(kx0+1.30,ky1-.26,.90,.24,'bronzeb',(),.09); put('board',kx0+1.05,ky0+.27,.90,100,.62); mvase(kx0+.30,ky0+.24,.90,.20,'matw',('p_white','p_yellow'),.09); bowl(kx0+1.78,ky1-.30,.90,.13,'matw')
for i in range(6): a=i*2.4; lathe((kx0+1.78+.055*math.cos(a),ky1-.30+.055*math.sin(a),.955),[(0,-.033),(.028,-.02),(.035,0),(.028,.022),(0,.03)],('v_mustard','p_yellow','p_peach')[i%3],20)
for i in range(3): cyl((kx0+.80+.10*i,ky1-.14,.90),.036,.15+.035*(i%2),('matw','bronzeb','greige_l')[i],32)
barlight(18.9*q,20.7*q,H-.02,2.38,1.35)
# ---------- dining
GRP[0]='din'
R(13.17,23.17,17.33,8.17,N=None,S=None,E=None,W=None,dl=18.,**CR)
panels('x',17.33*q,-1,13.17*q,23.17*q,0,H); panels('x',8.17*q,1,13.17*q,16.85*q,0,H,n=1); FL('x',8.17*q,1,16.87*q,19.03*q); panels('x',8.17*q,1,19.05*q,23.17*q,0,H,n=1); panels('y',13.17*q,1,8.17*q,17.33*q,0,H,n=1); panels('y',23.17*q,-1,8.17*q,13.08*q,0,H,n=1)
box(23.17*q,13.08*q,H-.18,23.58*q,17.33*q,H+.02,'ceil'); wb('x',13.08*q+.001,13.08*q+.016,23.15*q,23.58*q+.0,0,H,'silk','z')
DX,DY=18.17*q,12.75*q
lathe((DX,DY,0),[(0,0),(.29,0),(.29,.012),(.24,.03),(.12,.24),(.085,.40),(.12,.56),(.24,.70),(.26,.715),(0,.715)],'bronzeb',96); lathe((DX,DY,0),[(0,.715),(.50,.715),(.535,.728),(.54,.742),(.532,.752),(0,.752)],'calb',120)
for k in range(4): a=45+90*k; chair(DX+.545*math.cos(math.radians(a)),DY+.545*math.sin(math.radians(a)),a-90,'v_forest')
lathe((DX,DY,.752),[(0,0),(.05,0),(.075,.04),(.08,.09),(.05,.15),(.032,.17),(.03,.17)],'matw',48); bouquet(DX,DY,.752+.24,.12,('p_white','p_blush'),30)
for k in range(4):
    a=math.radians(45+90*k); x,y=DX+.375*math.cos(a),DY+.375*math.sin(a); lathe((x,y,.752),[(0,.005),(.09,.005),(.118,.013),(.120,.011),(.09,0),(0,0)],'greige_l',56); lathe((x,y,.757),[(0,.004),(.06,.004),(.085,.012),(.087,.010),(.06,0),(0,0)],'matw',48); rbox((0,0,0),(.09,.045,.010),.004,'linen',Tm(x,y,.772,45+90*k)); lathe((x+.15*math.cos(a+1.45),y+.15*math.sin(a+1.45),.752),[(0,.004),(.03,.0),(.006,.008),(.005,.07),(.032,.10),(.036,.16),(.034,.16),(.028,.10),(0,.075)],'glassf',24)
halo(DX,DY,H-.02,[(.46,2.02,0,0,0,0),(.30,2.22,0,0,0,0)],40.)
frameart('x',17.33*q-.018,-1,16.6*q,1.05,1.30,1.05,'emerald','gun'); frameart('x',8.17*q+.036,1,17.95*q,1.10,.46,1.0,'moon','gun')
msconce('y',13.17*q+.016,1,12.45*q,1.75); msconce('y',23.17*q-.016,-1,12.3*q,1.75)
wb('x',17.4*q+.002,17.33*q-.014,23.15*q,23.58*q+.026,0,H,'walnutd','z')
for k in range(4): x=23.20*q+.036*k; wb('x',17.33*q,17.33*q-.034,x-.0165+.01,x+.0165+.01,0,H-.02,'walnut','z')
# ---------- bedrooms
BD=dict(N=None,S=None,E=None,W=None,dl=16.,floor='oakfloor',skirt=None,drop=.17,band=.42)
GRP[0]='bedB'
R(0,12.83,25.5,13.0,**BD); panels('x',25.5*q,-1,0,12.83*q,0,H); panels('x',13.0*q,1,0,12.83*q,0,H); panels('y',0,1,13*q,25.5*q,0,H); panels('y',12.83*q,-1,13*q,25.5*q,0,H,n=1)
mbed(.018,19.45*q,90,'v_sandy','v_cognac',cush=('v_cognac','v_cream')); rug(2.05,19.45*q,1.75,2.75,'rugt_'); mrobe('y',12.83*q-.018,-1,16.6*q,25.2*q,'gsg',seed=5); dress('y',.10,16.3*q,22.8*q,1.28,3.06,'drapeI',.36,side=1)
globes(1.95,19.45*q,H-.02,[(0,0,2.40,.10),(.20,.12,2.60,.075),(-.17,.14,2.66,.07),(.04,-.22,2.72,.06)],9.); frameart('x',13.0*q+.018,1,5.6*q,1.05,1.55,1.0,'dune','gun'); mpot(.27,13.85*q,0,.40,.16,'planter',.72)
GRP[0]='bedA'
R(0,12.83,12.5,0,**BD); panels('x',12.5*q,-1,0,12.83*q,0,H,n=1); panels('x',0,1,0,12.83*q,0,H); panels('y',0,1,0,12.5*q,0,H); panels('y',12.83*q,-1,0,12.5*q,0,H)
mbed(6.25*q,.018,180,'v_ink','v_ink',cush=('v_ink',)); rug(6.25*q,2.05,2.75,1.75,'rugn'); mrobe('x',12.5*q-.018,-1,.15*q,9.3*q,'sgs',seed=8,lac='greige_l'); dress('x',.10,2.1*q,10.2*q,1.28,3.06,'drapeK',.36,side=1); dress('y',.10,3.8*q,8.45*q,.02,3.06,'drapeK',.30,side=1)
halo(6.25*q,1.95,H-.02,[(.42,2.40,0,0,0,0),(.26,2.60,0,0,0,0)],34.); bigmirror('y',12.83*q-.018,-1,3.2*q,5.4*q,.16,2.45); frameart('y',12.83*q-.018,-1,7.0*q,1.05,.60,.85,'moon','gun')
GRP[0]='bedM'
R(23.5,36,12.5,0,**BD); panels('x',12.5*q,-1,23.5*q,36*q,0,H,n=1); panels('x',0,1,23.5*q,36*q,0,H); panels('y',23.5*q,1,0,12.5*q,0,H,n=2); FL('y',36*q,-1,0,12.5*q)
MX=30.0*q; mbed(MX,.018,180,'v_forest','v_sandy',3.05,cush=('v_forest','v_cream')); rug(MX,2.15,2.95,1.95,'rugs'); msettee(L(MX+.74,2.22,180),1.48,'v_cream'); mrobe('x',12.5*q-.018,-1,26.85*q,35.85*q,'gmsg',seed=11); dress('x',.10,26.3*q,33.7*q,1.28,3.06,'drapeK',.36,side=1)
halo(MX,1.95,H-.02,[(.52,2.34,6,0,0,0),(.35,2.55,-7,4,.04,0),(.21,2.74,6,-5,0,.03)],38.); bigmirror('y',23.5*q+.018,1,2.0*q,5.2*q,.16,2.62); ledv('y',36*q-.036,-1,6.3*q,0,H-.05); ledv('y',36*q-.036,-1,9.6*q,0,H-.05); frameart('y',36*q-.036,-1,7.95*q,1.05,.72,1.05,'dune','gun'); mpot(35.25*q,4.7*q,0,.42,.16,'planter',.70)
Ms=L(MX+.74,2.22,180); pillow(Ms,.34,-.20,.41,.40,.36,.14,'v_forest',-18,4); pillow(Ms,1.12,-.20,.41,.40,.36,.14,'v_sandy',-18,-4)
