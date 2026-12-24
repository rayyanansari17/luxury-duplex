from core import *
XE=13.10; YF=1.25; YB=-30.75   # outer edges of the widened balconies (plan: 11.70, 0, -30.11)
H=3.66; F4=3.96; TOP=7.62; DH=3.05; DI=2.75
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
                            for r in((x0+o,x1-o,y0+o,y0+o+ww),(x0+o,x1-o,y1-o-ww,y1-o),(x0+o,x0+o+ww,y0+o,y1-o),(x1-o-ww,x1-o,y0+o,y1-o)): wb(ax,c+d*.006,c+d*dd,r[0],r[1],r[2],r[3],'white' if m=='plaster' else m)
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
        for r in((ix0-.03,iy0,ix1+.03,iy0+.02),(ix0-.03,iy1-.02,ix1+.03,iy1),(ix0-.02,iy1,ix0,iy0),(ix1,iy1,ix1+.02,iy0)): box(r[0],r[1],q,r[2],r[3],q+.10,'ceil'); 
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
def frame(ax,c,a,b,z,h,m='walnut',t=.12,w=.09,gold=True,sill=False):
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
GRP[0]='arch'
wall('y',0,-1.585,-28.33,0,TOP,.1); wall('y',10.46,-28.33,-8.01,0,TOP,.1); 
for z,t in((0,H),(F4,TOP)):
    wall('x',-9.39,0,4.63,z,t); wall('y',4.63,-28.33,-11.05 if z==0 else -9.39,z,t)
    wall('x',-17.47,0,4.63,z,t); wall('x',-22.39,0,4.63,z,t); wall('y',2.5,-25.85,-22.39,z,t); wall('x',-23.95,0,2.5,z,t); wall('x',-25.85,2.5,4.63,z,t); wall('x',-28.33,2.5,10.56,z,t,.1)
    door('y',4.63,-18.8,-17.8,z,hinge=1,sw=-1); door('x',-22.39,2.85,3.8,z,hinge=1,sw=1,opened=88); door('y',2.5,-23.45,-22.65,z,hinge=1,sw=1,opened=82)
    glazing('y',0,-21.3,-19.1,z+.25,z+2.9,1.1); glazing('y',0,-23.5,-22.9,z+1.9,z+2.6,2.)
# third floor
wall('x',-8.01,0,3.7,0,2.55,.06); wall('y',3.7,-9.39,-8.01,0,2.55,.06); wall('x',-8.01,6.5,10.56,0,H,.1); wall('y',6.45,-10.62,-8.01,0,H,.1)
wall('y',2.97,-11.05,-9.39,0,H); wall('x',-11.05,0,4.63,0,H); door('y',2.97,-10.55,-9.72,0,hinge=1,sw=1)
wall('x',-15.81,0,4.63,0,H); wall('y',3.05,-17.47,-15.81,0,H); door('x',-15.81,3.45,4.4,0,hinge=1,sw=-1,opened=86); door('x',-15.81,1.75,2.6,0,hinge=1,sw=1,opened=84); door('y',4.63,-17.15,-16.15,0,hinge=0,sw=1,opened=0,leafed=False)
wall('y',6.54,-19.14,-15.89,0,H); wall('x',-15.89,6.54,10.46,0,H); wall('x',-19.14,6.54,10.46,0,H); door('y',6.54,-17.05,-16.1,0,hinge=1,sw=1)
wall('x',-22.39,4.63,10.46,0,H); door('x',-22.39,8.13,9.2,0,hinge=1,sw=1,opened=88); wall('y',6.95,-26.13,-22.39,0,H); door('y',6.95,-24.8,-23.95,0,hinge=1,sw=-1,opened=85)
wall('x',-26.13,4.63,10.46,0,H); door('x',-26.13,8.1,9.1,0,hinge=0,sw=-1,opened=85,h=2.4); door('x',-28.33,5.1,6.1,0,h=2.2,hinge=0,sw=1,opened=80,plain=True)
grand('y',10.46,-9.95,-8.3,0,sw=1); grand('y',8.66,-5.02,-2.9,0,sw=1,port='calawall'); wall('y',8.66,-8.01,-1.585,0,H,.09)
glazing('x',-1.585,1.35,8.57,.0,H-.02,1.8,[DH]); wall('x',-1.585,0,8.75,0,H,.05); wall('x',-1.585,0,8.75,H,F4,.08); wall('y',8.66,-8.01,-1.585,H,F4,.09)
glazing('y',10.46,-15.3,-11.0,.05,DH,1.45); glazing('y',10.46,-18.3,-16.9,.35,2.75,1.4); glazing('y',10.46,-21.7,-19.8,.05,2.9,1.); glazing('y',10.46,-24.35,-22.85,1.08,2.5,1.5); glazing('y',0,-14.6,-12.3,.25,2.9,1.15); glazing('y',0,-10.6,-9.95,1.9,2.6,2.); glazing('y',0,-17.0,-16.3,1.9,2.6,2.)
# fourth floor
glazing('x',-1.585,1.35,8.57,F4,TOP,1.8,[F4+DH]); wall('x',-1.585,0,8.75,F4,TOP,.05); glazing('y',8.66,-7.92,-1.65,F4,TOP,1.57,[F4+DH]); wall('y',8.66,-8.01,-1.585,F4,TOP,.05)
wall('x',-8.01,8.57,10.56,F4,TOP,.1); grand('x',-8.01,8.82,10.3,F4,sw=-1)
wall('x',-14.47,0,4.63,F4,TOP); wall('y',1.77,-17.47,-14.47,F4,TOP); door('x',-14.47,2.6,3.6,F4,hinge=1,sw=1,opened=88); door('y',1.77,-16.75,-15.9,F4,hinge=1,sw=-1,opened=84); door('y',4.63,-15.95,-14.95,F4,hinge=0,sw=1)
wall('x',-17.43,8.05,10.46,F4,TOP); wall('x',-20.44,4.63,10.46,F4,TOP); door('x',-20.44,6.95,7.95,F4,hinge=0,sw=-1,opened=86)
wall('x',-25.15,4.63,10.46,F4,TOP); door('x',-25.15,8.45,9.4,F4,hinge=1,sw=1,opened=88); wall('y',6.62,-28.33,-25.15,F4,TOP); door('y',6.62,-27.1,-26.25,F4,hinge=0,sw=1,opened=80)
glazing('y',10.46,-12.6,-8.75,F4+.05,F4+DH,1.3); glazing('y',10.46,-17.0,-13.1,F4+.05,F4+DH,1.3); glazing('y',10.46,-19.9,-18.1,F4+1.1,F4+2.7,1.); glazing('y',10.46,-24.5,-21.1,F4+.05,F4+2.9,1.15); glazing('y',0,-13.3,-10.9,F4+.25,F4+2.9,1.2); glazing('y',0,-16.7,-15.9,F4+1.9,F4+2.6,2.)
# slabs
[box(*q[:2],-.35,*q[2:],-.021,'conc') for q in((2.42,YB,XE,-1.585),(0,-24.03,2.42,-1.585),(0,YB,2.42,-28.33),(0,-28.33,.10,-24.03))]; box(1.72,-1.585,-.35,XE,YF,-.021,'conc')
for r in((1.72,-1.585,XE,YF),(8.57,-8.01,XE,-1.585),(3.7,-9.39,XE,-8.01),(2.5,YB,XE,-9.39),(0,-23.95,2.5,-9.39),(0,YB,2.5,-28.4)): box(r[0],r[1],H+.05,r[2],r[3],F4-.021,'extw')
[box(*q[:2],TOP+.05,*q[2:],TOP+.32,'extw') for q in((2.5,-29.6,12.35,-1.62),(-.35,-23.95,2.5,-1.62),(-.35,-29.6,2.5,-28.33),(-.35,-28.33,0,-23.95))]; [box(*q[:2],TOP+.08,*q[2:],TOP+.14,'bronze') for q in((2.52,-29.61,12.36,-1.61),(-.36,-23.93,2.5,-1.61),(-.36,-29.61,2.5,-28.35),(-.36,-28.33,-.01,-23.95))]
for z in(0,F4):   # clean slab edges with a slim gold line
    box(1.70,YF,z-.33,XE+.04,YF+.04,z+.0,'extw'); box(XE,YB,z-.33,XE+.04,YF,z+.0,'extw'); box(-.03,YB-.04,z-.33,XE+.04,YB,z,'extw'); box(1.68,0,z-.33,1.72,YF+.04,z,'extw'); box(XE+.035,YB,z-.06,XE+.045,YF+.045,z-.045,'goldp'); box(1.7,YF+.035,z-.06,XE+.045,YF+.045,z-.045,'goldp')
# void edges on the fourth floor
box(3.7,-8.01,H-.02,8.57,-7.96,F4+.001,'calawall'); box(3.7,-7.962,H-.02,8.57,-7.95,H-.008,'goldp'); box(.1,-9.39+.08,H,3.7,-9.30,F4,'plaster')
rail((3.72,-7.99),(8.56,-7.99),F4)
# --- lift at the front
def liftface(ax,c,d,a,b,z,h=2.35):
    m=(a+b)/2; w=.9
    wb(ax,c,c+d*.02,m-w/2-.1,m+w/2+.1,z,z+h+.1,'goldp'); 
    for s in(-1,1): wb(ax,c,c+d*.028,m+s*.004,m+s*w/2,z+.01,z+h,'gold')
    q=[c+d*.03]; p=(q[0],m+w/2+.25,z+1.1) if ax=='y' else (m+w/2+.25,q[0],z+1.1); 
    wb(ax,c,c+d*.012,m+w/2+.19,m+w/2+.29,z+1.0,z+1.25,'steel'); wb(ax,c,c+d*.016,m+w/2+.225,m+w/2+.255,z+1.12,z+1.15,'led')
    wb(ax,c,c+d*.014,m-.12,m+.12,z+h+.16,z+h+.22,'black'); 
def glasslift():
    """panoramic lift: clear glass on both outer sides, bronze corners, gold portal to the walkway"""
    zb,zt=-10.6,TOP+.62
    for x,y in((.05,-.07),(.05,-1.50),(1.67,-.07),(1.67,-1.50)): box(x-.05,y-.05,zb,x+.05,y+.05,zt,'bronze')
    for zz in(-7.1,-3.55,-.17,F4-.17,zt-.12):
        for r in((0,-.10,1.72,-.04),(.0,-1.5,.08,-.07),(0,-1.55,1.72,-1.47)): box(r[0],r[1],zz-.09,r[2],r[3],zz+.09,'bronze')
    for a,b in((zb,-3.64),(-3.55,-.26),(-.08,F4-.26),(F4-.08,zt-.2)):
        quad([(.1,-.07,a),(1.62,-.07,a),(1.62,-.07,b),(.1,-.07,b)],'glassw'); quad([(.05,-1.45,a),(.05,-.12,a),(.05,-.12,b),(.05,-1.45,b)],'glassw')
    box(-.02,-1.585,zt-.02,1.76,-.0,zt+.08,'bronze')
    for z in(0,F4):
        # back of the shaft and the wall with the doorway
        box(.1,-1.57,z-.08,1.62,-1.545,z+H,'nero'); y0,y1=-1.30,-.26
        for r in((-1.5,y0,z-.02,z+H),(y1,-.02,z-.02,z+H),(y0,y1,z+2.45,z+H)): box(1.66,r[0],r[2],1.73,r[1],r[3],'nero')
        for r in((-1.45,y0-.1,z,z+2.62),(y1+.1,-.12,z,z+2.62),(y0-.1,y1+.1,z+2.55,z+2.62)): box(1.635,r[0],r[2],1.66,r[1],r[3],'walnut','z')
        for r in((y0-.09,y0,z,z+2.54),(y1,y1+.09,z,z+2.54),(y0-.09,y1+.09,z+2.45,z+2.54)): box(1.64,r[0],r[2],1.765,r[1],r[3],'goldp')
        # cabin
        box(.14,-1.50,z-.10,1.64,-.14,z+.001,'calacatta'); box(.14,-1.50,z+2.62,1.64,-.14,z+2.72,'ceil'); 
        for r in((.24,-.26,1.54,-.24),(.24,-1.40,1.54,-1.38),(.24,-1.40,.26,-.24),(1.52,-1.40,1.54,-.24)): box(r[0],r[1],z+2.612,r[2],r[3],z+2.62,'led')
        for x in(.55,1.2): downlight(x,-.82,z+2.62,16,day=.5)
        line('x',-1.50,1,.14,1.62,z,z+2.62,'flute:walnut',None); quad([(.42,-1.445,z+.95),(1.34,-1.445,z+.95),(1.34,-1.445,z+2.25),(.42,-1.445,z+2.25)],'mirror')
        for r in((.40,.42,.93,2.27),(1.34,1.36,.93,2.27),(.42,1.34,.93,.95),(.42,1.34,2.25,2.27)): box(r[0],-1.466,z+r[2],r[1],-1.440,z+r[3],'goldp')
        tube([(.22,-1.36,z+.95),(.22,-.24,z+.95),(1.52,-.24,z+.95)],.018,'goldp',12)
        for p in((.16,-1.30),(.16,-.32),(.30,-.17),(1.46,-.17)): tube([(p[0],p[1],z+.95),(.22 if p[0]<.2 else p[0],p[1] if p[0]<.2 else -.24,z+.95)],.010,'goldp',8)
        box(.13,-1.46,z,.16,-.14,z+.09,'goldp'); box(.13,-.17,z,1.62,-.14,z+.09,'goldp')
        for zz in(z+1.05,z+1.17,z+1.29): cyl((0,0,0),.028,.008,'goldp',20,M=Matrix.Translation((1.655,-1.40,zz))@Matrix.Rotation(-math.pi/2,4,'Y')); 
        # sliding doors parked open
        for a,b in((y0-.17,y0+.03),(y1-.03,y1+.17)): box(1.69,a,z+.01,1.712,b,z+2.45,'gold')
        box(1.735,y1+.115,z+1.0,1.742,y1+.185,z+1.28,'steel'); box(1.738,y1+.14,z+1.15,1.745,y1+.16,z+1.17,'led'); box(1.60,y0,z-.01,1.76,y1,z+.004,'goldp')
glasslift()
# --- glass and walnut staircase
R=F4/26; TR=.2825; GO=-3.17
SX0,SX1=.10,1.32
def tread(x0,y0,x1,y1,zt,grain):
    box(x0,y0,zt-.065,x1,y1,zt,'walnut',grain)
for i in range(17):
    y=GO-TR*i; zt=R*(i+1); tread(SX0,y-TR-.025,SX1,y,zt,'x'); box(SX0+.12,y-TR*.5-.012,zt-.071,SX1-.1,y-TR*.5+.012,zt-.066,'led')
LY=GO-TR*17; zl=R*18; box(SX0,-9.30,zl-.09,1.50,LY-.0,zl,'walnut','x'); box(SX0+.1,-9.2,zl-.096,1.4,-9.17,zl-.091,'led')
TX=.272
for i in range(7):
    x=1.50+TX*i; zt=zl+R*(i+1); tread(x,-9.30,x+TX+.025,-8.06,zt,'y'); box(x+TX*.5-.012,-9.2,zt-.071,x+TX*.5+.012,-8.16,zt-.066,'led')
sx=SX1+.012
rail((sx,GO+.02),(sx,LY),R*.3,1.05,skew=R*17,shoe='goldp',shoeh=.05,pan=1.2); rail((sx,LY),(sx,-8.04),zl,1.05,pan=2,shoe='goldp',shoeh=.05); rail((sx,-8.045),(1.5,-8.045),zl,1.05,pan=2,shoe='goldp',shoeh=.05); rail((1.5,-8.045),(1.5+TX*7+.02,-8.045),zl+R*.3,1.05,skew=R*7.4,shoe='goldp',shoeh=.05,pan=1.0); rail((3.44,-8.045),(3.74,-8.0),F4,1.07,pan=2)
# --- back staircase: from below, 3rd to 4th floor and on to the roof
BX0,BX1,BM,BF,BB=.10,2.42,1.26,-27.90,-24.03   # sides, middle, front edge, back wall
def prismx(x0,x1,P,m,uvs=None):
    """solid across the stair width from a side outline of (y,z) points"""
    n=len(P); v=[(x0,y,z) for y,z in P]+[(x1,y,z) for y,z in P]; add(m,v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],None)
def flight(x0,x1,ya,d,z0,n,wall_side):
    """n steps from ya in direction d, first tread one riser above z0"""
    t=.27
    for i in range(n):
        y0,y1=ya+d*t*i,ya+d*t*(i+1); zt=z0+R*(i+1); lo,hi=min(y0-d*.022,y1),max(y0-d*.022,y1)
        box(x0,lo,zt-.034,x1,hi,zt,'calacatta','x'); a_,b_=sorted((y0,y0+d*.02)); box(x0,a_,zt-R,x1,b_,zt-.034,'calawall')
        a_,b_=sorted((y0-d*.012,y0-d*.003)); box(x0+.06,a_,zt-.046,x1-.06,b_,zt-.036,'led'); a_,b_=sorted((y0+d*.028,y0+d*.040)); box(x0+.04,a_,zt-.002,x1-.04,b_,zt+.0012,'goldp')
    ye=ya+d*t*n; prismx(x0,x1,[(ya,z0),(ye,z0+R*n),(ye,z0+R*n-.20),(ya+d*.02,z0-.20)],'plaster')
    x=x0+.07 if wall_side<0 else x1-.07; tube([(x,ya,z0+R+.90),(x,ye,z0+R*n+.90)],.021,'goldp',14)
    for k in range(4): f=(k+.5)/4; y=ya+(ye-ya)*f; z=z0+R+(R*(n-1))*f+.90; tube([(x,y,z-.02),(x,y,z-.07),(x0 if wall_side<0 else x1,y,z-.07)],.009,'goldp',8)
for z in(-F4,0,F4):
    flight(BX0,BM-.05,BF,1,z,12,-1); flight(BM+.05,BX1,-24.66,-1,z+13*R,12,1)
    box(BX0,-24.66,z+13*R-.18,BX1,BB,z+13*R,'calacatta','x'); box(BX0,-24.672,z+13*R-.05,BX1,-24.66,z+13*R-.036,'goldp'); a=z+13*R
    rail((BM-.022,BF+.05),(BM-.022,-24.68),z+R*.45,1.0,skew=R*12,shoe='goldp',shoeh=.05,pan=1.1); rail((BM+.022,-24.68),(BM+.022,BF+.05),a+R*.45,1.0,skew=R*12,shoe='goldp',shoeh=.05,pan=1.1); tube([(BM-.03,-24.64,a+.98),(BM+.03,-24.64,a+.98)],.02,'goldp',10)
for z in(0,F4):
    box(BX0,-28.33,z-.20,BX1,BF+.002,z+.001,'calacatta','x'); box(.24,-28.47,z-.20,2.28,-28.33,z+.0012,'nero'); box(BX0,BF-.012,z-.2,BX1,BF+.004,z-.012,'calawall')
    wall('x',-28.33,0,2.5,z,H if z==0 else TOP,.1); op('x',-28.33,.24,2.28,z,z+2.95); a_,b_=.24,2.28
    for d in(-1,1):   # black marble portal with a gold edge
        f0,f1=-28.33+d*.06,-28.33+d*(.135 if d<0 else .13)
        for q in((a_-.16,a_,z,z+3.11),(b_,b_+.16,z,z+3.11),(a_,b_,z+2.95,z+3.11)): wb('x',f0,f1,*q,'nero')
        for q in((a_-.012,a_+.0,z,z+2.95),(b_,b_+.012,z,z+2.95),(a_,b_,z+2.95,z+2.962)): wb('x',f0,f1+d*.004,*q,'goldp')
    for q in((a_,a_+.02,z,z+2.95),(b_-.02,b_,z,z+2.95),(a_+.02,b_-.02,z+2.93,z+2.95)): wb('x',-28.43,-28.23,*q,'nero')
    glazing('y',0,-25.05,-24.15,z+13*R+.35,z+13*R+(2.95 if z==0 else 3.6),1.,None,w=.045)
for z in(0,F4): liftface('x',-28.44,-1,2.9,4.2,z)
WT=TOP+3.0   # stair head on the roof, closed with a skylight
wall('y',0,-28.33,-23.95,TOP,WT,.1); wall('y',2.5,-28.33,-23.95,TOP,WT,.08); wall('x',-23.95,0,2.5,TOP,WT); wall('x',-28.33,0,2.5,TOP,WT,.1); op('x',-28.33,1.36,2.26,TOP+.30,TOP+2.5); box(1.36,-28.36,TOP+.3,2.26,-28.31,TOP+2.5,'walnut','z')
for q in((-.1,-28.43,2.6,-28.23),(-.1,-24.05,2.6,-23.87),(-.1,-28.43,.1,-23.87),(2.42,-28.43,2.6,-23.87)): box(q[0],q[1],WT,q[2],q[3],WT+.1,'bronze')
for i in range(1,4): y=-28.23+4.18*i/4; box(0,y-.03,WT+.02,2.5,y+.03,WT+.1,'bronze')
quad([(.1,-28.23,WT+.09),(2.42,-28.23,WT+.09),(2.42,-24.05,WT+.09),(.1,-24.05,WT+.09)],'glassw')
line('y',BX0,1,-28.23,-24.03,-4.2,WT,'marble:calawall',None); line('y',BX1,-1,-28.23,-24.03,-4.2,WT,'marble:calawall',None)
line('x',BB+.0,-1,.10,2.42,-4.2,WT,'flute:walnut',None)
