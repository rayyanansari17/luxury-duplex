emit('nearwin',(1.,.72,.42),.16)
# ================= surroundings =================
GRP[0]='out'; GZ=-10.6
box(-160,-190,GZ-.2,170,170,GZ,'lawn'); box(-160,8,GZ,170,20.2,GZ+.02,'asph'); box(-160,6.5,GZ,170,8,GZ+.12,'conc'); box(-160,20.2,GZ,170,21.8,GZ+.12,'conc')
for i in range(-26,28): box(i*6,13.95,GZ+.02,i*6+3,14.1,GZ+.026,'white')
box(2.42,-30.1,GZ,11.7,-1.6,-.35,'stonew'); box(1.72,-1.6,GZ,11.7,0,-.35,'stonew'); box(0,-24.03,GZ,2.42,-1.6,-.35,'stonew'); box(0,-30.1,GZ,2.42,-28.33,-.35,'stonew'); box(0,-28.33,GZ,.10,-24.03,-.35,'stonew'); box(.10,-28.33,GZ,2.42,-24.03,-5.2,'stonew')
for z in(-3.85,-7.35):   # lower floors: tall windows, bronze frames and slim ledges
    for i in range(5):
        x=2.35+1.86*i; box(x,.0,z,x+1.5,.03,z+2.9,'glassw'); box(x+.02,-.4,z+.02,x+1.48,.004,z+2.88,'black' if i%2 else 'nearwin')
        for r in((x-.05,x,z-.05,z+2.95),(x+1.5,x+1.55,z-.05,z+2.95),(x,x+1.5,z+2.9,z+2.95),(x,x+1.5,z-.05,z),(x+.73,x+.77,z,z+2.9)): box(r[0],0,r[2],r[1],.08,r[3],'bronze')
    for i in range(11):
        y=-1.0-2.55*i; box(11.7,y-1.7,z,11.73,y,z+2.9,'glassw'); box(11.5,y-1.68,z+.02,11.704,y-.02,z+2.88,'black' if i%3 else 'nearwin')
        for r in((y,y+.05,z-.05,z+2.95),(y-1.75,y-1.7,z-.05,z+2.95),(y-1.7,y,z+2.9,z+2.95),(y-1.7,y,z-.05,z)): box(11.7,r[0],r[2],11.78,r[1],r[3],'bronze')
    box(1.72,0,z-.36,11.95,.25,z-.18,'extw'); box(11.7,-30.1,z-.36,11.95,.25,z-.18,'extw')
box(3.8,-85,GZ,11.7,-30.12,-.4 if 0 else -1.4,'extw')
R_=random.Random(11)
def bldg(x,y,w,d,fl,m,rot=0):
    h=fl*3.3+.8; M=Tm(x,y,GZ,rot); box(-w/2,-d/2,0,w/2,d/2,h,m,M=M); box(-w/2-.15,-d/2-.15,h,w/2+.15,d/2+.15,h+.25,'extw',M=M)
    for sx in(-1,1): box(sx*w/2-.1,-d/2,h+.25,sx*w/2+.1,d/2,h+1.1,m,M=M)
    for sy in(-1,1): box(-w/2,sy*d/2-.1,h+.25,w/2,sy*d/2+.1,h+1.1,m,M=M)
    cyl((w*.25,d*.2,h+.25),1.1,1.9,'black' if R_.random()<.5 else 'white',20,M=M)
    for k in range(fl):
        z=.9+3.3*k
        for (ax,n,ln,c) in(('x',max(2,int(w/3)),w,d/2),('x',max(2,int(w/3)),w,-d/2),('y',max(2,int(d/3)),d,w/2),('y',max(2,int(d/3)),d,-w/2)):
            for i in range(n):
                t=-ln/2+ln*(i+.5)/n; s=1 if c>0 else -1; mm='farwin' if R_.random()<.42 else 'black'; ww=.75
                if ax=='x': box(t-ww,c,z,t+ww,c+s*.05,z+1.5,mm,M=M); box(t-ww-.1,c,z+1.5,t+ww+.1,c+s*.45,z+1.6,'extw',M=M)
                else: box(c,t-ww,z,c+s*.05,t+ww,z+1.5,mm,M=M); box(c,t-ww-.1,z+1.5,c+s*.45,t+ww+.1,z+1.6,'extw',M=M)
simple('b1',(.66,.60,.50),.85,nz=.4); simple('b2',(.70,.68,.64),.85,nz=.4); simple('b3',(.55,.40,.30),.85,nz=.4); simple('b4',(.46,.52,.52),.85,nz=.4)
used=[]
def ok(x,y,r): 
    if -4<x<21 and -90<y<7: return False
    if 5<y<23: return False
    return all((x-a)**2+(y-b)**2>(r+q)**2 for a,b,q in used)
for i in range(400):
    a=R_.random()*6.283; r=28+130*R_.random()**.8; x,y=6+r*math.cos(a),-12+r*math.sin(a)
    if ok(x,y,9): used.append((x,y,8.5)); bldg(x,y,R_.uniform(9,14),R_.uniform(9,14),R_.choice((1,1,2,2) if r<60 else (1,2,2,3)),R_.choice(('b1','b2','b3','b4')),R_.uniform(-12,12))
    if len(used)>70: break
tr=0
def T_(x,y,k,s): 
    q=put(k,x,y,GZ,R_.random()*360,s); col('furn').objects.unlink(q); col('trees').objects.link(q)
for i in range(3500):
    a=R_.random()*6.283; r=9+110*R_.random()**1.1; x,y=6+r*math.cos(a),-12+r*math.sin(a)
    if (-3<x<15.2 and -88<y<4.6) or 7.5<y<20.5 or any((x-p)**2+(y-q)**2<56 for p,q,_ in used): continue
    T_(x,y,R_.choice(('ash_m','oak_m','ash_m')),R_.uniform(.75,1.35)); tr+=1
    if tr>720: break
for i in range(-9,14): T_(i*7+R_.uniform(-1,1),5.2,'oak_m' if i%2 else 'ash_m',R_.uniform(1.,1.25)); T_(i*7+3+R_.uniform(-1,1),23,'ash_m',R_.uniform(.95,1.3))
for i in range(11): T_(17.5+R_.uniform(-.8,1.6),2-4.6*i,R_.choice(('ash_m','oak_m')),R_.uniform(1.15,1.42))
