# ================= outside: an upper-floor flat, looking over a Saudi city =================
GRP[0]='out'; GZ=-14.4; emit('nearwin',(1.,.72,.42),.9); o0=-.66*q; ox1=36.66*q; oy1=38.83*q; ox2=40.86*q
def clad(ax,c,d,a,b,z0,z1,m='extw'): line(ax,c,d,a,b,z0,z1,'tex:'+m,None)
for (ax,c,d,a,b) in(('x',o0,-1,o0,ox1),('y',o0,-1,o0,oy1),('x',oy1,1,o0,ox2),('y',ox1,1,o0,25.4*q),('y',ox2,1,25.4*q,oy1),('x',25.4*q,-1,ox1,ox2)): clad(ax,c,d,a,b,-.4,3.75)
box(o0,o0,GZ,ox1,oy1,-.62 if 0 else -3.7,'extw'); box(o0,o0,-3.7,26.4*q,oy1,-.36,'extw'); box(26.4*q,o0,-3.7,ox1,29.6*q,-.36,'extw'); box(ox1,25.4*q,GZ,ox2,oy1,-3.7,'extw'); box(ox1,25.4*q,-3.7,ox2,35.2*q,-.05,'extw')
box(o0-.1,o0-.1,3.75,ox1+.1,29.6*q,4.1,'cityt'); box(o0-.1,29.6*q,3.75,26.4*q,oy1+.1,4.1,'cityt')
for ax,c,a,b,z0,z1,mu in WIN:
    if c==33.255: continue
    s=1 if c>0 else -1; cc=c*q+s*.10; fr=.07
    for r in((a*q-fr,a*q,z0-fr,z1+fr),(b*q,b*q+fr,z0-fr,z1+fr),(a*q,b*q,z1,z1+fr),(a*q,b*q,z0-fr,z0)): wb(ax,cc,cc+s*.10,*r,'walnutd')
R_=random.Random(8); simple('cityt',(.42,.41,.39),.85,nz=.4); simple('b1',(.36,.345,.32),.85,nz=.4); simple('b2',(.46,.45,.43),.85,nz=.4); simple('b3',(.20,.19,.18),.85,nz=.4); simple('b4',(.40,.36,.31),.85,nz=.4); simple('roadg',(.24,.225,.20),.95,nz=.8,bs=30,bst=.4); simple('towerg',(.10,.15,.18),.08,.6)
box(-420,-420,GZ-.4,430,430,GZ-.06,'roadg')
def bld(x,y,w,d,fl,m,near):
    h=GZ+fl*3.5+.6; box(x-w/2,y-d/2,GZ,x+w/2,y+d/2,h,m)
    for (ax,c,a,b,s) in(('x',y-d/2,x-w/2,x+w/2,-1),('x',y+d/2,x-w/2,x+w/2,1),('y',x-w/2,y-d/2,y+d/2,-1),('y',x+w/2,y-d/2,y+d/2,1)):
        wb(ax,c-s*.22,c+s*.12,a-.1,b+.1,h-.05,h+.55,'cityt')
        if near:
            pass
        if (s*(6-(y if ax=='x' else x)))<0 and not near: continue   # faces turned away from the flat
        n=max(2,int((b-a)/2.8)); t=(b-a)/n; st=R_.choice((0,1,2))
        for k in range(fl):
            z=GZ+1.0+3.5*k
            if near: wb(ax,c,c+s*.10,a,b,z-1.0+3.38,z-1.0+3.5,'cityt')
            for i in range(n):
                u=a+t*(i+.5); ww=(.5,.7,.9)[st]; wb(ax,c,c+s*.04,u-ww,u+ww,z,z+1.8,'farwin' if R_.random()<.45 else 'black')
                if near:
                    for rr in((u-ww-.1,u-ww,z-.1,z+1.9),(u+ww,u+ww+.1,z-.1,z+1.9),(u-ww,u+ww,z+1.8,z+1.9),(u-ww,u+ww,z-.1,z)): wb(ax,c,c+s*.14,*rr,'walnutd' if st==1 else 'cityt')
                    if st==2 and i%2==0: wb(ax,c,c+s*1.1,u-ww-.3,u+ww+.3,z-1.0,z-.85,'cityt'); wb(ax,c+s*1.04,c+s*1.1,u-ww-.3,u+ww+.3,z-.85,z+.05,'glassf')
    for k in range(R_.randint(1,3)): u,v=x+R_.uniform(-.3,.3)*w,y+R_.uniform(-.3,.3)*d; cyl((u,v,h+.1),.8,1.5,'b2',18) if R_.random()<.5 else box(u-1.3,v-1.1,h,u+1.3,v+1.1,h+2.4,m)
# street grid, 24 m blocks; the flat's own block is around (6,6)
for i in range(-7,8):
    for j in range(-7,8):
        cx,cy=6+27*i,6+27*j
        if i==0 and j==0: continue
        dd=max(abs(i),abs(j)); near=dd<=2; f=R_.choice((2,3,3,4) if dd<=1 else (3,4,4,5,6) if dd<=3 else (4,5,6,7,9)); bld(cx+R_.uniform(-1,1),cy+R_.uniform(-1,1),R_.uniform(15,18),R_.uniform(15,18),f,R_.choice(('b1','b2','b3','b4')),near)
for k in range(-8,9):
    c=6+27*k+13.5; box(c-3.6,-200,GZ-.06,c+3.6,215,GZ-.02,'asph'); box(-200,c-3.6,GZ-.055,215,c+3.6,GZ-.019,'asph')
    for t in range(-30,32): box(c-.07,t*6,GZ-.018,c+.07,t*6+3,GZ-.015,'white'); box(t*6,c-.07,GZ-.017,t*6+3,c+.07,GZ-.014,'white')
for (x,y,w,h) in((-70,150,17,74),(-38,190,20,96),(24,172,16,62),(70,150,22,84),(170,60,20,70),(190,-10,18,90),(-170,40,20,66),(-150,-90,22,80),(60,-170,20,72),(-40,-180,18,60)):
    box(x-w/2,y-w/2,GZ,x+w/2,y+w/2,GZ+h,'towerg'); 
    for z in range(4,int(h),4): box(x-w/2-.15,y-w/2-.15,GZ+z,x+w/2+.15,y+w/2+.15,GZ+z+.35,'cityt')
    box(x-w/4,y-w/4,GZ+h,x+w/4,y+w/4,GZ+h+6,'cityt')
for i in range(-6,7):   # palms and warm street lights along the nearest streets
    for (x,y) in((6-13.5+4.6,6+8*i),(6+13.5-4.6,6+8*i+3),(6+8*i,6-13.5+4.6),(6+8*i+3,6+13.5-4.6),(6-13.5-4.6,6+8*i+4),(6+8*i+4,6+13.5+4.6),(6+13.5+4.6,6+8*i),(6+8*i,6-13.5-4.6)): palm(x+R_.uniform(-.6,.6),y+R_.uniform(-.6,.6),GZ,R_.randint(0,2),R_.uniform(1.1,1.5))
    if i%2==0:
        for (x,y) in((6-13.5+3.9,6+8*i+4),(6+8*i+4,6+13.5-3.9),(6+13.5-3.9,6+8*i+4)): tube([(x,y,GZ),(x,y,GZ+6)],.06,'black',8); box(x-.3,y-.12,GZ+6,x+.3,y+.12,GZ+6.08,'bulb'); light('POINT',(x,y,GZ+5.7),160.,.15,day=0.)
