import sys; from kit import *
q=.3048; f_=lambda *a:[round(v*q,4) for v in a]
GRP[0]='arch'; T2=6.5   # stairwell height
def W(ax,c,a,b,t=.25,z1=H+.02,z0=0,m='ivoryw'): wall(ax,c*q,a*q,b*q,z0,z1,t*q,m)
# ================= walls, straight from the printed sizes (feet) =================
EX=.33
W('y',-EX,-.66,38.83,EX); W('y',36+EX,-.66,26.0,EX); W('x',-EX,-.66,36.66,EX); W('x',38.17+EX,-.66,26.41,EX)
W('x',38.17+EX,26.41,40.86,EX,T2); W('y',40.2+EX,25.4,38.83,EX,T2); W('x',25.75,36.0,40.86,.33); W('y',36+EX,29.69,38.83,EX,T2)
W('x',12.75,0,13.33); W('x',12.79,23.0,36.0,.29); W('x',8.08,13.33,23.0); W('x',17.42,13.33,23.58); W('x',25.75,0,36.0)
W('x',33.255,0,7.58,.335); W('x',32.33,22.16,26.41)
W('y',13.08,0,25.5); W('y',18.17,0,7.83); W('y',23.25,0,12.5); W('y',23.375,17.17,25.5,.205); W('y',7.83,26,38.17); W('y',21.66,29.4,38.17,.5); W('y',26.66,26,29.69); W('y',26.66,29.69,38.17,.25,T2)
W('y',30.16,29.69,35.27,.25,T2); W('x',29.94,29.91,36,.25,T2); W('x',35.02,29.91,36,.25,T2); W('y',35.75,30.19,34.77,.25,T2)
# stairwell upper part over the landing edge
W('x',29.60,26.91,29.91,.09,T2,H-.02)
# ================= doors (hinges and swings as drawn) =================
maindoor('x',25.75*q,32.1*q,35.4*q,0,2.6,1,1,80)
door('y',26.66*q,26.15*q,28.95*q,0,hinge=1,sw=-1,opened=0)
door('x',25.75*q,23.72*q,26.28*q,0,hinge=0,sw=-1,opened=86)
door('x',32.33*q,23.6*q,26.1*q,0,hinge=1,sw=-1,opened=84)
gdoor('x',17.42*q,19.87*q,22.67*q,0,hinge=1,sw=-1,opened=86)
door('y',13.08*q,13.4*q,16.1*q,0,hinge=0,sw=1,opened=84)
door('y',13.08*q,8.7*q,11.5*q,0,hinge=1,sw=-1,opened=86)
door('y',23.25*q,8.7*q,11.5*q,0,hinge=1,sw=1,opened=86)
door('x',25.75*q,3.9*q,6.5*q,0,hinge=1,sw=-1,opened=84)
door('x',8.08*q,14.1*q,16.6*q,0,hinge=0,sw=-1,opened=86)
door('x',8.08*q,19.3*q,21.8*q,0,hinge=0,sw=-1,opened=86)
# ================= windows =================
WIN=[('x',38.5,1.4,6.5,.10,2.75,1.6),('x',38.5,9.0,20.95,.72,2.85,1.25),('x',38.5,23.1,24.95,1.55,2.65,1.),('x',33.255,1.4,3.05,1.65,2.65,1.),('y',-.33,27.6,30.9,2.18,2.85,1.),
 ('y',-.33,16.0,23.1,1.28,2.85,1.1),('y',-.33,3.5,8.75,.50,2.85,.85),('x',-.33,1.85,10.5,1.28,2.85,1.32),('x',-.33,14.3,16.6,1.65,2.65,1.),('x',-.33,19.8,21.8,1.65,2.65,1.),('x',-.33,26.0,34.0,1.28,2.85,1.22),('y',36.33,21.4,24.9,.50,2.85,1.1)]
for ax,c,a,b,z0,z1,mu in WIN:
    glazing(ax,c*q,a*q,b*q,z0,z1,mu); op(ax,c*q,a*q,b*q,z0,z1)
    s=1 if c>0 and c!=33.255 else -1
    if c!=33.255: wb(ax,c*q-s*.105,c*q-s*.145 if z0>1 else c*q-s*.16,a*q-.03,b*q+.03,z0-.03,z0,'cremaw')
glazing('y',40.53*q,27.0*q,37.4*q,.12,2.9,1.5); op('y',40.53*q,27.0*q,37.4*q,.12,2.9); op('y',36.33*q,35.36*q,38.12*q,0,3.22); op('y',36.33*q,35.36*q,38.12*q,3.45,6.0)
for ax,c,a,b in(('x',12.75,10.9,12.75),('x',12.79,23.6,25.4)):   # frosted light strips beside the bedroom doors
    op(ax,c*q,a*q,b*q,2.45,2.80); P=[(a*q,c*q,2.45),(b*q,c*q,2.45),(b*q,c*q,2.80),(a*q,c*q,2.80)]; quad(P,'fluted',((0,0),(.6,0),(.6,.3),(0,.3)))
    for d in(-1,1):
        for r in((a*q-.02,b*q+.02,2.43,2.45),(a*q-.02,b*q+.02,2.80,2.82),(a*q-.02,a*q,2.45,2.80),(b*q,b*q+.02,2.45,2.80)): wb(ax,c*q,c*q+d*.098,*r,'goldp')
# balcony slider: glass, half open
a,b=33.95*q,37.6*q; c=7.83*q; op('y',c,a,b,0,2.55); frame('y',c,a,b,0,2.55,'bronze',w=.05); m_=(a+b)/2
for (u,v,cc) in((m_,b-.03,c-.025),(m_-.04,b-.07,c+.03)):
    for r in((u,u+.045,.02,2.52),(v-.045,v,.02,2.52),(u,v,.02,.075),(u,v,2.46,2.52)): wb('y',cc-.018,cc+.018,*r,'bronze')
    quad([(cc,u,.05),(cc,v,.05),(cc,v,2.5),(cc,u,2.5)],'glassf')
box(c-.076,a,-.01,c+.076,b,.008,'nero')
op('x',29.94*q,31.25*q,34.65*q,0,2.30)
# floor in every doorway
for r in((13.33,8.33,23.0,17.17),(22.8,13.08,23.6,17.17),(12.83,13.3,13.33,16.2),(12.83,8.6,13.33,11.6),(23.0,8.6,23.5,11.6),(3.8,25.5,6.6,26),(23.6,25.5,26.4,26),(32,25.5,35.5,26),(23.5,32.08,26.2,32.58),(19.7,17.17,22.8,17.67),(14,7.83,16.7,8.33),(19.2,7.83,21.9,8.33),(21.1,26,22.2,29.4),(26.41,26,26.91,29.1)): box(r[0]*q,r[1]*q,-.021,r[2]*q,r[3]*q,.0004,'crema')
box(-.2,-.2,-.35,26.66*q,11.83,-.022,'conc'); box(26.66*q,-.2,-.35,11.17,29.7*q,-.022,'conc'); box(29.95*q,29.7*q,-.35,11.17,35.1*q,-.022,'conc'); 
box(-.2,-.2,H,11.17,29.69*q,H+.30,'ceil'); box(-.2,29.69*q,H,26.66*q,11.83,H+.30,'ceil'); box(26.4*q,29.5*q,T2,11.17,11.83,T2+.2,'ceil') if 0 else None
R=lambda x0,x1,y0,y1,**k: room(x0*q,x1*q,y0*q,y1*q,0,H,**k)
CR=dict(floor='crema',skirt='cremaw',drop=.20,band=.40)
P_='paint:ivoryw'
# ================= hall =================
GRP[0]='hall'
R(23.58,36,25.5,13.08,N='bois:ivoryw',S='marble:cremaw',E=P_,W=None,dl=20.,**CR)
y0,y1=17.17*q,25.5*q; X=23.58*q
line('y',X,1,y0,22.95*q,0,H,'marble:emperador',None); line('y',X,1,22.95*q,y1,0,H,P_,'cremaw')
for a,b in((17.2,18.15),(21.95,22.9)): line('y',X+.0,1,a*q,b*q,0,H-.22,'flute:walnut',None)
YT=20.05*q; tv('y',X+.02,1,YT,1.02,1.12); wb('y',X+.02,X+.36,18.2*q,21.9*q,.34,.56,'walnut','y'); wb('y',X+.02,X+.365,18.2*q,21.9*q,.56,.575,'cremaw'); wb('y',X+.05,X+.33,18.3*q,21.8*q,.327,.338,'led')
for y in(18.9,20.05,21.2): wb('y',X+.36,X+.366,y*q-.002,y*q+.002,.35,.55,'goldp')
dallah(X+.19,18.75*q,.575,.9,30); mabkhara(X+.19,21.35*q,.575,1.1); najdi('y',X+.022,1,18.25*q,21.85*q,2.62)
vasefl(X+.19,20.95*q,.575,'goldp',.16,('p_white','p_blush'),.075)
# L sofa on the south and east walls, console behind the east run
S0=13.08*q; ES=35.15*q
run(L(ES,S0+.05,180),ES-25.45*q,dep=.88,n=4,arml=False,armr=True,bh=.76)
run(L(ES,S0+.93,90),1.32,dep=.88,n=2,arml=False,armr=True,bh=.76) if 0 else run(L(ES-.0,20.1*q,-90),20.1*q-S0-.93+.02,dep=.88,n=2,arml=True,armr=False,bh=.76)
M=L(ES,S0+.05,180); cus(M,.42,-.34,'v_olive',rot=-30); cus(M,.75,-.36,'sadu',.40); cus(M,2.62,-.36,'v_olive',rot=14); cus(M,2.36,-.38,'v_burg',.38,rot=6); cus(M,1.6,-.38,'v_gold',.36)
M=L(ES,20.1*q,-90); cus(M,.34,-.36,'v_olive',rot=-10); cus(M,.62,-.38,'sadu',.38)
wb('y',ES+.02,36*q-.012,13.3*q,20.4*q,.0,.80,'walnut','z'); wb('y',ES+.005,36*q-.012,13.2*q,20.45*q,.80,.83,'cremaw'); vasefl((ES+36*q)/2,19.7*q,.83,'goldp',.24,('p_white','p_blush'),.11); lamp((ES+36*q)/2,13.9*q,.83,.5,'goldp',14.); dates((ES+36*q)/2,17.6*q,.83,.10); mabkhara((ES+36*q)/2,16.3*q,.83)
rugt(29.6*q,17.75*q,2.75,2.15,'rug_hall'); drum(29.9*q,17.55*q,0,.42,.38,'calawall'); coffeeset(29.9*q,17.55*q,.38,.22,200); bouquet(29.9*q+.23,17.55*q+.20,.44,.085,('p_white','p_blush'),16)
potpalm(35.2*q,21.0*q+.05,0,.40,.17,'gold',.72,'fern')
# big arched mirrors over the sofa
for i,(w,h) in enumerate(((.92,1.55),(1.10,1.85),(.92,1.55))): archmirror('x',S0+.024,1,30.3*q+(i-1)*1.13,.93,w,h)
small_chandelier(29.8*q,18.9*q,H-.02,2.02,.62,3)
# north wall between the two doors: lit star screens and a slim console with flowers
Yn=25.5*q
lattice('x',Yn-.008,27.35*q,30.95*q,1.02,2.62,.55,'jali',2,.014,-1,'walnut',.05,'niche'); console('x',Yn-.006,-1,29.15*q,1.25,0,'nero') if 0 else None
wb('x',Yn-.01,Yn-.30,27.3*q,31.0*q,.78,.82,'nero'); wb('x',Yn-.01,Yn-.28,27.5*q,30.8*q,.74,.78,'walnut')
for x in(27.7,30.6): wb('x',Yn-.03,Yn-.27,x*q-.012,x*q+.012,0,.74,'goldp')
urn(29.15*q,Yn-.16,.82,.26,'goldp',('p_white','p_blush','p_peach'),.17); mabkhara(27.75*q,Yn-.15,.82,1.1); dallah(30.5*q,Yn-.15,.82,1.,200)
dress('y',36*q-.13,21.75*q,24.6*q,.02,3.02,'drapeG',.30,side=-1)
sconce('x',S0+.024,1,24.95*q,1.9); 
# ================= living room (majlis) =================
GRP[0]='living'
R(8.08,21.16,38.17,26,N=P_,S='bois:ivoryw',E=None,W=None,dl=20.,**CR)
XW,XE_=8.08*q,21.16*q; line('y',XW,1,26*q,38.17*q,0,H,'paint:travert','walnut')
for a,b in((26.6,29.6),(30.2,33.2)): lattice('y',XW+.006,a*q,b*q,.45,2.75,.72,'jaliw',2,.006,1,'walnut',.045,'niche')
line('y',XE_,-1,29.42*q,38.17*q,0,H,'marble:cremaw',None)
for a,b in((29.5,30.9),(36.6,38.1)): line('y',XE_,-1,a*q,b*q,0,H-.22,'flute:walnut',None)
YC=33.75*q; wb('y',XE_-.022,XE_-.05,31.0*q,36.5*q,.70,2.50,'emperador'); wb('y',XE_-.03,XE_-.036,30.96*q,36.54*q,.68,2.52,'ledsoft'); tv('y',XE_-.045,-1,YC,1.05,1.35); wb('y',XE_-.02,XE_-.36,30.2*q,37.3*q,.30,.52,'walnut','y'); wb('y',XE_-.02,XE_-.365,30.2*q,37.3*q,.52,.535,'cremaw'); wb('y',XE_-.05,XE_-.33,30.3*q,37.2*q,.287,.298,'led')
vasefl(XE_-.19,30.9*q,.535,'goldp',.22,('p_white','p_peach'),.10); mabkhara(XE_-.19,36.7*q,.535,1.1); potpalm(XE_-.24,29.55*q,0,.40,.14,'gold',.55,'fern')
SX=10.55*q; NY=38.17*q-.12
run(L(19.35*q,NY,0) if 0 else L(SX,NY,0),18.95*q-SX,dep=.88,n=3,arml=False,armr=True,bh=.72)
run(L(SX,29.3*q,90),NY-.88-29.3*q+.02,dep=.88,n=2,arml=True,armr=False,bh=.72)
M=L(SX,NY,0); cus(M,.40,-.36,'v_burg',rot=26); cus(M,.74,-.38,'v_olive',rot=8); cus(M,1.42,-.38,'sadu',.38); cus(M,2.16,-.36,'v_olive',rot=-8); cus(M,1.88,-.40,'v_gold',.36)
M=L(SX,29.3*q,90); cus(M,.40,-.36,'v_olive',rot=8); cus(M,.70,-.40,'sadu',.36)
wb('y',SX-.02,SX-.19,29.35*q,33.5*q,0,.74,'walnut','z'); wb('y',SX-.012,SX-.20,29.3*q,33.55*q,.74,.765,'nero'); najdi('y',SX-.19,-1,29.5*q,33.4*q,.60); lamp(SX-.10,29.9*q,.765,.40,'goldp',12.); vasefl(SX-.10,32.9*q,.765,'ceramic',.18,('p_white',),.09)
rugt(15.6*q,31.6*q,2.75,2.15,'rug_living'); drum(15.5*q,31.9*q,0,.46,.36,'calawall'); coffeeset(15.5*q-.10,31.9*q-.06,.36,.21,120); vasefl(15.5*q+.24,31.9*q+.16,.36,'goldp',.12,('p_white','p_rose'),.07)
put('side',11.3*q,28.6*q,0,0,.0001); drum(11.45*q,28.55*q-.02,0,.19,.46,'nero'); lamp(11.45*q,28.55*q-.02,.46,.46,'goldp',14.)
small_chandelier(15.3*q,31.7*q,H-.02,2.05,.58,3)
dress('x',38.17*q-.07,9.4*q,20.6*q,.02,3.04,'drapeS',.34,side=-1)
frameart('x',26*q+.03,1,12.4*q,1.25,1.2,.95,'dune') if 0 else frameart('x',26*q+.03,1,17.4*q,1.15,1.35,1.05,'dune'); frameart('x',26*q+.03,1,11.6*q,1.15,.85,1.05,'emerald')
# passage
GRP[0]='pass'
R(21.16,26.41,32.08,26,N=P_,S=None,E=P_,W=None,ceil='flat',down=1.5,dl=9.,floor='crema',skirt='cremaw'); line('x',26*q,1,21.16*q,26.41*q,0,H,P_,'cremaw')
line('y',22.16*q,1,29.4*q,32.08*q,0,H,'marble:emperador',None); line('x',29.4*q,-1,21.16*q,22.16*q,0,H,'tex:walnut',None); archmirror('y',22.16*q+.024,1,30.75*q,.55,.62,1.95)
sconce('y',26.41*q-.006,-1,30.6*q,1.9)
# powder room
GRP[0]='wet'
R(22.16,26.41,38.17,32.58,N='marble:verde',S='marble:cremaw',E='marble:cremaw',W='marble:cremaw',floor='greige',skirt=None,ceil='flat',down=1.1,dl=10.); vanity(22.18*q,34.35*q,90,0,.62,top='nero'); wc(25.95*q-.0,36.65*q,-90,0) if 0 else wc(26.39*q,36.75*q,-90,0)
# left bathroom
R(0,7.58,32.92,26,N='marble:cremaw',S='marble:cremaw',E='marble:cremaw',W='marble:cremaw',floor='greige',skirt=None,ceil='flat',down=1.1,dl=13.)
vanity(.024,30.35*q,90,0,.95); wc(.024,27.45*q,90,0)
def glassbox(x0,x1,y0,y1,sides,rain=(0,0)):
    """shower with clear glass, brass trims and a rain head; sides: (axis,c,a,b,door gap)"""
    for ax,c,a,b,gap in sides:
        e=b-gap; P=[(a,c,.03),(e,c,.03),(e,c,2.15),(a,c,2.15)] if ax=='x' else [(c,a,.03),(c,e,.03),(c,e,2.15),(c,a,2.15)]; quad(P,'glassf'); wb(ax,c-.012,c+.012,a,b,2.15,2.175,'goldp'); wb(ax,c-.025,c+.025,a,b,0,.03,'nero'); wb(ax,c-.008,c+.008,e-.008,e+.008,.03,2.15,'goldp')
        if gap: wb(ax,c-.05,c-.035,e-.09,e-.078,.9,1.3,'goldp')
    x,y=rain; cyl((x,y,2.28),.15,.014,'goldp',40); tube([(x,y,2.29),(x,y,H)],.011,'goldp',10); wb('x',y0+.0,y1,x0,x1,.0,.012,'nero')
glassbox(4.75*q,7.5*q,29.9*q,32.85*q,(('x',29.9*q,4.75*q,7.5*q,.42),('y',4.75*q,29.9*q,32.85*q,0)),(6.2*q,31.5*q))
line('y',7.58*q-.022,-1,29.9*q,32.9*q,0,H-.03,'tex:verde',None); cyl((0,0,0),.05,.02,'goldp',24,M=Matrix.Translation((7.58*q-.04,31.4*q,1.1))@Matrix.Rotation(-math.pi/2,4,'Y')); put('fern',.0,0,-9,0,.001)
# bathroom between bedroom and dressing
R(13.33,17.91,7.83,0,N='marble:cremaw',S='marble:emperador',E='marble:cremaw',W='marble:cremaw',floor='greige',skirt=None,ceil='flat',down=1.1,dl=13.)
vanity(17.89*q,6.35*q,-90,0,.72); wc(17.89*q,2.35*q,-90,0); glassbox(13.37*q,15.35*q,.03,3.75*q,(('y',15.35*q,.03,3.75*q,.46),('x',3.75*q,13.37*q,15.35*q,0)),(14.35*q,1.6*q))
# dressing
R(18.42,23.0,7.83,0,N=P_,S=P_,E=P_,W='bois:ivoryw',floor='crema',skirt='cremaw',ceil='flat',down=1.1,dl=12.)
wardrobe('y',23.0*q-.01,-1,.35*q,7.55*q,0,2.7,.42,seed=3); mirrorpanel('y',18.42*q+.008,1,1.6*q,3.6*q,.25,2.25); rugt(20.0*q,2.0*q,.82,1.05,'rug_master'); rbox((20.0*q,1.75*q,.24),(.42,.42,.36),.06,'v_blue'); lathe((20.0*q,1.75*q,0),[(.17,0),(.17,.06)],'goldp',40); 
frameart('y',18.42*q+.02,1,5.9*q,1.2,.5,.8,'dune'); small_chandelier(20.5*q,4.4*q,H-.02,2.62,.20,2)
# balcony
GRP[0]='balc'
R(0,7.58,38.17,33.59,N='paint:sandl',S='paint:travert',E='paint:sandl',W='paint:sandl',floor='greige',skirt=None,ceil='flat',down=1.3,dl=10.); put('lounge',.62,35.0*q,0,125,1.,{'abric':'v_cream','heen':'v_cream'}) ; rugt(.85,35.55*q,1.2,.95,'rug_bgreen'); potpalm(.32,37.35*q,0,.44,.19,'gold',.95); drum(1.28,34.55*q,0,.17,.42,'nero'); dallah(1.28,34.55*q,.42,.75,60); finjan(1.36,34.55*q+.07,.42); lattice('y',.004,34.0*q,37.6*q,.3,2.7,.5,'jaliw',2,.006,1,'walnut',.045,'niche')
# ================= kitchen =================
GRP[0]='kit'
R(13.33,23.17,25.5,17.67,N='marble:calawall',S=P_,E=P_,W='marble:calawall',dl=20.,**CR)
kx0,kx1,ky0,ky1=13.33*q,23.17*q,17.67*q,25.5*q; XF=20.75*q
cab('y',kx0+.004,1,ky0+.004,ky1-.004,.10,.86,.58,'walnut'); cab('x',ky1-.004,-1,kx0+.6,XF,.10,.86,.58,'walnut'); cab('x',ky0+.004,1,kx0+.6,19.55*q,.10,.86,.50,'walnut')
for r in((kx0,ky0,kx0+.53,ky1),(kx0,ky1-.53,XF,ky1),(kx0,ky0,19.5*q,ky0+.45)): box(r[0],r[1],0,r[2],r[3],.10,'black')
for r in((kx0,ky0,kx0+.61,ky1),(kx0+.61,ky1-.61,XF,ky1),(kx0+.61,ky0,19.6*q,ky0+.53)): box(r[0],r[1],.86,r[2],r[3],.90,'nero')
# sink then hob on the west counter, as drawn
sy=20.45*q; box(kx0+.12,sy-.24,.902,kx0+.50,sy+.24,.905,'steel'); box(kx0+.145,sy-.215,.9055,kx0+.475,sy+.215,.906,'charcoal'); tube([(kx0+.07,sy,.90),(kx0+.07,sy,1.24),(kx0+.12,sy,1.30),(kx0+.26,sy,1.30),(kx0+.27,sy,1.22)],.013,'goldp',12)
hy=22.15*q; box(kx0+.07,hy-.29,.902,kx0+.55,hy+.29,.909,'black')
for dx in(.19,.42):
    for dy in(-.15,.15): lathe((kx0+dx,hy+dy,.909),[(.075,0),(.078,.001),(.070,.001)],'steel',30); lathe((kx0+dx,hy+dy,.909),[(0,.02),(.03,.02),(.035,0)],'goldp',20)
put('pots',kx0+.30,hy,.915,90,.75) ; wb('y',kx0+.02,kx0+.40,hy-.36,hy+.36,1.72,H-.2,'goldp') if 0 else None
wb('y',kx0+.02,kx0+.44,hy-.38,hy+.38,1.74,1.84,'gold'); wb('y',kx0+.02,kx0+.28,hy-.22,hy+.22,1.84,H-.02,'gold'); wb('y',kx0+.05,kx0+.41,hy-.30,hy+.30,1.735,1.74,'led')
def gcab(ax,c,d,a,b,z0,z1,n):   # lit glass wall cabinets
    dep=.33; w=(b-a)/n; wb(ax,c,c+d*.015,a,b,z0,z1,'walnutd'); 
    for z in(z0,z0+(z1-z0)*.5,z1-.02): wb(ax,c,c+d*(dep-.02),a,b,z,z+.018,'walnut')
    for i in range(n+1): x=min(max(a+w*i,a+.009),b-.009); wb(ax,c,c+d*(dep-.02),x-.009,x+.009,z0,z1,'walnut','z')
    r=random.Random(int(a*100))
    for i in range(n):
        p,e=a+w*i,a+w*(i+1); P=[(p,c+d*dep,z0),(e,c+d*dep,z0),(e,c+d*dep,z1),(p,c+d*dep,z1)] if ax=='x' else [(c+d*dep,p,z0),(c+d*dep,e,z0),(c+d*dep,e,z1),(c+d*dep,p,z1)]; quad(P,'glassf')
        for rr in((p+.002,p+.022,z0,z1),(e-.022,e-.002,z0,z1),(p,e,z0,z0+.02),(p,e,z1-.02,z1)): wb(ax,c+d*(dep-.008),c+d*(dep+.010),*rr,'goldp')
        for zz in(z0+.018,z0+(z1-z0)*.5+.018):
            for k in range(2): 
                x=p+(e-p)*(.3+.4*k); u,v=(x,c+d*.16) if ax=='x' else (c+d*.16,x)
                if r.random()<.5: lathe((u,v,zz),[(0,0),(.055,0),(.07,.10),(.066,.10),(.05,.01)],r.choice(('ceramic','ceramic','goldp')),24)
                else: 
                    for s_ in range(4): lathe((u,v,zz+.018*s_),[(0,.004),(.05,.004),(.08,.018),(.082,.018),(.052,0)],'ceramic',24)
        wb(ax,c+d*.02,c+d*.03,p+.03,e-.03,z1-.032,z1-.024,'led')
gcab('y',kx0+.022,1,ky0+.03,hy-.42,1.50,2.55,3); gcab('x',ky1-.022,-1,kx0+.40,XF-.03,1.50,2.55,4)
cab('y',kx0+.004,1,ky0+.004,hy-.42,2.56,3.08,.35,'walnut',3); cab('x',ky1-.004,-1,kx0+.38,XF,2.56,3.08,.35,'walnut',4); wb('x',ky1-.03,ky1-.33,kx0+.42,XF-.05,1.488,1.497,'led'); wb('y',kx0+.03,kx0+.33,ky0+.05,hy-.45,1.488,1.497,'led')
wb('x',ky1-.01,ky1-.70,XF,kx1-.005,0,2.55,'charcoal'); wb('x',ky1-.70,ky1-.715,XF+.012,(XF+kx1)/2-.003,.04,2.53,'steel','z'); wb('x',ky1-.70,ky1-.715,(XF+kx1)/2+.003,kx1-.015,.04,2.53,'steel','z')
for s_ in(-1,1): x=(XF+kx1)/2+s_*.04; tube([(x,ky1-.715,.75),(x,ky1-.755,.75),(x,ky1-.755,1.85),(x,ky1-.715,1.85)],.010,'goldp',10)
cab('x',ky1-.004,-1,XF,kx1-.005,2.56,3.08,.66,'walnut',2)
put('kettle',kx0+1.25,ky1-.28,.90,150,.85); put('board',kx0+1.05,ky0+.27,.90,100,.65); vasefl(kx0+.30,ky0+.22,.90,'ceramic',.20,('p_white','p_yellow'),.09); dates(kx0+1.72,ky1-.30,.90,.10); lathe((kx0+.75,ky1-.30,.90),[(0,.01),(.10,.015),(.14,.07),(.145,.07),(.11,0),(0,0)],'goldp',36)
for i in range(6): a=i*2.4; lathe((kx0+.75+.06*math.cos(a),ky1-.30+.06*math.sin(a),.95),[(0,-.033),(.028,-.02),(.035,0),(.028,.022),(0,.03)],('v_gold','p_yellow','p_peach')[i%3],16)
small_chandelier(18.9*q,20.9*q,H-.02,2.50,.30,2)
# ================= dining, in the central lobby =================
GRP[0]='din'
R(13.33,23.0,17.17,8.33,N='bois:ivoryw',S='bois:ivoryw',E=None,W='bois:ivoryw',dl=18.,**CR); line('y',23.0*q,-1,8.33*q,13.08*q,0,H,'bois:ivoryw','cremaw')
box(23.0*q,13.08*q,H-.20,23.58*q,17.17*q,H+.02,'ceil'); 
line('y',23.58*q,1,8.33*q,8.34*q,0,.01,P_,None)
DX,DY=18.2*q,12.75*q
for r_,m_ in((.98,'emperador'),(.955,'crema'),(.90,'verde'),(.885,'crema')): lathe((DX,DY,0),[(0,.0012+(.98-r_)*.004),(r_,.0012+(.98-r_)*.004)],m_,96)
CX0,CX1,CY=14.75*q,19.5*q,17.17*q-.008; CM=(CX0+CX1)/2; wb('x',CY,CY-.47,CX0,CX1,.725,.76,'calawall'); wb('x',CY,CY-.476,CX0-.004,CX1+.004,.712,.725,'goldp'); wb('x',CY,CY-.44,CX0+.02,CX1-.02,.655,.712,'walnut'); wb('x',CY-.05,CY-.40,CX0+.05,CX1-.05,.648,.655,'led')
for x in(CX0+.03,CX1-.09):
    wb('x',CY,CY-.40,x,x+.06,0,.655,'walnut','z')
    for k in range(6): wb('x',CY-.03-.062*k,CY-.075-.062*k,x-.008,x+.068,.02,.65,'walnutd','z')
for k in range(3):
    x=CX0+.31+(CX1-CX0-.62)*k/2; y=CY-.33; rbox((x,y,.43),(.37,.37,.11),.05,'v_olive' if k%2 else 'v_cream',puff=.012); lathe((x,y,0),[(.0,.0),(.15,0),(.155,.02),(.13,.035),(.05,.20),(.05,.24),(.13,.365),(.165,.38)],'goldp',40)
    y=CY-.31; lathe((x,y,.76),[(0,.006),(.085,.006),(.115,.016),(.117,.013),(.085,0),(0,0)],'ceramic',40); lathe((x,y,.76),[(.1162,.0155),(.118,.0145)],'goldp',40); rbox((x,y,.783),(.085,.045,.010),.004,'sadu'); lathe((x+.135,y+.10,.76),[(0,.004),(.03,.0),(.006,.008),(.005,.07),(.032,.10),(.036,.16),(.034,.16),(.028,.10),(0,.075)],'glassf',24)
urn(CM+.24,CY-.13,.76,.17,'goldp',('p_white','p_blush','p_peach'),.10); dates(CM-.24,CY-.13,.76,.075); sconce('x',CY,-1,CX0-.02,1.75); sconce('x',CY,-1,CX1+.02,1.75)
small_chandelier(DX,DY,H-.02,2.36,.44,3)
frameart('x',8.33*q+.03,1,17.95*q,1.2,.52,1.0,'dune') ; frameart('x',17.17*q-.03,-1,CM,1.12,1.25,.80,'emerald')
for x in(13.75,22.45): sconce('x',8.33*q+.008,1,x*q,1.9)
sconce('y',13.33*q+.008,1,12.45*q,1.9); sconce('y',23.0*q-.008,-1,12.3*q,1.9)
wb('x',17.17*q+.002,17.17*q-.014,22.98*q,23.58*q+.026,0,H,'walnutd','z')
for k in range(4): x=23.05*q+.045*k; wb('x',17.17*q,17.17*q-.034,x-.0165+.01,x+.0165+.01,0,H-.02,'walnut','z')
# ================= bedrooms =================
GRP[0]='bedB'
R(0,12.83,25.5,13.0,N='bois:ivoryw',S='bois:ivoryw',E=P_,W=P_,dl=16.,**CR)
M=lowbed(.02,19.45*q,90,'v_olive','v_olive'); rugt(1.75,19.45*q,2.6,2.75,'rug_bgreen',0,0) if 0 else rugt(1.95,19.45*q,2.75,2.05,'rug_bgreen',0,90)
settee(L(2.17,19.45*q-.72,90),1.44,'v_cream'); closedrobe('y',12.83*q-.006,-1,16.6*q,24.9*q); dress('y',.09,16.3*q,22.8*q,1.02,3.04,'drapeG',.34,side=1); small_chandelier(1.9,19.45*q,H-.02,2.35,.42,2)
frameart('x',13.0*q+.03,1,5.0*q,1.25,1.3,.95,'emerald'); potpalm(.30,13.95*q,0,.40,.17,'gold',.80,'fern'); cus(L(2.17,19.45*q-.72,90),.32,-.20,'v_burg',.34,.42); cus(L(2.17,19.45*q-.72,90),1.12,-.20,'sadu',.34,.42)
frameart('x',25.5*q-.03,-1,9.4*q,1.3,.75,1.0,'dune')
GRP[0]='bedA'
R(0,12.83,12.5,0,N='bois:ivoryw',S=P_,E='bois:ivoryw',W=P_,dl=16.,**CR)
M=lowbed(6.25*q,.02,180,'v_blue','v_blue'); rugt(6.25*q,1.95,2.75,2.05,'rug_blue'); settee(L(6.25*q+.72,2.17,180),1.44,'v_cream'); closedrobe('x',12.5*q-.006,-1,.1*q,9.3*q); dress('x',.09,2.1*q,10.2*q,1.02,3.04,'drapeB',.34,side=1); dress('y',.09,3.8*q,8.45*q,.02,3.04,'drapeB',.26,side=1); small_chandelier(6.25*q,1.95,H-.02,2.35,.42,2)
potpalm(.36,1.0*q+.05,0,.42,.18,'gold',.80,'fern'); Ms=L(6.25*q+.72,2.17,180); cus(Ms,.32,-.20,'v_blue',.34,.42); cus(Ms,1.12,-.20,'sadu',.34,.42); mirrorpanel('y',12.83*q-.012,-1,4.6*q,6.7*q,.25,2.35)
GRP[0]='bedM'
R(23.5,36,12.5,0,N='bois:ivoryw',S=P_,E='bois:ivoryw',W='bois:ivoryw',dl=16.,**CR)
MX=30.0*q; M=lowbed(MX,.02,180,'v_olive','v_burg',2.85); rugt(MX,1.95,2.85,2.10,'rug_master'); settee(L(MX+.74,2.17,180),1.48,'v_olive'); closedrobe('x',12.5*q-.006,-1,26.9*q,35.9*q); dress('x',.09,26.3*q,33.7*q,1.02,3.04,'drapeS',.34,side=1); small_chandelier(MX,1.95,H-.02,2.30,.48,3)
mirrorpanel('y',23.5*q+.012,1,2.4*q,5.4*q,.20,2.45); Ms=L(MX+.74,2.17,180); cus(Ms,.32,-.20,'v_gold',.34,.42); cus(Ms,1.16,-.20,'sadu',.34,.42); lattice('y',36*q-.03,6.2*q,10.2*q,.75,2.65,.5,'jali',2,.012,-1,'walnut',.05,'niche'); potpalm(35.2*q,4.9*q,0,.42,.18,'gold',.80,'fern')
# ================= landing, stairs and lift =================
GRP[0]='land'
box(26.91*q,26*q,-.02,36.66*q,29.69*q,.001,'crema','x'); box(26.66*q,26*q,H-.02,36.66*q,29.6*q,H+.05,'ceil')
line('x',26*q,1,26.91*q,36.66*q,0,H,'tex:travert','cremaw'); line('y',26.91*q,1,26*q,29.69*q,0,H,'tex:travert','cremaw'); line('x',29.69*q,-1,29.91*q,36.66*q,0,H,'marble:cremaw',None)
for x in(27.9,29.8,31.7,33.6,35.5): downlight(x*q,27.85*q,H-.02,20.,day=.5)
line('y',26.91*q,1,29.69*q,38.17*q,0,T2,'tex:travert',None); line('x',38.17*q,-1,26.91*q,36*q,0,T2,'tex:travert',None); line('y',29.91*q,-1,29.69*q,35.27*q,0,T2,'tex:travert',None); line('x',35.27*q,1,29.91*q,36*q,0,T2,'tex:travert',None); line('y',36*q,-1,35.27*q,38.17*q,0,T2,'tex:travert',None)
RI=.203; X0,X1,Y0=26.91*q+.02,29.91*q-.02,29.69*q; TR=(35.27-29.69)*q/7
def step(poly,i,dz=0.):
    z=RI*(i+1)+dz; v=[(x,y,0 if i<7 and not dz else z-.40) for x,y in poly]+[(x,y,z-.03) for x,y in poly]; n=len(poly); add('crema',v,[tuple(range(n))[::-1]]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],None); v=[(x,y,z-.03) for x,y in poly]+[(x,y,z) for x,y in poly]; add('cremaw',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],None)
for i in range(7): y=Y0+TR*i; step([(X0,y-.02),(X1,y-.02),(X1,y+TR),(X0,y+TR)],i); box(X0+.05,y-.004,RI*i+.135,X1-.05,y-.001,RI*i+.147,'led')
XC,YC_=29.91*q,35.27*q; YT_=38.17*q-.02
step([(X0,YC_-.02),(X1,YC_-.02),(X1,YC_),(X0,YT_)],7); step([(X0,YT_),(X1,YC_),(X1,YT_)],8); TX_=(36-29.91)*q/7
for i in range(7): x=XC+TX_*i; step([(x-.02,YC_+.02),(x+TX_,YC_+.02),(x+TX_,YT_),(x-.02,YT_)],9+i); box(x-.004,YC_+.07,RI*(9+i)+.135,x-.001,YT_-.05,RI*(9+i)+.147,'led')
tube([(X0+.05,Y0+.05,RI+.88),(X0+.05,YC_,RI*8+.90)],.018,'goldp',12); tube([(XC,YT_-.05,RI*9+.92),(36*q-.1,YT_-.05,RI*16+.90)],.018,'goldp',12)
for k in range(4): t=k/3; z=RI*7*t+RI+.88; tube([(X0-.01,Y0+.05+(YC_-Y0-.05)*t,z-.05),(X0+.05,Y0+.05+(YC_-Y0-.05)*t,z-.01)],.008,'goldp',8)
lattice('x',38.17*q-.02,27.4*q,29.6*q,2.6,5.6,.45,'jali',2,.012,-1,'walnut',.05,'niche')
for i in range(3): downlight((28.4+3.*i)*q,(36.7 if i else 32.5)*q,T2-.02,34.,day=.6)
light('POINT',(28.4*q,33*q,4.2),60.,.3,day=.6); light('POINT',(32.5*q,36.7*q,5.2),50.,.3,day=.6)
box(26.4*q,29.5*q,T2-.02,40.9*q,11.83,T2+.2,'ceil'); wb('x',29.69*q-.012,29.69*q-.001,35.98*q,36.66*q+.03,H-.001,H,'ceil')
for i in range(7): x=XC+TX_*i; step([(x-.02,YC_+.02),(x+TX_,YC_+.02),(x+TX_,YT_),(x-.02,YT_)],9+i,-3.451); box(x-.004,YC_+.07,RI*(9+i)+.135-3.451,x-.001,YT_-.05,RI*(9+i)+.147-3.451,'led')
step([(X0,YC_-.02),(X1,YC_-.02),(X1,YC_),(X0,YT_)],7,-3.451); step([(X0,YT_),(X1,YC_),(X1,YT_)],8,-3.451)
W('x',38.17+EX,26.41,36.66,EX,0,-3.6); W('x',35.02,29.91,36,.25,0,-3.6); W('y',26.66,29.69,38.83,.25,0,-3.6)
line('x',38.17*q,-1,26.91*q,36*q,-3.5,0,'tex:travert',None); line('x',35.27*q,1,29.91*q,36*q,-3.5,0,'tex:travert',None); line('y',26.91*q,1,33*q,38.17*q,-3.5,0,'tex:travert',None)
tube([(XC,YC_+.07,RI*9+.92-3.451),(36*q-.05,YC_+.07,RI*16+.92-3.451)],.018,'goldp',12); light('POINT',(31*q,36.7*q,-.1),24.,.2,day=.8); light('POINT',(34.6*q,36.7*q,.9),14.,.15,day=.8)
box(36.66*q,26*q,-.02,40.2*q,38.17*q,.001,'crema','y'); box(36*q,35.27*q,-.02,36.66*q,38.17*q,.001,'crema','y'); box(36.66*q,26*q,H-.02,40.3*q,38.2*q,H+.14,'ceil'); box(36*q,35.2*q,3.43,40.2*q,38.17*q,3.45,'crema')
line('y',36.66*q,1,29.69*q,38.17*q,0,H,'marble:cremaw','cremaw'); line('y',36.66*q,1,29.69*q,38.17*q,3.45,T2,'tex:travert',None); line('x',38.17*q,-1,36.66*q,40.2*q,0,T2,'tex:travert',None); line('x',26*q,1,36.66*q,40.2*q,0,H,'tex:travert','cremaw'); line('y',40.2*q,-1,26*q,38.17*q,0,T2,'tex:travert',None);
for r_ in((35.30,35.36),(38.12,38.17)): wb('y',36.66*q+.022,36.66*q+.034,r_[0]*q,r_[1]*q,0,3.22,'goldp')
for y in(28,31,34,37): downlight(38.4*q,y*q,H-.02,20.,day=.5)
light('POINT',(38.2*q,36.7*q,5.2),40.,.3,day=.7); sconce('y',36.66*q+.022,1,33.2*q,1.95); potpalm(39.45*q,26.85*q,0,.46,.19,'gold',.80,'fern')
# lift: brass frame, glass doors to the landing, walnut cab with mirror
GRP[0]='lift'
lx0,lx1,ly0,ly1=30.41*q,35.5*q,30.19*q,34.77*q; a,b=31.25*q,34.65*q
for r in((a-.10,a,0,2.40),(b,b+.10,0,2.40),(a,b,2.30,2.40)): wb('x',29.69*q-.05,30.19*q,*r,'goldp')
for (u,v) in((a+.01,(a+b)/2-.002),((a+b)/2+.002,b-.01)):
    quad([(u,29.80*q,.02),(v,29.80*q,.02),(v,29.80*q,2.29),(u,29.80*q,2.29)],'glassf')
    for r in((u,u+.03,.01,2.30),(v-.03,v,.01,2.30),(u,v,.01,.08),(u,v,2.24,2.30)): wb('x',29.80*q-.015,29.80*q+.015,*r,'goldp')
box(lx0,ly0,-.02,lx1,ly1,.004,'nero'); box(lx0,ly0,2.45,lx1,ly1,2.6,'ceil'); wb('x',ly1,ly1-.02,lx0,lx1,0,2.45,'emperador'); wb('x',ly1-.02,ly1-.03,lx0+.25,lx1-.25,.95,2.2,'mirror'); wb('y',lx1,lx1-.02,ly0,ly1,0,2.45,'walnut','z'); wb('y',lx0,lx0+.02,ly0,ly1,0,2.45,'walnut','z')
quad([(lx0+.05,ly0+.15,.1),(lx0+.05,ly1-.15,.1),(lx0+.05,ly1-.15,2.2),(lx0+.05,ly0+.15,2.2)],'glassf'); tube([(lx0+.2,ly1-.08,.95),(lx1-.2,ly1-.08,.95)],.014,'goldp',10); wb('x',(ly0+ly1)/2-.25,(ly0+ly1)/2+.25,lx0+.3,lx1-.3,2.44,2.449,'led'); light('AREA',((lx0+lx1)/2,(ly0+ly1)/2,2.42),30.,.9,.5,day=.8)
wb('x',29.69*q-.03,29.69*q-.045,b+.16,b+.24,1.05,1.28,'goldp'); cyl((0,0,0),.012,.004,'led',16,M=Matrix.Translation((b+.20,29.69*q-.045,1.16))@Matrix.Rotation(math.pi/2,4,'X'))
frameart('x',26*q+.02,1,29.6*q,1.15,1.05,1.05,'dune')
sconce('x',26*q+.018,1,31.35*q,1.95); 
exec(open('outside.py').read())
for k_ in ('Cube','Light','Camera'):
    if k_ in D.objects: D.objects.remove(D.objects[k_])
build_walls(); flush()
for (g_,loc,base,sw,op_) in LEAF:
    for o in col(g_).objects: o.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(math.radians(base+sw*op_),4,'Z'); o['leaf']=[*loc,base,sw,op_]
print('lights',len(LIGHTS),'objects',len(D.objects))
for e,st in EM: e.label=f'EM{st}'
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/villa/house.blend',compress=False); print('SAVED')
