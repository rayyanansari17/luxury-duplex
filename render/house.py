import sys; from parts import *
loadlib(); T0=0
ROYAL={'*':'royalm'}
def recolour(name,src,ramp,rough=None,wood=None):
    """new colour for a library fabric, keeping its photographed detail"""
    o=LIBC[src]
    for i,m in enumerate(o.data.materials):
        im=[n.image for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and any(l.to_socket.name in('Base Color','A','Color') or l.to_node.type in('MIX','PRINCIPLED') and l.to_socket.name=='Base Color' for l in n.outputs[0].links)] if m.use_nodes else []
        if im: yield i,m,im[0]
# royal carved sofa in ivory damask with gilded wood
def mk_royal(name,a,b,gold=True):
    m=[x for x in LIBC['royal'].data.materials][0]; m2=m.copy(); m2.name=name; nt=m2.node_tree; p=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]; l=p.inputs['Base Color'].links[0]; src=l.from_socket; n=lambda t:nt.nodes.new(t); L_=nt.links.new
    sp=n('ShaderNodeSeparateColor'); L_(src,sp.inputs[0]); d=n('ShaderNodeMath'); d.operation='SUBTRACT'; L_(sp.outputs[0],d.inputs[0]); L_(sp.outputs[2],d.inputs[1]); k=n('ShaderNodeMapRange'); L_(d.outputs[0],k.inputs[0]); k.inputs[1].default_value=.0; k.inputs[2].default_value=.05
    r=n('ShaderNodeMapRange'); L_(sp.outputs[0],r.inputs[0]); r.inputs[1].default_value=.09; r.inputs[2].default_value=.42; c=n('ShaderNodeMix'); c.data_type='RGBA'; c.inputs[6].default_value=(*a,1); c.inputs[7].default_value=(*b,1); L_(r.outputs[0],c.inputs[0])
    w=n('ShaderNodeMix'); w.data_type='RGBA'; L_(k.outputs[0],w.inputs[0]); L_(c.outputs[2],w.inputs[6]); w.inputs[7].default_value=(.72,.47,.20,1); L_(w.outputs[2],p.inputs['Base Color'])
    for q in('Metallic','Roughness'):
        for x in list(p.inputs[q].links): nt.links.remove(x)
    L_(k.outputs[0],p.inputs['Metallic']); ro=n('ShaderNodeMapRange'); L_(k.outputs[0],ro.inputs[0]); ro.inputs[3].default_value=.72; ro.inputs[4].default_value=.30; L_(ro.outputs[0],p.inputs['Roughness']); MAT[name]=m2
for nm in('sofa','table','vases'):   # tame pure white fabric and lacquer so detail survives in sunlight
    for m in LIBC[nm].data.materials:
        for n in (m.node_tree.nodes if m.use_nodes else ()):
            if n.type=='BSDF_PRINCIPLED':
                i=n.inputs['Base Color']
                if not i.links and min(i.default_value[:3])>.55: i.default_value=(.66,.62,.56,1) if nm=='sofa' else (.70,.68,.65,1)
mk_royal('royal_ivory',(.56,.47,.34),(.80,.74,.63)); mk_royal('royal_green',(.018,.085,.060),(.42,.36,.20))
def out3(): pass
# ================= 3rd floor =================
GRP[0]='f3'
# drawing room, double height
box(.10,-8.01,-.02,8.57,-1.63,.001,'calacatta','y')
line('y',.10,1,-9.31,-1.63,0,TOP,'marble:calawall',None); line('y',8.57,-1,-7.95,-1.63,0,H,'flute:walnut','nero'); line('x',-7.91,1,6.5,8.57,0,H,'bois'); line('x',-7.95,1,.1,3.64,0,2.55,'tex:verde',None); line('y',3.76,1,-9.31,-7.95,0,2.55,'flute:walnut'); line('x',-9.31,1,.1,4.63,0,H,'paint'); line('x',-9.31,1,.1,3.7,F4,TOP,'paint',None); box(.08,-8.07,2.55,3.76,-7.94,2.58,'goldp')
box(.10,-9.39,TOP-.02,8.62,-1.59,TOP+.05,'ceil')
for r in((.1,-2.35,8.62,-1.59),(.1,-9.39,8.62,-7.3),(.1,-7.3,1.7,-2.35),(7.85,-7.3,8.62,-2.35)): box(r[0],r[1],TOP-.26,r[2],r[3],TOP-.2,'ceil')
for r in((1.7,-2.41,7.85,-2.38),(1.7,-7.27,7.85,-7.24),(1.6,-7.3,1.63,-2.35),(7.92,-7.3,7.95,-2.35)): box(r[0],r[1],TOP-.19,r[2],r[3],TOP-.18,'led')
for r in((1.68,-2.37,7.87,-2.35),(1.68,-7.3,7.87,-7.28),(1.68,-7.3,1.70,-2.35),(7.85,-7.3,7.87,-2.35)): box(r[0],r[1],TOP-.265,r[2],r[3],TOP-.15,'goldp')
for x in(1.0,2.6,4.2,5.8,7.4): downlight(x,-1.97,TOP-.26,60,spot=50); downlight(x,-7.65,TOP-.26,60,spot=50)
CH=(4.95,-4.75); grand_chandelier(*CH,TOP-.02,3.05)
rug(4.95,-4.75,4.7,3.7,'rug_ivory'); 
put('sofa',4.95,-2.62,0,0,.98,{'44':'v_mustard','*':'v_ivory'} if 0 else None)
put('curve',2.55,-4.75,0,90,1.02,{'elvet':'v_emerald','abric':'v_emerald','*':'v_emerald'}); put('lounge',4.15,-6.75,0,180-12,1.0,{'abric':'v_teal','heen':'v_teal'}); put('lounge',5.75,-6.75,0,180+12,1.0,{'abric':'v_teal','heen':'v_teal'})
drum(4.75,-4.6,0,.56,.36); drum(5.55,-5.05,0,.34,.46,'nero'); vasefl(4.75,-4.55,.36,'goldp',.20,('p_white','p_blush'),.13); lathe((5.55,-5.05,.46),[(0,.01),(.10,.01),(.15,.05),(.155,.05),(.10,.0),(0,0)],'goldp',40)
for x in(3.25,6.65): cyl((x,-2.45,0),.19,.02,'goldp',32); cyl((x,-2.45,0),.016,.56,'goldp',12); cyl((x,-2.45,.55),.24,.022,'nero',40); lamp(x,-2.45,.572,.60,'ceramic',18.)
console('x',-7.91,1,7.55,1.5); frameart('x',-7.9,1,7.55,1.35,1.25,1.65,'emerald'); lamp(7.05,-7.70,.84,.58,'v_emerald',14.); vasefl(8.0,-7.70,.84,'goldp',.18,('p_white',),.10)
frameart('y',8.53,-1,-6.55,1.15,1.35,1.75,'moon'); bigpot(7.75,-2.45,0,'oak_s',.62,.24,.5,'ceramic'); bigpot(8.15,-5.55,0,'bush1',.62,.20,.44,'goldp')
# planting bed under the floating stairs
box(.10,-7.95,0,1.36,-3.6,.10,'nero'); box(.16,-7.9,.10,1.30,-3.66,.105,'soil')
for i in range(46): lathe((random.uniform(.25,1.25),random.uniform(-7.8,-3.75),.10),[(0,-.01),(.05,.0),(.06,.02),(.03,.045),(0,.05)],'white',10,sx=random.uniform(.6,1.4),sy=random.uniform(.6,1.3))
for i,(k,s) in enumerate((('fern',.62),('caladium',.62),('fern',.75),('caladium',.80),('fern',.95),('caladium',1.0),('fern',1.1))): put(k,.45+.42*(i%2),-4.35-.55*i,.0,i*77,s)
bigpot(2.7,-7.45,0,'oak_s',.72,.20,.42,'ceramic')
dress('x',-1.86,1.45,8.45,.02,H-.06,'drapeA',.62,side=-1); 
# foyer and living hall
G='calacatta'
room(4.71,10.36,-9.5,-15.81,0,H,N=None,S=None,E='bois',W=None,floor=G,ceil='tray'); line('x',-15.81,1,6.46,10.36,0,H,'marble:emperador','nero'); line('y',4.71,1,-15.81,-11.05,0,H,'bois')
box(3.7,-9.5,-.02,10.36,-8.0,.001,G,'y'); box(3.05,-10.97,-.02,4.71,-9.31,.0012,G,'y'); box(3.76,-9.5,H-.02,10.36,-8.0,H+.05,'ceil'); box(3.05,-10.97,H-.02,4.71,-9.31,H+.05,'ceil')
line('x',-8.11,-1,6.55,10.36,0,H,'bois'); line('y',10.36,-1,-9.5,-8.11,0,H,'bois'); line('y',6.35,-1,-10.62,-8.0,0,H,'bois'); line('y',6.55,1,-10.62,-8.11,0,H,'marble:calawall','nero'); line('x',-10.62,-1,6.35,6.55,0,H,'tex:nero',None); line('x',-7.91,1,6.35,6.5,0,H,'paint'); line('y',4.55,-1,-9.31,-9.3,0,H,'paint'); line('y',3.05,1,-10.97,-9.47,0,H,'bois'); line('x',-10.97,1,3.05,4.63,0,H,'bois')
for x in(7.3,8.5,9.7): downlight(x,-8.8,H-.02,26); 
for x in(4.2,5.4): downlight(x,-8.7,H-.02,26); downlight(3.9+.6*(x>5),-10.2,H-.02,18)
# mirror photo spot
MY=-9.36
put('royal',7.08,MY,0,90,.98,{'*':'royal_ivory'})
n=60; e=[(6.60,MY+.86*math.cos(6.283*i/n),1.98+.86*1.0*math.sin(6.283*i/n)) for i in range(n)]
add('mirror',e,[tuple(range(n))],None)
for r_,k in((.90,.030),(.955,.018),(.86,.012)): tube([(6.605+.01*(k>.02),MY+(p[1]-MY)*r_/.86,1.98+(p[2]-1.98)*r_/.86) for p in e],k,'goldp',10,closed=True)
for i in range(40):   # gilded sun rays with leaves around the mirror
    a=6.283*i/40; r0,r1=.97,1.10+.10*(i%2); tube([(6.60,MY+r0*math.cos(a),1.98+r0*math.sin(a)),(6.615,MY+r1*math.cos(a),1.98+r1*math.sin(a))],.0085,'goldp',8); lathe((0,0,0),[(0,-.03),(.018,0),(0,.045)],'goldp',8,M=Matrix.Translation((6.62,MY+r1*math.cos(a),1.98+r1*math.sin(a)))@Vector((0,math.cos(a),math.sin(a))).to_track_quat('Z','Y').to_matrix().to_4x4())
add('ledsoft',[(6.578,MY+1.0*math.cos(6.283*i/n),1.98+1.0*math.sin(6.283*i/n)) for i in range(n)],[tuple(range(n))],None)
urn(6.98,-8.40,0,.92,'goldp',('p_white','p_blush','p_rose'),.27); urn(6.98,-10.34,0,.92,'goldp',('p_white','p_blush','p_rose'),.27); rug(8.6,-9.2,2.3,1.5,'rug_rose')
sconce('y',6.57,1,-8.24,2.1); sconce('y',6.57,1,-10.49,2.1)
# living seating
LX,LY_=8.35,-13.35; rug(LX,LY_,3.9,3.2,'rug_grey'); put('sofa',LX,-11.55,0,0,.96); put('curve',9.75,-13.55,0,-90,.92,{'*':'v_navy'}); put('lounge',6.62,-12.85,0,78,1.02,{'abric':'v_rust','heen':'v_rust'}); put('lounge',6.62,-13.95,0,100,1.02,{'abric':'v_rust','heen':'v_rust'}); put('table',LX-.05,-13.3,0,20,1.05); drum(LX+.55,-13.9,0,.30,.42,'nero'); put('pouf',9.95,-15.0,0,0,1.0,{'*':'v_mustard'},1.7)
small_chandelier(LX,LY_,H-.02,2.45,.62,3); floorlamp(6.75,-11.35); 
line_y=-15.79; wb('x',-15.79,-15.70,6.9,10.1,.32,.62,'walnut','x'); wb('x',-15.70,-15.42,6.9,10.1,.32,.62,'walnut','x'); wb('x',-15.42,-15.415,6.9,10.1,.465,.47,'goldp'); box(6.95,-15.7,.305,10.05,-15.45,.318,'led'); tv('x',-15.79,1,8.5,1.02,2.0); vasefl(7.15,-15.6,.62,'goldp',.26,('p_blush','p_white'),.14); put('vases',9.75,-15.58,.62,60,.55)
dress('y',10.20,-15.3,-11.0,.02,3.12,'drapeT',.6,side=-1); bigpot(9.95,-10.85,0,'bush1',.80,.22,.52,'goldp'); frameart('y',4.73,1,-13.4,1.2,2.2,1.5,'dune'); console('y',4.73,1,-13.4,1.7,m='calawall'); lamp(4.93,-12.85,.84,.58,'ceramic',14.); vasefl(4.93,-13.95,.84,'v_teal',.24,('p_white',),.12)
put('fern',5.05,-11.45,0,0,1.0)
# passage and dining
room(4.71,6.46,-15.81,-19.22,0,H,N=None,S=None,E='bois',W='bois',ceil='flat',down=1.1,dl=18.)
room(4.71,10.36,-19.22,-22.31,0,H,N=None,S='bois',E='bois',W='bois',ceil='tray',dl=20.); line('x',-19.22,-1,6.62,10.36,0,H,'marble:calawall','nero')
frameart('x',-19.245,-1,8.5,1.15,2.2,1.5,'tide'); sconce('x',-19.245,-1,7.0,1.9); sconce('x',-19.245,-1,10.0,1.9)
DX,DY=8.15,-20.70; rug(DX,DY,3.7,2.2,'rug_ivory')
lathe((DX,DY,0),[(0,.715),(1.0,.715),(1.03,.725),(1.03,.745),(1.0,.757),(0,.757)],'calawall',80,sx=1.32,sy=.56)
for s in(-1,1):
    for i in range(26): a=6.283*i/26; cyl((DX+s*.72+.21*math.cos(a),DY+.21*math.sin(a),.02),.022,.695,'goldp',12,cap=False)
    cyl((DX+s*.72,DY,0),.25,.02,'goldp',40); cyl((DX+s*.72,DY,.02),.195,.69,'bronze',40)
for i,x in enumerate((-.85,0,.85)): chair(DX+x,DY-.72,0,'v_emerald'); chair(DX+x,DY+.72,180,'v_emerald')
chair(DX-1.62,DY,-90,'v_emerald'); chair(DX+1.62,DY,90,'v_emerald')
for x in(-.62,.42): put('place',DX+x+.1,DY,.757,90,.70)
linear_chandelier(DX,DY,H-.02,1.72,1.7); bouquet(DX,DY,.90,.15,('p_white','p_blush'),40); lathe((DX,DY,.757),[(0,.01),(.10,.01),(.13,.06),(.135,.06),(.11,0),(0,0)],'goldp',40)
dress('y',10.22,-21.7,-19.85,.02,3.0,'drapeA',.42,side=-1)
# namaz room, facing the west wall
def geom_images():
    import os
    f='/home/claude/duplex/art/jali.png'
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
    g_='/home/claude/duplex/art/mat.png'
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
simple('carpetg',(.030,.085,.055),.95,nz=4,bs=400,bst=.5)
room(6.62,10.36,-15.97,-19.06,0,H,N='bois',S='bois',E='paint',W='paint',floor='carpetg',ceil='tray',dl=18.)
QY=-17.98; W0=6.64
def archpts(w,h,z0=.0,n=24):
    p=[]
    for i in range(n+1): t=i/n; p.append((-w/2+w/2*t,z0+h*.60+h*.40*(.86*(1-(1-t)**2.3)+.14*t**5)))
    return [(-w/2,z0)]+p+[(-q,z) for q,z in p[::-1][1:]]+[(w/2,z0)]
A1=archpts(1.25,2.75); add('verde',[(W0+.004,QY+a,z) for a,z in A1],[tuple(range(len(A1)))],None)
A2=archpts(1.02,2.52); add('niche',[(W0+.012,QY+a,z) for a,z in A2],[tuple(range(len(A2)))],None); add('jali',[(W0+.04,QY+a,z) for a,z in A2],[tuple(range(len(A2)))],[[((a+.51)/.51,z/.51) for a,z in A2]])
for A_,r_ in((A1,.028),(A2,.016)): tube([(W0+.03,QY+a,z) for a,z in A_],r_,'goldp',12)
for s in(-1,1): line('y',W0,1,QY+s*.74,QY+s*(1.02 if s>0 else 1.05),.0,3.4,'flute:walnut',None)
for i in range(3):
    for j in range(4):
        x=8.0+i*.0+1.28*i; y=-16.42-.76*j
        if x<10: quad([(x+.62,y-.34,.012),(x+.62,y+.34,.012),(x-.62,y+.34,.012),(x-.62,y-.34,.012)][0:4],'matimg',((0,0),(1,0),(1,1),(0,1)))
M=L(7.25,QY); 
for s in(-1,1):
    box(-.012,-.13,-.20,.012,.13,.24,'walnut','z',M=M@Matrix.Translation((0,0,.185))@Matrix.Rotation(math.radians(s*38),4,'Y')); box(-.10,-.09,0,.10,.09,.022,'v_ivory',M=M@Matrix.Translation((s*.095,0,.355))@Matrix.Rotation(math.radians(-s*14),4,'Y')); box(-.105,-.095,-.006,.105,.095,0,'verde',M=M@Matrix.Translation((s*.095,0,.355))@Matrix.Rotation(math.radians(-s*14),4,'Y'))
for y0 in(-18.95,): pass
wardrobe_b=lambda:None
wb('x',-19.05,-18.80,8.9,10.2,.0,2.3,'walnutd'); 
for k in range(6): wb('x',-19.03,-18.74,8.92,10.18,.05+k*.37,.075+k*.37,'walnut'); wb('x',-19.02,-19.01,8.95,10.15,.055+k*.37-.012+.37-.03,.06+k*.37-.012+.37-.025,'led')
r_=random.Random(6)
for k in range(5):
    x=8.96
    while x<10.1: w=r_.uniform(.025,.05); hh=r_.uniform(.20,.28); wb('x',-19.0,-18.82,x,x+w*.94,.076+k*.37,.076+k*.37+hh,r_.choice(['verde','emperador','nero','v_navy','v_rust','walnutd'])); x+=w+(.12 if r_.random()<.06 else 0)
dress('y',10.22,-18.3,-16.9,.3,2.86,'drapeA',.36,side=-1); small_chandelier(8.6,-17.5,H-.02,2.75,.40,2)
# kitchen, store, utility
room(7.03,10.36,-22.47,-26.05,0,H,N='paint',S='paint',E='paint',W='paint',ceil='tray',dl=22.)
def cab(ax,c,d,a,b,z0,z1,dep,m,n=None,hor=False):
    a,b=min(a,b),max(a,b); wb(ax,c,c+d*(dep-.02),a,b,z0,z1,m); n=n or max(1,round((b-a)/.55)); w=(b-a)/n
    for i in range(n): wb(ax,c+d*(dep-.02),c+d*dep,a+w*i+.002,a+w*(i+1)-.002,z0+.002,z1-.002,m,'z'); 
    wb(ax,c+d*(dep-.018),c+d*(dep+.002),a,b,z1-.03 if z0<1 else z0,z1-.022 if z0<1 else z0+.008,'goldp')
cab('y',10.35,-1,-25.95,-22.55,.10,.86,.60,'walnut'); wb('y',9.80,10.35,-25.95,-22.55,0,.10,'black'); wb('y',9.72,10.355,-26.03,-22.49,.86,.90,'calawall'); wb('y',10.33,10.352,-26.03,-24.42,.90,2.05,'calawall'); 
cab('y',10.35,-1,-24.98,-24.45,2.05,3.38,.36,'white'); cab('y',10.35,-1,-26.03,-25.98,2.05,3.38,.36,'white')
put('cooker',9.93,-25.48,0,180,.98,sz=.9); put('hood',10.10,-25.48,1.72,180,.86); put('pots',9.98,-25.3,.90,200,.85); put('kettle',9.98,-25.78,.92,140,.9); put('board',10.02,-24.75,.90,80,.8); put('utensils',10.30,-24.75,1.3,180,.9)
box(9.86,-23.95,.905,10.22,-23.3,.908,'steel'); lathe((10.04,-23.62,.90),[(.0,-.15),(.22,-.15),(.25,.0),(.27,.006)],'steel',32,sy=1.1); tube([(10.27,-23.62,.90),(10.27,-23.62,1.25),(10.22,-23.62,1.31),(10.06,-23.62,1.31),(10.05,-23.62,1.24)],.014,'goldp',12); vasefl(10.18,-22.85,.90,'ceramic',.18,('p_yellow','p_white'),.10)
cab('y',7.04,1,-23.85,-22.52,.05,2.5,.66,'charcoal',2); cab('y',7.04,1,-23.85,-22.52,2.52,3.38,.66,'walnut',2); 
for y in(-23.22,-23.14): box(7.71,y-.01,.7,7.745,y+.01,1.9,'steel')
cab('y',7.04,1,-26.0,-24.95,.05,3.38,.62,'walnut',2); put('microwave',7.40,-25.48,1.35,0,.85); box(8.22,-24.88,.0,8.80,-23.62,.10,'black'); cab('y',8.20,1,-24.9,-23.6,.10,.86,.62,'white',3); box(8.13,-24.98,.86,8.89,-23.52,.92,'calawall'); 
for y in(-23.9,-24.6): inst(BL,'b',Tm(8.5,y,1.9,0,.1)); lathe((8.5,y,1.75),[(.02,.24),(.12,.10),(.13,.0)],'goldp',36); lathe((8.5,y,1.75),[(0,.03),(.11,.02)],'bulb',24); tube([(8.5,y,1.98),(8.5,y,H-.2)],.004,'black',6); light('SPOT',(8.5,y,1.74),30,.08,spot=110)
lathe((8.5,-24.25,.92),[(0,.01),(.13,.02),(.19,.08),(.195,.08),(.14,0),(0,0)],'goldp',40)
for i in range(7): a=i*2.4; lathe((8.5+.08*math.cos(a),-24.25+.08*math.sin(a),.96),[(0,-.035),(.03,-.02),(.037,0),(.03,.022),(0,.032)],('v_rust','p_yellow','p_peach')[i%3],16)
box(9.99,-25.9,2.035,10.3,-24.45,2.045,'led'); 
room(4.71,6.87,-22.47,-26.05,0,H,ceil='flat',down=1.5,dl=16.)
for (ax,c,d,a,b) in(('y',4.72,1,-26.0,-22.6),('x',-26.04,1,5.2,6.8)):
    for k in range(6): wb(ax,c,c+d*.40,a,b,.12+k*.45,.145+k*.45,'walnut')
    for x in np.arange(a+.02,b,.8): wb(ax,c,c+d*.40,x-.012,x+.012,0,2.6,'walnut','z')
    for k in range(6):
        x=a+.12
        while x<b-.1:
            r0=random.uniform(.04,.075); hh=random.uniform(.12,.28); y=c+d*.2; p=(x,y) if ax=='x' else (y,x); m=random.choice(['ceramic','glass','ceramic','walnutd','steel']); cyl((*p,.147+k*.45),r0,hh,m if m!='glass' else 'v_mustard',18); cyl((*p,.147+k*.45+hh),r0*1.02,.02,random.choice(['goldp','walnut','white']),18); x+=r0*2+random.uniform(.03,.12)
room(4.71,10.36,-26.21,-28.23,0,H,ceil='flat',floor='stone',down=1.7,dl=18.)
for i,x in enumerate((9.95,9.3)): box(x-.3,-28.2,0,x+.3,-27.62,.86,'white'); cyl((0,0,0),.20,.03,'chrome',40,M=Matrix.Translation((x,-27.62,.44))@Matrix.Rotation(-math.pi/2,4,'X')); cyl((0,0,.02),.155,.02,'nero',40,M=Matrix.Translation((x,-27.62,.44))@Matrix.Rotation(-math.pi/2,4,'X')); box(x-.28,-27.618,.72,x+.28,-27.612,.83,'charcoal')
box(8.95,-28.21,.88,10.34,-27.58,.92,'calawall'); cab('x',-28.22,1,8.95,10.34,1.6,2.6,.36,'white'); cab('x',-28.22,1,7.0,8.9,.1,.86,.6,'white'); box(6.98,-28.22,.86,8.93,-27.58,.90,'calawall'); lathe((7.6,-27.9,.90),[(0,-.18),(.22,-.18),(.25,0),(.27,.006)],'steel',32); tube([(7.6,-28.12,.9),(7.6,-28.12,1.2),(7.6,-27.95,1.24)],.012,'steel',10)
# bedrooms
def bed(x,y,rot,z,vel,throw,s=1.,lampside=True,width=4.2,head=1.75):
    M=L(x,y,rot,z); q=put('bed',*(M@Vector((0,-1.36,0))).xy,z,rot,s,{'WoodFurn':'bedwood'}); 
    GRP.append('f'); GRP.pop()
    w=width
    def B(a0,b0,c0,a1,b1,c1,m,g=None): box(a0,b0,c0,a1,b1,c1,m,g,M=M)
    B(-w/2,-.03,0,w/2,0,2.95,'walnutd'); n=int((w/2-1.32)/.052)
    for sg in(-1,1):
        for i in range(n): xx=sg*(1.32+(w/2-1.32)*(i+.5)/n); B(xx-.0165,-.052,0,xx+.0165,-.03,2.95,'walnut','z')
        B(sg*1.315-.006,-.056,0,sg*1.315+.006,0,2.95,'goldp')
    B(-1.3,-.035,head+.02,1.3,-.03,2.95,'calawall'); B(-1.3,-.045,head+.005,1.3,-.03,head+.02,'ledsoft')
    k=14; ww=2.6/k
    for i in range(k): rbox((-1.3+ww*(i+.5),-.075,(.30+head)/2),(ww*.995,.12,head-.30),.045,vel,M)
    for sg in(-1,1):
        p=M@Vector((sg*1.32,-.28,0)); put('night',p.x,p.y,z,rot,.92,{'WoodFurn':'bedwood'}); p=M@Vector((sg*1.32,-.26,1.30)); 
        tube([(p.x,p.y,z+3.3),(p.x,p.y,z+1.48)],.003,'goldp',6); lathe((p.x,p.y,z+1.22),[(.02,.26),(.05,.22),(.10,.10),(.115,.0)],'goldp',36); lathe((p.x,p.y,z+1.22),[(0,.02),(.095,.012)],'bulb',30); light('SPOT',(p.x,p.y,z+1.2),14.,.08,spot=120); light('POINT',(p.x,p.y,z+1.0),5.,.08)
    for (dx,dy,m,ss,tl) in((-.45,-.42,vel,.52,24),(.45,-.42,vel,.52,24),(0,-.55,throw,.42,28)): rbox((0,0,ss/2),(ss*(1.3 if dx==0 else 1),.15,ss*(.7 if dx==0 else 1)),.06,m,M@Tm(dx,dy-.02,.60,0,1,-tl),puff=.02)
    rbox((0,-2.05,.555),(1.86,.62,.05),.022,throw,M); 
    for sg in(-1,1): rbox((sg*.925,-2.05,.42),(.045,.62,.30),.02,throw,M)
    rbox((0,-2.86,.42),(1.45,.46,.12),.05,vel,M); 
    for sx in(-1,1):
        for sy in(-1,1): tube([tuple(M@Vector((sx*.62,-2.86+sy*.16,.37))),tuple(M@Vector((sx*.66,-2.86+sy*.19,0)))],.013,'goldp',10)
room(.10,4.55,-11.13,-15.73,0,H,N='paint:warmgrey',S='bois',E='bois',W='bois',floor='oakfloor',skirt='white')
bed(2.1,-11.14,0,0,'v_taupe','v_rust',.98,width=3.9); rug(2.1,-13.4,3.1,2.4,'rug_ivory'); small_chandelier(2.2,-13.4,H-.02,2.75,.42,2); dress('y',.27,-14.6,-12.35,.02,2.98,'drapeA',.42,side=1); wardrobe('y',4.53,-1,-15.1,-12.6,0,2.75,.55,seed=2); tv('x',-15.71,1,.95,1.15,1.15); put('lounge',.95,-14.9,0,140,1.,{'abric':'v_teal','heen':'v_teal'}); 
def master(z,vel,throw,rg,artn,wall_,dr):
    room(.10,4.55,-17.55,-22.31,z,TOP-F4 if z else H,N='paint:'+wall_,S='bois',E='bois',W='bois',floor='oakfloor'); bed(1.95,-17.56,0,z,vel,throw,1.,width=3.65); rug(2.05,-19.95,3.3,2.5,rg,z); small_chandelier(2.2,-20.0,z+3.64,z+2.75,.46,2); dress('y',.27,-21.3,-19.15,z+.02,z+2.98,dr,.42,side=1); put('curve',1.25,-21.55,z,25,.62,{'*':vel}); drum(2.25,-21.35,z,.22,.46,'nero'); wb('y',4.10,4.52,-21.9,-19.8,z+.38,z+.62,'walnut','y'); box(4.12,-21.85,z+.365,4.45,-19.85,z+.378,'led'); tv('y',4.53,-1,-20.85,z+1.05,1.6); vasefl(4.3,-19.98,z+.62,'goldp',.2,('p_white','p_blush'),.11); put('fern',.55,-18.9,z,0,.0001)
    room(2.58,4.55,-22.47,-25.77,z,H,N='paint',S='paint',E='paint',W='paint',floor='oakfloor',ceil='flat',down=1.2,dl=18.); wardrobe('y',4.53,-1,-25.75,-22.6,z,2.75,.58,seed=3); wardrobe('x',-25.75,1,2.62,3.92,z,2.75,.55,seed=4); wb('y',2.585,2.60,-25.1,-24.2,z+.3,z+2.3,'mirror')
    for r in((-25.12,-25.1,.28,2.32),(-24.2,-24.18,.28,2.32),(-25.1,-24.2,2.3,2.32),(-25.1,-24.2,.28,.30)): wb('y',2.585,2.61,r[0],r[1],z+r[2],z+r[3],'goldp')
    room(.10,2.42,-22.47,-23.87,z,H,N='marble:calawall',S='marble:calawall',E='tex:calawall',W='marble:emperador',floor='calacatta',skirt=None,ceil='flat',down=.9,dl=14.); vanity(1.72,-23.86,180,z,1.0) ; wc(.98 if 0 else 1.05,-22.48,0,z); shower(.12,.95,-22.49,-23.85,z,'E') if 0 else None; shower(.12,.62,-22.49,-23.85,z,'E')
master(0,'v_emerald','v_mustard','rug_ivory','emerald','sage','drapeA')
room(.10,2.97,-15.89,-17.39,0,H,N='marble:calawall',S='marble:calawall',E='tex:calawall',W='marble:verde',floor='calacatta',skirt=None,ceil='flat',down=.95,dl=14.); vanity(2.35,-17.38,180,0,1.05) if 0 else vanity(1.35,-17.38,180,0,1.0); wc(2.55,-17.38,180,0); shower(.12,.72,-15.91,-17.37,0,'E')
room(3.13,4.55,-15.89,-17.39,0,H,N='bois',S='bois',E='bois',W='bois',ceil='flat',down=1.2,dl=16.); frameart('x',-17.37,1,3.85,1.2,.75,1.15,'blush')
room(.10,2.89,-9.47,-10.97,0,H,N='marble:emperador',S='marble:emperador',E='tex:emperador',W='marble:emperador',floor='calacatta',skirt=None,ceil='flat',down=.95,dl=16.); vanity(1.25,-9.48,0,0,1.1,top='nero'); wc(.55,-10.95,180,0) if 0 else wc(.45,-10.22,90-0,0) if 0 else wc(.45,-10.96,180,0)
# sit-out, green entrance and side walkway
GRP[0]='o3'
for r in((1.72,-1.585,XE,YF),(8.75,-8.01,XE,-1.585),(10.56,YB,XE,-8.01),(0,YB,10.56,-28.43)): box(r[0],r[1],-.021,r[2],r[3],-.001,'stone')
HX0,HX1=XE-.50,XE-.09   # planter line along the outer edge
def frontwalk(z,x1,fl):
    """wide green walkway from the lift: broad stone slabs in grass, flowers along the glass"""
    st=random.getstate(); grass(1.80,x1,YF-.44,-1.55,z); random.setstate(st); [random.randint(0,3) for _ in range(42)]   # keeps every flower where it was
    hedge(1.80,XE-.10,YF-.09,YF-.44,z,.52,.40,fl,fl=9)
    n=int((x1-1.95)/1.16)
    for i in range(n): box(1.92+1.16*i,-1.14,z-.001,1.92+1.16*i+1.06,.42,z+.046,'stone','x')
def sidewalk(z,ys=-8.10):
    grass(10.60,XE-.47,ys,YB+.44,z); hedge(XE-.46,XE-.10,ys+.5 if z<1 else ys,-28.6,z,.46,.34,('p_white','p_blush'),fl=7,dens=.85)
    for i in range(int((ys+28.3)/1.02)+1): box(10.90,ys-.10-1.02*i-.92,z,12.36,ys-.10-1.02*i,z+.046,'stone')
def backwalk(z):
    grass(2.55,10.60,-28.47,YB+.44,z); hedge(.3,XE-.12,YB+.42,YB+.10,z,.46,.34,('p_white',),fl=6,dens=.8); box(.05,YB+.44,z,2.55,-28.45,z+.004,'stone')
    for i in range(10): box(2.72+.80*i,-29.98,z,2.72+.80*i+.70,-28.80,z+.046,'stone')
frontwalk(0,8.72,('p_white','p_blush')); sidewalk(0); backwalk(0)
for i in range(int((HX0-8.78)/.142)+3): box(8.78+.142*i,-8.0,.003,8.78+.142*i+.136,YF-.44,.022,'deck','y')
hedge(HX0,HX1,YF-.46,-7.55,0,.62,.42,('p_magenta','p_magenta','p_blush'),fl=14,trees=((12.98,.35,'oak_s',.50),(12.98,-2.65,'oak_s',.55),(12.98,-5.15,'oak_s',.52),(12.98,-7.3,'oak_s',.50)))
def cladding(z):
    line('y',10.56,1,-28.3,-8.11,z,z+H-.02,'tex:stonew',None); line('x',-28.43,-1,.1,10.56,z,z+H-.02,'tex:stonew',None)
    for k in range(1,6): line('y',10.5745,1,-28.3,-8.11,z+.6*k-.004,z+.6*k+.004,'tex:charcoal',None)
    for y in(-8.13,-10.45,-15.65,-16.55,-18.65,-19.45,-22.05,-25.1,-27.4): line('y',10.575,1,y-.02,y+.02,z+.0,z+H-.02,'tex:goldp',None)
    for x in(2.75,4.55,6.7,8.6,10.2): sconce('x',-28.45,-1,x,z+2.0,day=.3)
    for (a,b) in((-16.45,-15.75),(-19.35,-18.75),(-26.6,-25.3)) if z==0 else ((-20.95,-20.1),(-26.6,-25.2)):   # climbing green wall panels
        wb('y',10.578,10.60,a,b,z+.05,z+3.0,'walnutd','z')
        for r in((a,a+.03,z+.05,z+3.0),(b-.03,b,z+.05,z+3.0),(a,b,z+2.97,z+3.0),(a,b,z+.05,z+.08)): wb('y',10.578,10.66,*r,'goldp')
        for k in range(int((b-a)*150)):
            y,zz=random.uniform(a+.12,b-.12),z+random.uniform(.22,2.85); kk=random.choice(('bush1','bush3','bush1')); o=put(kk,10.58,y,zz,0,1.); s=random.uniform(.20,.30); o.matrix_world=Matrix.Translation((10.585,y,zz))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(random.random()*6,4,'Z')@Matrix.Diagonal((s,s,s*.55,1))
            if k%3==0: inst(ROSE[random.choice(('p_white','p_blush'))],'fl',Matrix.Translation((10.585+.17,y,zz))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Scale(random.uniform(.5,.8),4))
cladding(0); cladding(F4)
for i in range(9):
    for x in(11.1,12.0): downlight(x,-9.3-2.25*i,TOP+.045,12,day=.2)
for i in range(5): downlight(1.6+2.1*i,-29.1,TOP+.045,14,day=.2)
for z in(0,F4):
    for y in ((-16.1,-19.05,-25.95) if z==0 else (-20.5,-25.9)): light("SPOT",(11.5,y,z+3.3),60,.05,rot=(0,math.radians(18),0),spot=60,day=.2)
# sit-out lounge: three sofas, two armchairs and the jhula facing the grand door
rug(10.75,-.72,2.9,2.3,'rug_ivory',.022); put('sofa',11.98,-.72,.024,-90,.88); put('lounge',10.10,.30,.024,6,1.04,{'abric':'v_mustard','heen':'v_mustard'}); put('lounge',11.02,.30,.024,-6,1.04,{'abric':'v_mustard','heen':'v_mustard'}); drum(10.62,-.80,.024,.40,.36); vasefl(10.62,-.80,.384,'goldp',.15,('p_white','p_blush'),.10)
rug(10.55,-6.55,3.0,2.6,'rug_ivory',.022); put('sofa',9.36,-6.58,.024,90,.88); put('curve',12.02,-6.35,.024,-90,.84,{'*':'v_emerald'}); drum(10.38,-6.55,.024,.36,.38,'nero'); lathe((10.38,-6.55,.404),[(0,.01),(.10,.01),(.15,.05),(.155,.05),(.10,.0),(0,0)],'goldp',40)

# jhula: carved walnut swing on brass rods
def jhula(x,y,z,rot,top,w=1.55,m='v_ivory'):
    M=L(x,y,rot,z); sh=.46; box(-w/2,-.33,sh-.05,w/2,.33,sh,'walnut','x',M=M); box(-w/2,-.345,sh-.075,w/2,-.33,sh+.005,'goldp',M=M); box(-w/2,.29,sh,w/2,.33,sh+.52,'walnut','x',M=M); 
    for i in range(11): xx=-w/2+.10+(w-.2)*i/10; box(xx-.008,.284,sh+.16,xx+.008,.29,sh+.47,'goldp',M=M)
    tube([(-w/2,.31,sh+.52),(-w*.25,.31,sh+.58),(0,.31,sh+.63),(w*.25,.31,sh+.58),(w/2,.31,sh+.52)],.028,'walnut',12,M=M)
    for s in(-1,1): box(s*(w/2-.03)-.025,-.30,sh,s*(w/2-.03)+.025,-.26,sh+.24,'walnut','z',M=M); box(s*(w/2-.03)-.03,-.32,sh+.24,s*(w/2-.03)+.03,.31,sh+.275,'walnut','y',M=M)
    rbox((0,-.02,sh+.065),(w-.14,.60,.13),.05,m,M,puff=.015)
    for (xx,mm,t) in((-w*.34,'v_emerald',14),(-w*.10,'v_mustard',16),(w*.14,'v_ivory',14),(w*.36,'v_emerald',14)): rbox((0,0,.21),(.42,.13,.42),.055,mm,M@Tm(xx,.14,sh+.12,0,1,-t),puff=.02)
    for sx in(-1,1):
        for sy in(-.24,.26):
            p,q=Vector((sx*(w/2+.035),sy,sh-.03)),Vector((sx*(w/2+.035),sy*.35,top-z)); tube([tuple(p),tuple(q)],.0095,'goldp',10,M=M); d=q-p
            for k in range(9): c=p+d*(k+.6)/9.3; lathe((0,0,0),[(0,-.035),(.016,-.028),(.026,0),(.016,.028),(0,.035)],'goldp',14,M=M@Matrix.Translation(c)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
        box(sx*(w/2+.035)-.03,-.28,sh-.055,sx*(w/2+.035)+.03,.30,sh-.03,'goldp',M=M)
    for sx in(-1,1): box(sx*(w/2+.035)-.06,-.12,top-z-.03,sx*(w/2+.035)+.06,.12,top-z,'goldp',M=M)
jhula(11.92,-3.55,.022,-90,H-.02,1.62)
bigpot(9.12,-5.28 if 0 else -2.42,.022,'bush1',.62,.20,.46,'goldp'); bigpot(9.2,-7.72 if 0 else -.0+.45,.022,'oak_s',.60,.22,.46,'ceramic'); put('caladium',12.25,-4.75,.022,30,.62); put('caladium',12.25,-7.55,.022,80,.62); put('caladium',12.25,-2.35,.022,10,.60)
for i in range(32): box(8.75+.136*i,-8.0,H-.02,8.75+.136*i+.130,YF,H+.04,'deck','y')
box(1.72,-1.55,H-.02,8.75,YF,H+.04,'ceil'); box(10.56,-28.4,H-.02,XE,-8.0,H+.04,'ceil'); box(0,YB,H-.02,XE,-28.4,H+.04,'ceil')
for y in(.2,-1.2,-2.6,-4.2,-5.8,-7.2):
    for x in(9.5,10.8,12.0): downlight(x,y,H-.02,18,day=.25)
for i in range(6): downlight(2.6+1.2*i,-.35,H-.02,18,day=.2)
for i in range(9):
    for x in(11.1,12.1): downlight(x,-9.4-2.2*i,H-.02,11,day=.2)
for i in range(4): downlight(3.4+2.*i,-29.4,H-.02,14,day=.2)
for y in(-10.7,-15.55,-16.62,-18.55,-19.6,-22.0,-22.65,-24.7,-27.3): sconce('y',10.58,1,y,2.05,day=.3)
for y in(-9.6,-12.4,-15.2,-18.0,-20.8,-23.6,-26.4): box(12.99,y-.045,0,13.07,y+.045,1.35,'nero'); box(12.98,y-.03,1.05,12.992,y+.03,1.28,'shade'); light('POINT',(12.90,y,1.17),4.,.05,day=.2)
box(HX0-.012,-7.5,.05,HX0-.006,YF-.5,.06,'led'); box(1.85,YF-.452,.05,8.7,YF-.446,.06,'led')
line('y',8.75,1,-8.01,-1.585,0,H,'tex:stonew',None); line('y',1.72,1,-1.5,0,0,H,'tex:nero',None) if 0 else None
sconce('y',8.768,1,-5.75-.0,2.3,day=.3) if 0 else None
sconce('y',8.768,1,-2.35,2.15,day=.3); sconce('y',8.768,1,-7.75,2.15,day=.3); frameart('y',8.768,1,-6.55,1.35,1.9,1.05,'tide')
for z in(0,F4):
    GRP[0]='rail'
    a_,b_,c_=XE-.03,YF-.03,YB+.03; rail((1.76,b_),(a_,b_),z,1.10,shoe='steel',top='steel',pan=1.4); rail((1.76,.0),(1.76,b_),z,1.10,shoe='steel',top='steel'); rail((a_,b_),(a_,c_),z,1.10,shoe='steel',top='steel',pan=1.5); rail((.0,c_),(a_,c_),z,1.10,shoe='steel',top='steel',pan=1.5); rail((.02,-28.4),(.02,c_),z,1.10,shoe='steel',top='steel')
# back staircase: lights, art and greenery (placed last so nothing else moves)
GRP[0]='bs'
def backstair_dress():
    st=random.getstate()
    for z in(-F4,0,F4):
        a=z+13*R
        for y in(-27.2,-25.9): sconce('y',.125,1,y,z+(y+27.9)/.27*R+R+1.95,7,day=.45); sconce('y',2.395,-1,y,a+(-24.66-y)/.27*R+R+1.95,7,day=.45)
        if z>=0: frameart('x',BB-.03,-1,1.26,a+1.0,1.0,1.35,'moon' if z==0 else 'tide'); light('POINT',(1.26,-24.45,a+2.75),16.,.12,day=.6)
    for z in(0,F4):
        for x in(.75,1.77): downlight(x,-28.12,z+(H if z==0 else TOP-F4)-.02,14,day=.5) if 0 else None
        bigpot(.42,-29.0,z,'bush1',.62,.20,.48,'goldp')
    random.setstate(st)
backstair_dress()
for q in ('Cube','Light','Camera'):
    if q in D.objects: D.objects.remove(D.objects[q])
exec(open('house4.py').read())
exec(open('outside.py').read())
build_walls(); flush()
for (g_,loc,base,sw,op_) in LEAF:
    for o in col(g_).objects: o.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(math.radians(base+sw*op_),4,'Z'); o['leaf']=[*loc,base,sw,op_]
print('lights',len(LIGHTS),'objects',len(D.objects))
bpy.context.scene['em']=[(e.id_data.name if 0 else 0) for e,_ in EM]
for e,st in EM: e.label=f'EM{st}'
for i in list(D.collections):
    if i.name.startswith('P_'): pass
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/duplex/house.blend',compress=False); print('SAVED')
