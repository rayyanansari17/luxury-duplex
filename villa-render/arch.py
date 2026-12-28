from core import *
XE=13.10; YF=1.25; YB=-30.75   # outer edges of the widened balconies (plan: 11.70, 0, -30.11)
H=3.30; F4=3.96; TOP=3.30; DH=2.6; DI=2.40
OPS=[]; WALLS=[]
def op(ax,c,a,b,z0,z1): OPS.append((ax,c,min(a,b),max(a,b),z0,z1))
def rects(ax,c,a,b,z0,z1,tol=.22):
    a,b=min(a,b),max(a,b); O=[o for o in OPS if o[0]==ax and abs(o[1]-c)<tol and o[3]>a+1e-4 and o[2]<b-1e-4 and o[5]>z0+1e-4 and o[4]<z1-1e-4]
    cuts=sorted({a,b,*[min(max(o[2],a),b) for o in O],*[min(max(o[3],a),b) for o in O]}); R=[]
    for p,q in zip(cuts,cuts[1:]):
        if q-p<1e-4: continue
        m=(p+q)/2; seg=[(z0,z1)]
        for o in O:
            if o[2]<m<o[3]:
                ns=[]
                for s,e in seg:
                    if o[4]>s+1e-4: ns.append((s,min(e,o[4])))
                    if o[5]<e-1e-4: ns.append((max(s,o[5]),e))
                seg=[(s,e) for s,e in ns if e-s>1e-4]
        for s,e in seg: R.append((p,q,s,e))
    # merge neighbours with the same z-range
    M=[]
    for r in sorted(R,key=lambda r:(r[2],r[3],r[0])):
        if M and M[-1][2:]==r[2:] and abs(M[-1][1]-r[0])<1e-4: M[-1]=(M[-1][0],r[1],*r[2:])
        else: M.append(r)
    return M
def wb(ax,c0,c1,a,b,z0,z1,m,grain=None):
    if ax=='x': box(a,c0,z0,b,c1,z1,m,grain)
    else: box(c0,a,z0,c1,b,z1,m,grain)
def wall(ax,c,a,b,z0,z1,t=.08,m='plaster'): WALLS.append((ax,c,min(a,b),max(a,b),z0,z1,t,m))
def build_walls():
    for ax,c,a,b,z0,z1,t,m in WALLS:
        for p,q,s,e in rects(ax,c,a,b,z0,z1): wb(ax,c-t,c+t,p,q,s,e,m)
def line(ax,c,d,a,b,z0,z1,style,skirt='white',sk=.12):
    """finish on a wall face at c, growing in direction d"""
    k,_,m=style.partition(':')
    R=rects(ax,c,a,b,z0,z1)
    if k=='tex': 
        for p,q,s,e in R: wb(ax,c,c+d*.018,p,q,s,e,m,'z')
    elif k=='marble':
        for p,q,s,e in R:
            wb(ax,c,c+d*.022,p,q,s,e,m)
        n=max(1,round(abs(b-a)/1.25)); 
        for i in range(1,n):
            x=min(a,b)+abs(b-a)*i/n
            for p,q,s,e in R:
                if p+.02<x<q-.02: wb(ax,c,c+d*.0245,x-.005,x+.005,s,e,'goldp')
    elif k=='flute':
        for p,q,s,e in R:
            wb(ax,c,c+d*.012,p,q,s,e,'walnutd','z'); n=max(1,int((q-p)/.052))
            for i in range(n): x=p+(q-p)*(i+.5)/n; wb(ax,c,c+d*.034,x-.0165,x+.0165,s,e,m or 'walnut','z')
    elif k in('paint','bois'):
        m=m or 'plaster'
        for p,q,s,e in R:
            wb(ax,c,c+d*.006,p,q,s,e,m)
            if k=='bois' and s<z0+.05 and q-p>.55 and e-s>1.6:
                n=max(1,round((q-p)/1.35)); w=(q-p)/n
                for i in range(n):
                    for (u,v) in ((.26,.95),(1.07,e-s-.42)):
                        x0,x1,y0,y1=p+w*i+.1,p+w*(i+1)-.1,s+u,s+v
                        for ww,dd,o in((.034,.022,0),(.014,.030,.008)):
                            for r in((x0+o,x1-o,y0+o,y0+o+ww),(x0+o,x1-o,y1-o-ww,y1-o),(x0+o,x0+o+ww,y0+o+ww,y1-o-ww),(x1-o-ww,x1-o,y0+o+ww,y1-o-ww)): wb(ax,c+d*.006,c+d*dd,r[0],r[1],r[2],r[3],'white' if m=='plaster' else m)
    if skirt:
        for p,q,s,e in R:
            if s<z0+.05: wb(ax,c,c+d*(.040 if k=='flute' else .028),p,q,z0,z0+sk,skirt); wb(ax,c,c+d*(.041 if k=='flute' else .029),p,q,z0+sk,z0+sk+.008,'goldp')
def room(x0,x1,y0,y1,z,h,N='paint',S='paint',E='paint',W='paint',floor='calacatta',skirt='white',ceil='tray',down=1.4,drop=.24,band=.42,led=True,dl=22.,day=None):
    if ceil=='flat': day=1.1; dl*=2.1   # rooms without daylight keep their lights on
    """y0 is the front (larger) side"""
    box(x0,y1,z-.02,x1,y0,z+.001,floor,'y')
    for ax,c,d,a,b,st in(('x',y0,-1,x0,x1,N),('x',y1,1,x0,x1,S),('y',x1,-1,y1,y0,E),('y',x0,1,y1,y0,W)):
        if st: line(ax,c,d,a,b,z,z+h,st,skirt)
    t=z+h; box(x0,y1,t-.02,x1,y0,t+.05,'ceil')
    if ceil=='tray':
        q=t-drop; bx,by=min(band,(x1-x0)*.22),min(band,(y0-y1)*.22)
        for r in((x0,y0-by,x1,y0),(x0,y1,x1,y1+by),(x0,y1+by,x0+bx,y0-by),(x1-bx,y1+by,x1,y0-by)): box(r[0],r[1],q,r[2],r[3],q+.06,'ceil')
        ix0,ix1,iy0,iy1=x0+bx,x1-bx,y0-by,y1+by
        for r in((ix0-.03,iy0,ix1+.03,iy0+.02),(ix0-.03,iy1-.02,ix1+.03,iy1),(ix0-.02,iy1,ix0,iy0),(ix1,iy1,ix1+.02,iy0)): box(r[0],r[1],q+.06,r[2],r[3],q+.10,'ceil'); 
        for r in((ix0,iy0-.012,ix1,iy0),(ix0,iy1,ix1,iy1+.012),(ix0,iy1,ix0+.012,iy0),(ix1-.012,iy1,ix1,iy0)): box(r[0],r[1],q-.004,r[2],r[3],q+.02,'goldp')
        if led:
            for r in((ix0,iy0+.06,ix1,iy0+.09),(ix0,iy1-.09,ix1,iy1-.06),(ix0-.09,iy1,ix0-.06,iy0),(ix1+.06,iy1,ix1+.09,iy0)): box(r[0],r[1],q+.075,r[2],r[3],q+.085,'led')
        zc=q
    else: zc=t-.02; bx=by=.5
    if down:
        P=[]
        if ceil=='tray':
            nx,ny=max(1,round((x1-x0)/down)),max(1,round((y0-y1)/down))
            for i in range(nx): P+=[(x0+(x1-x0)*(i+.5)/nx,y0-by/2),(x0+(x1-x0)*(i+.5)/nx,y1+by/2)]
            for i in range(ny):
                if ny>1 and 0<i<ny-1 or ny<=3 and ny>1: P+=[(x0+bx/2,y0-(y0-y1)*(i+.5)/ny),(x1-bx/2,y0-(y0-y1)*(i+.5)/ny)]
        else:
            nx,ny=max(1,round((x1-x0)/down)),max(1,round((y0-y1)/down)); P=[(x0+(x1-x0)*(i+.5)/nx,y0-(y0-y1)*(j+.5)/ny) for i in range(nx) for j in range(ny)]
        for p in P: downlight(*p,zc,dl,day or .35)
def downlight(x,y,z,e=22.,day=.35,spot=78):
    lathe((x,y,z),[(.030,.0),(.046,-.001),(.050,-.004),(.052,0)],'goldp',20); cyl((x,y,z-.0015),.030,.0012,'bulb',16); light('SPOT',(x,y,z-.02),e,.025,spot=spot,blend=.7,day=day)
LEAF=[]
def leaf(hx,hy,z,w,h,ax,d,sw,opened,m='walnut',grand=False,plain=False):
    """door leaf hinged at (hx,hy); closed it runs along axis ax in direction d; opens by angle (deg)"""
    g=f'leaf{len(LEAF)}'; GRP.append(g); t=.035 if grand else .021
    box(0,-t,.008,w,t,h-.006,m,'z')
    if grand:
        for sg in(-1,1):
            f=sg*(t+.004)
            for x in(.09,.13): box(x,sg*t,.05,x+.006,f,h-.05,'goldp')
            for x in(w-.135,w-.095): box(x,sg*t,.05,x+.006,f,h-.05,'goldp') if 0 else None
            n=int((w-.42)/.05)
            for i in range(n): x=.19+(w-.42)*(i+.5)/n; box(x-.015,sg*t,.05,x+.015,sg*(t+.016),h-.05,m,'z')
            for zz in(.05,h-.056): box(.03,sg*t,zz,w-.03,f,zz+.006,'goldp')
            x=w-.115; y=sg*(t+.062); tube([(x,y,.72),(x,y,2.28)],.019,'goldp',14); 
            for zz in(.88,2.12): tube([(x,sg*t,zz),(x,y,zz)],.010,'goldp',10)
            box(w-.150,sg*t,.70,w-.080,sg*(t+.006),2.30,'gold')
    elif not plain:
        for sg in(-1,1):
            f=sg*(t+.0025)
            for x in(w*.30,w*.70): box(x-.003,sg*t,.03,x+.003,f,h-.03,'goldp')
            for zz in(1.02,h-.42): box(w*.30,sg*t,zz-.003,w*.70,f,zz+.003,'goldp')
            x=w-.07; tube([(x,sg*t,1.02),(x,sg*(t+.05),1.02),(x-.13,sg*(t+.05),1.02)],.009,'goldp',10); cyl((x,sg*t,1.02),.024,.007,'goldp',16,M=Matrix.Translation((x,sg*t,1.02))@Matrix.Rotation(-sg*math.pi/2,4,'X')@Matrix.Translation((-x,-sg*t,-1.02)))
    else:
        for sg in(-1,1): x=w-.07; tube([(x,sg*t,1.02),(x,sg*(t+.045),1.02),(x-.12,sg*(t+.045),1.02)],.009,'steel',10)
    GRP.pop(); base={('x',1):0,('x',-1):180,('y',1):90,('y',-1):-90}[(ax,d)]; LEAF.append((g,(hx,hy,z),base,sw,opened))
FT=[.10]
def frame(ax,c,a,b,z,h,m="walnut",t=None,w=.075,gold=True,sill=False):
    t=t or FT[0]
    for d in(-1,1):
        f0,f1=c+d*(t-.03),c+d*(t+.018)
        for r in((a-w,a,z,z+h+w),(b,b+w,z,z+h+w),(a,b,z+h,z+h+w)): wb(ax,f0,f1,r[0],r[1],r[2],r[3],m,'z' if r[1]-r[0]<.3 else ('x' if ax=='x' else 'y'))
        if gold:
            for r in((a-w-.008,a-w,z,z+h+w+.008),(b+w,b+w+.008,z,z+h+w+.008),(a-w,b+w,z+h+w,z+h+w+.008)): wb(ax,f0,f1+d*.004,r[0],r[1],r[2],r[3],'goldp')
    for r in((a,a+.025,z,z+h),(b-.025,b,z,z+h),(a+.025,b-.025,z+h-.025,z+h)): wb(ax,c-t+.02,c+t-.02,r[0],r[1],r[2],r[3],m,'z')
def door(ax,c,a,b,z,h=DI,hinge=0,sw=1,opened=84,m='walnut',plain=False,leafed=True):
    a,b=min(a,b),max(a,b); op(ax,c,a,b,z,z+h); frame(ax,c,a,b,z,h,'white' if plain else m,w=.06 if plain else .085,gold=not plain)
    if not leafed: return
    w=b-a-.056; hh=h-.03
    p=a+.028 if hinge==0 else b-.028; d=1 if hinge==0 else -1
    leaf(*((p,c) if ax=='x' else (c,p)),z,w,hh,ax,d,sw,opened,'white' if plain else m,plain=plain)
def grand(ax,c,a,b,z,h=DH,sw=1,opened=78,port='nero',tr=.17):
    a,b=min(a,b),max(a,b); op(ax,c,a,b,z,z+h); w=.2
    for d in(-1,1):
        f0,f1=c+d*.08,c+d*(tr+.03)
        for r in((a-w,a,z,z+h+w),(b,b+w,z,z+h+w),(a,b,z+h,z+h+w)): wb(ax,f0,f1,r[0],r[1],r[2],r[3],port)
        for r in((a-w-.014,a-w,z,z+h+w+.014),(b+w,b+w+.014,z,z+h+w+.014),(a-w,b+w,z+h+w,z+h+w+.014),(a-.012,a,z,z+h),(b,b+.012,z,z+h)): wb(ax,f0,f1+d*.006,r[0],r[1],r[2],r[3],'goldp')
    for r in((a,a+.03,z,z+h),(b-.03,b,z,z+h),(a+.03,b-.03,z+h-.03,z+h)): wb(ax,c-.1,c+.1,r[0],r[1],r[2],r[3],'walnut','z')
    lw=(b-a-.066)/2
    for p,d,s in((a+.032,1,sw),(b-.032,-1,-sw)): leaf(*((p,c) if ax=='x' else (c,p)),z,lw,h-.036,ax,d,s,opened,'walnut',grand=True)
def glazing(ax,c,a,b,z0,z1,mull=1.5,trans=None,m='bronze',w=.05,rec=True):
    a,b=min(a,b),max(a,b)
    if rec: op(ax,c,a,b,z0,z1)
    n=max(1,round((b-a)/mull)); 
    for i in range(n+1): x=a+(b-a)*i/n; x=min(max(x,a+w/2),b-w/2); wb(ax,c-.05,c+.05,x-w/2,x+w/2,z0,z1,m)
    zs=[z0,z1]+(trans or [])
    for zz in zs: q=min(max(zz,z0+w/2),z1-w/2); wb(ax,c-.05,c+.05,a,b,q-w/2,q+w/2,m)
    P=[(a,c,z0),(b,c,z0),(b,c,z1),(a,c,z1)] if ax=='x' else [(c,a,z0),(c,b,z0),(c,b,z1),(c,a,z1)]; quad(P,'glassw')
def rail(p,q,z,h=1.07,m='glass',shoe='bronze',top='goldp',pan=1.3,skew=0.,gap=.016,shoeh=.09):
    """frameless glass balustrade from p to q (xy); skew: rise over its length"""
    p,q=Vector((*p,z)),Vector((*q,z+skew)); L=(Vector((q.x,q.y,0))-Vector((p.x,p.y,0))).length; n=max(1,round(L/pan)); d=(q-p); u=Vector((d.x,d.y,0)).normalized(); s=Vector((-u.y,u.x,0))
    for i in range(n):
        a=p+d*(i/n)+u*gap/2; b=p+d*((i+1)/n)-u*gap/2; k=.006; Zu=Vector((0,0,h-.03)); lo=Vector((0,0,shoeh*.5))
        v=[a-s*k+lo,b-s*k+lo,b+s*k+lo,a+s*k+lo,a-s*k+Zu,b-s*k+Zu,b+s*k+Zu,a+s*k+Zu]; add(m,v,[(0,1,5,4),(2,3,7,6)],None); add('glassedge',v,[(1,2,6,5),(3,0,4,7),(4,5,6,7)],None)
    for (z0,z1,w,mm) in((0,shoeh,.035,shoe),(h-.03,h,.022,top)):
        a,b=p,q; v=[a-s*w+Vector((0,0,z0)),b-s*w+Vector((0,0,z0)),b+s*w+Vector((0,0,z0)),a+s*w+Vector((0,0,z0)),a-s*w+Vector((0,0,z1)),b-s*w+Vector((0,0,z1)),b+s*w+Vector((0,0,z1)),a+s*w+Vector((0,0,z1))]; add(mm,v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)],None)
# ================================================================= the plan
