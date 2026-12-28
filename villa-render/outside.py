# ================= outside: sand villa, garden, palms, neighbours =================
GRP[0]='out'; GZ=-.16; emit('nearwin',(1.,.72,.42),.9); o0=-.66*q; ox1=36.66*q; oy1=38.83*q
def clad(ax,c,d,a,b,z0,z1,m='sandw'): line(ax,c,d,a,b,z0,z1,'tex:'+m,None)
PH=4.15
for (ax,c,d,a,b,z) in(('x',o0,-1,o0,ox1,PH),('y',o0,-1,o0,oy1,PH),('x',oy1,1,o0,26.41*q,PH),('x',oy1,1,26.41*q,ox1,7.1),('y',ox1,1,o0,26*q,PH),('y',ox1,1,29.69*q,oy1,7.1)): clad(ax,c,d,a,b,GZ,z)
clad('y',26.41*q,-1,29.69*q,oy1,H+.3,7.1); clad('x',29.51*q,-1,26.41*q,ox1,H+.3,7.1)
box(ox1-.02,26*q,H-.02,ox1+.018,29.69*q,PH,'sandw')   # over the porch opening
for (ax,c,d,a,b,z) in(('x',o0,-1,o0,ox1,PH),('y',o0,-1,o0,oy1,PH),('x',oy1,1,o0,26.41*q,PH),('y',ox1,1,o0,29.69*q,PH),('x',oy1,1,26.41*q,ox1,7.1),('y',ox1,1,29.69*q,oy1,7.1)):
    wb(ax,c,c+d*.06,a-.06,b+.06,z-.03,z+.03,'sandl')   # band and stepped Najdi crown
    n=int((b-a)/.42); s=(b-a)/n
    for i in range(n):
        x=a+s*(i+.5)
        for w_,h0,h_ in((.17,0,.12),(.115,.12,.24),(.055,.24,.36)): wb(ax,c-d*.10,c+d*.02,x-w_,x+w_,z+.03+h0,z+.03+h_,'sandl')
    k=int((b-a)/.24); s=(b-a)/k
    for i in range(k): x=a+s*(i+.5); P=[(x-.08,z-.42),(x+.08,z-.42),(x,z-.25)]; add('walnutd',[((u,c+d*.022,w_) if ax=='x' else (c+d*.022,u,w_)) for u,w_ in P],[(0,1,2)],None)
box(o0+.05,o0+.05,H+.28,ox1-.05,29.6*q,H+.33,'conc'); box(o0+.05,29.6*q,H+.28,26.5*q,oy1-.05,H+.33,'conc')
for ax,c,a,b,z0,z1,mu in WIN:   # bronze surrounds and carved screens beside each window
    if c==33.255: continue
    s=1 if c>0 else -1; cc=c*q+s*.10; fr=.07
    for r in((a*q-fr,a*q,z0-fr,z1+fr),(b*q,b*q+fr,z0-fr,z1+fr),(a*q,b*q,z1,z1+fr),(a*q,b*q,z0-fr,z0)): wb(ax,cc,cc+s*.10,*r,'walnutd')
    if z0<1.5 and b-a<30:
        for (u,v) in((a*q-.52,a*q-.10),(b*q+.10,b*q+.52)):
            if u>o0+.05 and v<(ox1 if ax=='x' else oy1)-.05 and not(c==36.33 and v>25.7*q): lattice(ax,cc+s*.02,u,v,z0-.02,z1+.02,.42,'jaliw',2,.012,s,'walnutd',.04,'sandl')
# porch
box(ox1-.02,25.9*q,GZ,ox1+1.7,29.8*q,-.001,'pavet'); box(ox1+1.7,25.9*q,GZ,ox1+2.05,29.8*q,GZ+.08,'pavet')
for y in(26*q,29.69*q): wb('y',ox1-.02,ox1+.10,y-.09,y+.09,0,H-.02,'nero'); wb('y',ox1+.10,ox1+.106,y-.095,y-.085,0,H-.02,'goldp')
box(ox1-.02,25.6*q,H-.25,ox1+1.75,30.1*q,H-.05,'walnutd'); box(ox1+1.75,25.6*q,H-.25,ox1+1.756,30.1*q,H-.05,'goldp'); box(ox1+.1,25.7*q,H-.262,ox1+1.7,30.0*q,H-.25,'walnut')
for i in range(3): downlight(ox1+.35+.5*i,27.85*q,H-.262,22,day=.25)
for y in(25.45,30.3): sconce('y',ox1+.02,1,y*q,2.0,8.,day=.3)
for y in(24.55,31.2): potpalm(ox1+.45,y*q,GZ,.60,.27,'gold',.85)
# garden court with a wall around it
X0_,X1_,Y0_,Y1_=-5.2,17.4,-5.4,17.2
box(-80,-80,GZ-.3,90,90,GZ-.06,'sandg'); box(X0_,Y0_,GZ-.05,X1_,Y1_,GZ,'pavet')
WH=2.35
def cwall(ax,c,a,b,d):
    wb(ax,c,c+d*.25,a,b,GZ-.1,WH,'sandl'); wb(ax,c-d*.03,c+d*.28,a,b,WH,WH+.06,'sandw'); n=int((b-a)/.62); s=(b-a)/n
    for i in range(n):
        x=a+s*(i+.5)
        for w_,h0,h_ in((.20,0,.10),(.13,.10,.20),(.06,.20,.30)): wb(ax,c+d*.06,c+d*.19,x-w_,x+w_,WH+.06+h0,WH+.06+h_,'sandw')
    n=max(1,int((b-a)/2.9)); s=(b-a)/n
    for i in range(n):
        x=a+s*(i+.5); lattice(ax,c-d*.004,x-.62,x+.62,.45,1.95,1.0,'jaliw',2,.012,-d,'walnutd',.045,'niche')
        if i: light('SPOT',(x-s/2,c-d*.35,GZ+.1) if ax=='x' else (c-d*.35,x-s/2,GZ+.1),14.,.05,rot=(math.pi,0,0),spot=70,day=0.0)
cwall('x',Y0_,X0_,X1_,-1); cwall('x',Y1_,X0_,X1_,1); cwall('y',X0_,Y0_,Y1_,-1)
gy0,gy1=6.3,10.7; cwall('y',X1_,Y0_,gy0,1); cwall('y',X1_,gy1,Y1_,1)
for y in(gy0,gy1): box(X1_-.12,y-.22,GZ,X1_+.42,y+.22,2.95,'travert'); box(X1_-.16,y-.26,2.95,X1_+.46,y+.26,3.02,'goldp'); light('POINT',(X1_-.4,y,2.6),14.,.08,day=.0)
lattice('y',X1_+.12,gy0+.24,(gy0+gy1)/2-.02,GZ+.08,2.6,.5,'jaliw',2,.02,1,'walnutd',.06,'walnutd'); lattice('y',X1_+.12,(gy0+gy1)/2+.02,gy1-.24,GZ+.08,2.6,.5,'jaliw',2,.02,1,'walnutd',.06,'walnutd')
# planting: beds along the walls, palms, a long reflecting pool towards the gate
st=random.getstate()
hedge(X0_+.1,X1_-.1,Y1_-.1,Y1_-.75,GZ,.60,.35,('p_magenta','p_white'),m='travert',fl=8,dens=.55); hedge(X0_+.1,X1_-.1,Y0_+.75,Y0_+.1,GZ,.60,.35,('p_white','p_magenta'),m='travert',fl=8,dens=.55); hedge(X0_+.1,X0_+.75,Y1_-.9,Y0_+.9,GZ,.60,.35,('p_white','p_magenta'),m='travert',fl=8,dens=.5)
hedge(ox1+2.6,ox1+3.15,5.0,-3.5,GZ,.55,.35,('p_white','p_magenta'),m='travert',fl=8,dens=.6)
random.setstate(st)
PP=[(X0_+1.3,14.6,0),(X0_+1.5,10.2,1),(X0_+1.3,6.0,2),(X0_+1.6,1.6,0),(X0_+1.4,-3.2,1),(1.2,Y0_+1.5,2),(5.4,Y0_+1.4,0),(9.6,Y0_+1.6,1),(13.6,Y0_+1.6,2),(1.0,Y1_-1.6,1),(4.6,Y1_-1.4,2),(8.2,Y1_-1.6,0),(12.4,Y1_-1.6,1),(16.0,15.6,2),(15.9,12.2,0),(15.9,4.9,1),(16.0,.6,2),(16.0,-3.4,0),(13.0,12.6,1),(13.6,-.6,0)]
for x,y,k in PP:
    palm(x,y,GZ,k,random.uniform(.88,1.05)); lathe((x,y,GZ),[(.62,0),(.62,.16),(.54,.16),(.54,.10),(0,.10)],'travert',40); light('SPOT',(x+.35,y-.35,GZ+.2),42.,.05,rot=(math.pi-.12,.0,0),spot=55,day=0.0)
for i in range(3): x=X0_+2.6+.0; 
# neighbours and street
R_=random.Random(5); simple('b1',(.66,.55,.41),.85,nz=.4); simple('b2',(.74,.66,.54),.85,nz=.4); simple('b3',(.58,.45,.31),.85,nz=.4); simple('b4',(.70,.63,.54),.85,nz=.4)
def villa(x,y,w,d,fl,m):
    h=fl*3.6+.5; box(x-w/2,y-d/2,GZ,x+w/2,y+d/2,h,m); 
    for (ax,c,a,b,s) in(('x',y-d/2,x-w/2,x+w/2,-1),('x',y+d/2,x-w/2,x+w/2,1),('y',x-w/2,y-d/2,y+d/2,-1),('y',x+w/2,y-d/2,y+d/2,1)):
        wb(ax,c-.05,c+s*.10,a-.1,b+.1,h-.05,h+.10,'sandl'); n=int((b-a)/.8); t=(b-a)/n
        for i in range(n): u=a+t*(i+.5); [wb(ax,c-s*.25,c+s*.02,u-ww,u+ww,h+.1+h0,h+.1+hh,'sandl') for ww,h0,hh in((.30,0,.18),(.16,.18,.36))]
        n=max(2,int((b-a)/2.6)); t=(b-a)/n
        for k in range(fl):
            for i in range(n):
                u=a+t*(i+.5); z=.9+3.6*k; ww=R_.choice((.45,.6,.8)); wb(ax,c,c+s*.04,u-ww,u+ww,z,z+1.75,'farwin' if R_.random()<.45 else 'black'); 
                for rr in((u-ww-.1,u-ww,z-.1,z+1.85),(u+ww,u+ww+.1,z-.1,z+1.85),(u-ww,u+ww,z+1.75,z+1.85),(u-ww,u+ww,z-.1,z)): wb(ax,c,c+s*.12,*rr,'walnutd' if (i+k)%2 else 'sandl')
for i in range(-3,5):
    for (x,y) in((17*i+4,31),(17*i+9,-20),(17*i+2,53),(17*i+6,-42)): villa(x+R_.uniform(-2,2),y+R_.uniform(-1.5,1.5),R_.uniform(10,13),R_.uniform(10,13),R_.choice((1,2,2,2) if abs(y)<35 else (2,2,3)),R_.choice(('b1','b2','b3','b4')))
for y in(-3,14): villa(-19+R_.uniform(-1,1),y,12,12,2,R_.choice(('b1','b2'))); villa(-38,y+4,12,12,2,'b4'); villa(36,y-1,13,12.5,2,R_.choice(('b2','b4'))); villa(54,y+3,13,12,2,'b1')
box(19.6,-80,GZ-.06,26.6,90,GZ-.03,'asph'); 
for i in range(-13,15): box(23.0,i*6,GZ-.03,23.12,i*6+3,GZ-.026,'white')
for y in range(-60,80,9): palm(18.7,y+R_.uniform(-1,1),GZ,R_.randint(0,2),R_.uniform(.95,1.15)); palm(27.6,y+3+R_.uniform(-1,1),GZ,R_.randint(0,2),R_.uniform(.95,1.15))
for i in range(60):
    x,y=R_.uniform(-50,60),R_.uniform(-55,65)
    if X0_-1.5<x<28.5 and Y0_-1.5<y<Y1_+1.5 or 19<x<27: continue
    palm(x,y,GZ,R_.randint(0,2),R_.uniform(.9,1.3))
