import os,cv2
def geom_images():
    import os
    f='/home/claude/villa/art/jali.png'
    if not os.path.exists(f):
        S_=1024; im=np.zeros((S_,S_),np.uint8); n=4; c=S_//n
        for i in range(-1,n+1):
            for j in range(-1,n+1):
                for (ox,oy) in((.5,.5),):
                    x,y=(i+ox)*c,(j+oy)*c
                    for rot in(0,45): 
                        q=[(x+.40*c*math.cos(math.radians(rot+45+90*k)),y+.40*c*math.sin(math.radians(rot+45+90*k))) for k in range(4)]; cv2.polylines(im,[np.array(q,np.float32).astype(np.int32)],True,255,11,cv2.LINE_AA)
                    for k in range(8): a=math.radians(45*k); r0,r1=.40*c*.98,(.5*c if k%2==0 else .7072*c); cv2.line(im,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))),255,11,cv2.LINE_AA)
                    q=[(x+.155*c*math.cos(math.radians(22.5+45*k)),y+.155*c*math.sin(math.radians(22.5+45*k))) for k in range(8)]; cv2.polylines(im,[np.array(q,np.float32).astype(np.int32)],True,255,9,cv2.LINE_AA)
        cv2.imwrite(f,im)
    g_='/home/claude/villa/art/mat.png'
    if not os.path.exists(g_):
        W,H_=700,1240; base=(38,72,28); gd=(96,170,205); im=np.full((H_,W,3),base,np.uint8); r=np.random.default_rng(2)
        def fr(d,t,c): cv2.rectangle(im,(d,d),(W-d,H_-d),c,t,cv2.LINE_AA)
        fr(16,8,gd); fr(34,3,(150,200,220)); fr(92,6,gd); fr(104,2,(150,200,220))
        for x in range(64,W-40,38): 
            for y in(63,H_-63): cv2.ellipse(im,(x,y),(13,20),45,0,360,gd,3,cv2.LINE_AA); cv2.circle(im,(x,y),5,(60,60,170),-1,cv2.LINE_AA)
        for y in range(100,H_-80,38):
            for x in(63,W-63): cv2.ellipse(im,(x,y),(13,20),45,0,360,gd,3,cv2.LINE_AA); cv2.circle(im,(x,y),5,(60,60,170),-1,cv2.LINE_AA)
        cx=W//2; pts=[]
        for t in np.linspace(0,1,60): pts.append((150+(cx-150)*t,430-250*math.sin(t*math.pi/2)**1.0*(.55+.45*t**3)))
        arch=pts+[(W-p[0],p[1]) for p in pts[::-1]]; poly=np.array([(150,H_-150)]+arch+[(W-150,H_-150)],np.int32); cv2.fillPoly(im,[poly],(30,50,18),cv2.LINE_AA); cv2.polylines(im,[poly],True,gd,8,cv2.LINE_AA); cv2.polylines(im,[(((poly-np.array([cx,700]))*.93)+np.array([cx,700])).astype(np.int32)],True,(150,200,220),2,cv2.LINE_AA)
        cv2.line(im,(cx,185),(cx,330),gd,3); cv2.ellipse(im,(cx,385),(34,52),0,0,360,gd,5,cv2.LINE_AA); cv2.circle(im,(cx,390),14,(120,220,250),-1,cv2.LINE_AA)
        for k in range(8): a=k*math.pi/4; cv2.ellipse(im,(int(cx+95*math.cos(a)),int(760+95*math.sin(a))),(52,20),math.degrees(a),0,360,gd,4,cv2.LINE_AA)
        cv2.circle(im,(cx,760),34,(60,60,170),-1,cv2.LINE_AA); cv2.circle(im,(cx,760),165,gd,4,cv2.LINE_AA); im=(im*(.9+.2*r.random((H_,W,1)))).clip(0,255).astype(np.uint8); cv2.imwrite(g_,im)
    s=N('jali'); c=s.img(f,s.uv(),data=True); bw=s.n('ShaderNodeRGBToBW'); s.l(c,bw.inputs[0]); p=s.pbr((.86,.62,.30),.2,1.,out=False); t=s.n('ShaderNodeBsdfTransparent'); m=s.n('ShaderNodeMixShader'); s.l(s.math('GREATER_THAN',bw.outputs[0],.4),m.inputs[0]); s.l(t.outputs[0],m.inputs[1]); s.l(p,m.inputs[2]); s.l(m.outputs[0],s.out.inputs[0])
    s=N('matimg'); s.pbr(s.img(g_,s.uv()),.92,Sheen_Weight=.4)
geom_images()
def jali(ax,c,a,b,z0,z1,u=.8): 
    P=[(a,c,z0),(b,c,z0),(b,c,z1),(a,c,z1)] if ax=='x' else [(c,a,z0),(c,b,z0),(c,b,z1),(c,a,z1)]; quad(P,'jali',((0,0),((b-a)/u,0),((b-a)/u,(z1-z0)/u),(0,(z1-z0)/u)))
def archpts(w,h,z0=.0,n=24):
    p=[]
    for i in range(n+1): t=i/n; p.append((-w/2+w/2*t,z0+h*.60+h*.40*(.86*(1-(1-t)**2.3)+.14*t**5)))
    return [(-w/2,z0)]+p+[(-q,z) for q,z in p[::-1][1:]]+[(w/2,z0)]
def cab(ax,c,d,a,b,z0,z1,dep,m,n=None,hor=False):
    a,b=min(a,b),max(a,b); wb(ax,c,c+d*(dep-.02),a,b,z0,z1,m); n=n or max(1,round((b-a)/.55)); w=(b-a)/n
    for i in range(n): wb(ax,c+d*(dep-.02),c+d*dep,a+w*i+.002,a+w*(i+1)-.002,z0+.002,z1-.002,m,'z'); 
    wb(ax,c+d*(dep-.018),c+d*(dep+.002),a,b,z1-.03 if z0<1 else z0,z1-.022 if z0<1 else z0+.008,'goldp')
