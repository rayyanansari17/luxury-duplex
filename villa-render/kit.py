"""Saudi pieces: geometric rugs, sadu weave, palms, majlis sofas, coffee set, mirrors"""
from parts import *
exec(open('/home/claude/villa/helpers.py').read())
loadlib()
for nm in('sofa','table','vases'):
    for m in LIBC[nm].data.materials:
        for n in (m.node_tree.nodes if m.use_nodes else ()):
            if n.type=='BSDF_PRINCIPLED':
                i=n.inputs['Base Color']
                if not i.links and min(i.default_value[:3])>.55: i.default_value=(.66,.62,.56,1)
A_='/home/claude/villa/art/'
marble('crema',(.70,.635,.545),(.44,.35,.25),(.70,.63,.52),size=(1.2,1.2),w1=.020,w2=.05,joint=(.42,.35,.27),jw=.0012,cloud=(.90,.88,.85),rough=.06)
marble('cremaw',(.70,.64,.555),(.42,.33,.24),(.70,.63,.52),size=(50,50),floor=False,jw=0,scale=1.1,w1=.02,w2=.05,cloud=(.90,.88,.85),rough=.10)
marble('greige',(.42,.395,.36),(.30,.27,.23),(.60,.57,.52),size=(.6,1.2),w1=.02,w2=.05,joint=(.24,.22,.20),jw=.0016,rough=.16)
marble('travert',(.70,.61,.49),(.55,.45,.33),(.76,.69,.58),size=(50,50),floor=False,rough=.5,scale=2.4,jw=0,w1=.06,w2=.10,cloud=(.86,.83,.79))
simple('sandw',(.55,.42,.285),.85,nz=1.2,bs=50,bst=.25); simple('sandl',(.63,.51,.37),.85,nz=1.2,bs=50,bst=.2); simple('ivoryw',(.79,.755,.695),.75,nz=1.5,bs=160,bst=.05); simple('sandg',(.52,.41,.28),.95,nz=.8,bs=30,bst=.4); simple('pave',(.45,.365,.27),.7,nz=.9,bs=40,bst=.2)
marble('pavet',(.56,.465,.35),(.44,.35,.25),(.62,.53,.42),size=(.6,1.2),rough=.5,scale=1.6,jw=.005,joint=(.24,.18,.12),w1=.05,w2=.09,cloud=(.86,.84,.80)); simple('greenp',(.040,.085,.065),.6,nz=2); simple('date',(.10,.030,.012),.28,nz=30,Coat_Weight=.5)
def boucle(name,c):
    s=N(name); a=s.noise(s.pos(),190,3,.6).outputs[0]; b=s.noise(s.pos(),2.2,2).outputs[0]; col=s.mix(s.rng(a,.3,.7),tuple(x*.80 for x in c),c); col=s.mix(s.rng(b,.3,.7,0,.10),col,tuple(x*.8 for x in c)); s.pbr(col,.95,nrm=s.bump(a,.55,.004),Sheen_Weight=.25,Sheen_Roughness=.5); return s.m
boucle('v_cream',(.74,.685,.60)); velvet('v_olive',(.085,.115,.060)); velvet('v_burg',(.170,.016,.026)); velvet('v_gold',(.48,.31,.11)); velvet('v_blue',(.030,.080,.190)); velvet('v_sand',(.42,.32,.21),.9,.4)
velvet('drapeS',(.50,.41,.30),.85,.4,300,.2); velvet('drapeG',(.045,.085,.060),.85,.6,300,.2); velvet('drapeB',(.040,.075,.150),.85,.6,300,.2)
glass('glassf',(.90,.93,.91),1.)
def fluted():
    s=N('fluted'); sp=s.n('ShaderNodeSeparateXYZ'); s.l(s.uv(),sp.inputs[0]); g=s.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.12; t=s.n('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(.85,.84,.78,1); tr=s.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.90,.92,.88,1)
    w=s.math('MULTIPLY_ADD',s.math('SINE',s.math('MULTIPLY',sp.outputs[0],420.)),.5,.5); m=s.n('ShaderNodeMixShader'); s.l(s.math('MULTIPLY_ADD',w,.45,.25),m.inputs[0]); s.l(tr.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); m2=s.n('ShaderNodeMixShader'); s.l(s.math('MULTIPLY',w,.16),m2.inputs[0]); s.l(m.outputs[0],m2.inputs[1]); s.l(g.outputs[0],m2.inputs[2]); s.l(m2.outputs[0],s.out.inputs[0])
fluted()
# ------------------------------------------------ painted textiles
def star(im,x,y,r,c,w,fill=None):
    for a in(0,45):
        q=np.array([(x+r*math.cos(math.radians(a+90*k)),y+r*math.sin(math.radians(a+90*k))) for k in range(4)],np.float32)*8
        if fill: cv2.fillPoly(im,[q.astype(np.int32)],fill,cv2.LINE_AA,3)
        if w: cv2.polylines(im,[q.astype(np.int32)],True,c,w,cv2.LINE_AA,3)
def paint_rug(name,W,H_,field,line,border,acc,med):
    f=A_+name+'.png'
    if not os.path.exists(f):
        bgr=lambda c:tuple(int(255*q) for q in c[::-1]); r=np.random.default_rng(len(name)); im=np.full((H_,W,3),bgr(field),np.uint8); B0=190
        c=170
        for i in range(-1,W//c+2):
            for j in range(-1,H_//c+2):
                x=W/2+(i-round(W/c/2))*c; y=H_/2+(j-round(H_/c/2))*c; star(im,x,y,c*.40,bgr(line),5); star(im,x+c/2,y+c/2,c*.20,bgr(line),3); cv2.circle(im,(int(x),int(y)),int(c*.10),bgr(line),3,cv2.LINE_AA)
        if med:
            cx,cy=W/2,H_/2
            for rr,fc in((H_*.30,border),(H_*.265,field),(H_*.225,acc),(H_*.20,border),(H_*.12,field),(H_*.085,acc)): star(im,cx,cy,rr,bgr(line),6,bgr(fc))
        m=np.zeros((H_,W),np.uint8); m[:B0]=m[-B0:]=255; m[:,:B0]=m[:,-B0:]=255; im[m>0]=bgr(border)
        for d,w,cc in((14,10,line),(40,4,acc),(150,4,acc),(178,12,line)): cv2.rectangle(im,(d,d),(W-d,H_-d),bgr(cc),w,cv2.LINE_AA)
        n=round((W-190)/95);
        for i in range(n):
            x=95+(W-190)*(i+.5)/n
            for y in(95,H_-95): star(im,x,y,27,bgr(line),2,bgr(acc));
            for y,s in((56,1),(134,-1),(H_-56,-1),(H_-134,1)): cv2.fillPoly(im,[np.array([(x+47-16,y-s*9),(x+47+16,y-s*9),(x+47,y+s*13)],np.int32)],bgr(line),cv2.LINE_AA)
        n=round((H_-190)/95)
        for i in range(n):
            y=95+(H_-190)*(i+.5)/n
            for x in(95,W-95): star(im,x,y,27,bgr(line),2,bgr(acc))
        nz=cv2.resize(r.random((H_//4,W//4)).astype(np.float32),(W,H_)); lo=cv2.resize(r.random((9,12)).astype(np.float32),(W,H_),interpolation=cv2.INTER_CUBIC); im=np.clip(im*(.80+.22*nz+.18*lo)[...,None],0,255).astype('uint8'); cv2.imwrite(f,cv2.GaussianBlur(im,(0,0),1.1))
    s=N(name); c=s.img(f,s.uv()); p=s.pos(); q=s.noise(p,480,2).outputs[0]; s.pbr(s.mix(s.rng(q,.3,.7),s.mix(1.,c,(.78,.78,.78),'MULTIPLY'),c),.95,nrm=s.bump(q,.7,.004),Sheen_Weight=.35)
paint_rug('rug_hall',1800,1500,(.66,.58,.46),(.52,.40,.25),(.075,.15,.11),(.50,.39,.22),True)
paint_rug('rug_living',1800,1500,(.62,.52,.39),(.74,.66,.53),(.30,.065,.065),(.52,.39,.23),True)
paint_rug('rug_bgreen',1800,1300,(.64,.57,.45),(.50,.42,.29),(.15,.19,.12),(.48,.38,.23),False)
paint_rug('rug_blue',1800,1300,(.64,.59,.50),(.48,.45,.40),(.08,.14,.25),(.48,.40,.27),False)
paint_rug('rug_master',1800,1300,(.60,.51,.39),(.72,.62,.47),(.24,.05,.05),(.50,.37,.21),False)
def sadu():
    f=A_+'sadu.png'
    if not os.path.exists(f):
        S=1024; im=np.zeros((S,S,3),np.uint8); C=dict(b=(38,24,122),k=(26,22,24),i=(196,216,230),g=(70,140,190),n=(52,74,34)); y=0; rows=[('b',36),('k',14),('T',90),('k',14),('g',10),('D',150),('g',10),('k',14),('Z',90),('k',14),('b',36),('i',12),('n',30),('i',12)]
        while y<S:
            for k,h in rows:
                y2=min(S,y+h)
                if k in C: im[y:y2]=C[k]
                elif k=='T':
                    im[y:y2]=C['i']; n=16; w=S/n
                    for q in range(n+1): cv2.fillPoly(im,[np.array([(q*w-w/2,y+h),(q*w+w/2,y+h),(q*w,y+8)],np.int32)],C['b' if q%2 else 'k'],cv2.LINE_AA)
                elif k=='D':
                    im[y:y2]=C['b']; n=8; w=S/n
                    for q in range(n+1):
                        for r_,c in((.48,'i'),(.38,'k'),(.24,'g'),(.12,'b')): cv2.fillPoly(im,[np.array([(q*w-w*r_,y+h/2),(q*w,y+h/2-h*r_),(q*w+w*r_,y+h/2),(q*w,y+h/2+h*r_)],np.int32)],C[c],cv2.LINE_AA)
                else:
                    im[y:y2]=C['k']; n=16; w=S/n
                    for q in range(n+1): cv2.fillPoly(im,[np.array([(q*w-w/2,y),(q*w+w/2,y),(q*w,y+h-8)],np.int32)],C['g' if q%2 else 'i'],cv2.LINE_AA)
                y=y2
                if y>=S: break
        cv2.imwrite(f,im)
    s=N('sadu'); c=s.img(f,s.uv(),(1.6,1.6,1)); q=s.noise(s.pos(),520,2).outputs[0]; s.pbr(s.mix(1.,c,(.85,.85,.85),'MULTIPLY'),.92,nrm=s.bump(q,.6,.003),Sheen_Weight=.3)
sadu()
s=N('jaliw'); c=s.img(A_+'jali.png',s.uv(),data=True); bw=s.n('ShaderNodeRGBToBW'); s.l(c,bw.inputs[0]); p=s.pbr((.13,.065,.032),.4,out=False,Coat_Weight=.2); t=s.n('ShaderNodeBsdfTransparent'); m=s.n('ShaderNodeMixShader'); s.l(s.math('GREATER_THAN',bw.outputs[0],.4),m.inputs[0]); s.l(t.outputs[0],m.inputs[1]); s.l(p,m.inputs[2]); s.l(m.outputs[0],s.out.inputs[0])
def lattice(ax,c,a,b,z0,z1,u=.5,m='jaliw',k=2,gap=.006,d=1,fr='walnut',fw=.035,back=None,thick=.05):
    """carved star screen: layered cut panels in a frame, optionally lit from behind"""
    for i in range(k):
        cc=c+d*(.02+gap*i); P=[(a,cc,z0),(b,cc,z0),(b,cc,z1),(a,cc,z1)] if ax=='x' else [(cc,a,z0),(cc,b,z0),(cc,b,z1),(cc,a,z1)]; quad(P,m,((0,0),((b-a)/u,0),((b-a)/u,(z1-z0)/u),(0,(z1-z0)/u)))
    if back: wb(ax,c+d*.001,c+d*.005,a,b,z0,z1,back)
    for r in((a-fw,a,z0-fw,z1+fw),(b,b+fw,z0-fw,z1+fw),(a,b,z0-fw,z0),(a,b,z1,z1+fw)): wb(ax,c,c+d*thick,*r,fr)
    for r in((a-fw-.006,a-fw,z0-fw-.006,z1+fw+.006),(b+fw,b+fw+.006,z0-fw-.006,z1+fw+.006),(a-fw,b+fw,z1+fw,z1+fw+.006),(a-fw,b+fw,z0-fw-.006,z0-fw)): wb(ax,c,c+d*(thick+.004),*r,'goldp')
def rugt(x,y,w,l,m,z=0.,rot=0):
    M=Tm(x,y,z,rot); rbox((0,0,.008),(w,l,.016),.007,'v_sand',M); v=[M@Vector(p) for p in((-w/2+.004,-l/2+.004,.0168),(w/2-.004,-l/2+.004,.0168),(w/2-.004,l/2-.004,.0168),(-w/2+.004,l/2-.004,.0168))]; quad(v,m)
def najdi(ax,c,d,a,b,z,m='goldp',s=.075,h=.062):
    """row of small triangles, the Najdi motif, as a brass inlay"""
    n=max(1,int(round((b-a)/s))); s=(b-a)/n
    for i in range(n):
        x=a+s*(i+.5); P=[(x-s*.42,z),(x+s*.42,z),(x,z+h)]; Q=[]
        for (u,w) in P: Q.append((u,c+d*.008,w) if ax=='x' else (c+d*.008,u,w))
        add(m,Q,[(0,1,2)],None)
    wb(ax,c,c+d*.009,a,b,z-.018,z-.010,m)
# ------------------------------------------------ sofas
def run(M,w,m='v_cream',dep=.88,n=3,arml=True,armr=True,sh=.40,bh=.74,corner=0):
    """sofa length along local x from 0 to w, back at y=0, seats towards -y"""
    al,ar=(.17 if arml else 0),(.17 if armr else 0); box(.03,-dep+.05,.0,w-.03,-.03,.07,'walnutd',M=M); box(.02,-dep+.03,.07,w-.02,-.02,.085,'goldp',M=M); rbox((w/2,-dep/2,.175),(w-.01,dep-.01,.19),.045,m,M)
    rbox((w/2,-.095,.42),(w-.01,.18,bh-.14),.06,m,M)
    for a,x in((al,.085),(ar,w-.085)):
        if a: rbox((x,-dep/2,.36),(.17,dep-.005,.42),.065,m,M,puff=.006)
    L_=w-al-ar; k=L_/n
    for i in range(n):
        x=al+k*(i+.5); rbox((x,-dep/2-.075,.345),(k*.992,dep-.19,.165),.055,m,M,puff=.022)
        rbox((0,0,.19),(k*.965,.17,.40),.075,m,M@Tm(x,-.235,.43,0,1,-11),puff=.03)
def cus(M,x,y,m,s=.44,z=.43,rot=0,tilt=20): rbox((0,0,s/2),(s,.14,s),.055,m,M@Tm(x,y,z,rot,1,-tilt),puff=.028)
def settee(M,w=1.45,m='v_olive'):
    """bed-end sofa, back at y=0"""
    rbox((w/2,-.27,.335),(w-.10,.50,.15),.05,m,M,puff=.012); n=int(w/.115)
    for i in range(n): rbox((.05+(w-.10)*(i+.5)/n,-.045,.47),((w-.10)/n*.995,.09,.40),.035,m,M)
    for x in(.045,w-.045): rbox((x,-.26,.41),(.09,.50,.30),.042,m,M)
    box(.03,-.50,.235,w-.03,-.02,.262,'goldp',M=M)
    for x in(.10,w-.10):
        for y in(-.44,-.08): cyl((x,y,0),.011,.24,'goldp',12,r2=.017,M=M)
def lowbed(x,y,rot,vel,throw,w=2.75,art=None,s=.95):
    """bed with a low channelled headboard, so the window above it stays clear"""
    M=L(x,y,rot); put('bed',*(M@Vector((0,-1.16,0))).xy,0,rot,(s,.86,1.),{'WoodFurn':'bedwood'}); box(-w/2,-.045,.0,w/2,0,1.24,'walnut','x',M=M); box(-w/2-.008,-.055,1.24,w/2+.008,.0,1.252,'goldp',M=M)
    k=15; ww=2.02/k
    for i in range(k): rbox((-1.01+ww*(i+.5),-.095,.74),(ww*.995,.12,.90),.042,vel,M)
    for sg in(-1,1):
        box(sg*1.022-.006,-.062,.0,sg*1.022+.006,-.04,1.24,'goldp',M=M); p=M@Vector((sg*1.235,-.23,0)); put('night',p.x,p.y,0,rot,(.62,1.,.86),{'WoodFurn':'bedwood'}); lamp(p.x,p.y,.575,.50,'goldp',14.); q=M@Vector((sg*1.235+sg*.02,-.36,.575));
    for (dx,dy,m,ss,tl) in((-.44,-.34,vel,.50,24),(.44,-.34,vel,.50,24),(0,-.49,'sadu',.40,28)): rbox((0,0,ss/2),(ss*(1.45 if dx==0 else 1.1),.15,ss*(.72 if dx==0 else 1)),.06,m,M@Tm(dx,dy,.585,0,1,-tl),puff=.028)
    rbox((0,-1.72,.555),(1.80,.62,.05),.022,throw,M)
    for sg in(-1,1): rbox((sg*.895,-1.72,.42),(.045,.62,.30),.02,throw,M)
    return M
# ------------------------------------------------ coffee, dates, incense
def dallah(x,y,z,s=1.,rot=0,m='goldp'):
    M=Tm(x,y,z,rot,s); lathe((0,0,0),[(0,0),(.052,0),(.058,.012),(.050,.03),(.066,.065),(.062,.10),(.034,.145),(.030,.165),(.044,.195),(.046,.20),(.040,.215),(.022,.245),(.010,.262),(.012,.275),(.005,.295),(0,.30)],m,32,M=M)
    v=[];f=[]; pr=[(.050,.085,.020),(.085,.125,.016),(.112,.172,.012),(.142,.196,.006)]   # spout
    for (a,h,w) in pr: v+=[(a,-w*.6,h),(a,w*.6,h),(a+.012,0,h-w*1.7)]
    for i in range(3): f+=[(i*3+j,i*3+(j+1)%3,i*3+3+(j+1)%3,i*3+3+j) for j in range(3)]
    add(m,v,f,None,True,M); tube([(-.038,0,.19),(-.085,0,.195),(-.105,0,.15),(-.095,0,.09),(-.058,0,.065)],.0065,m,10,M=M)
def finjan(x,y,z,m='ceramic'): lathe((x,y,z),[(0,.003),(.018,.003),(.020,.0),(.028,.03),(.034,.052),(.032,.052),(.025,.03),(0,.012)],m,20); lathe((x,y,z),[(.0332,.044),(.0345,.050)],'goldp',20)
def dates(x,y,z,r=.11,m='goldp'):
    lathe((x,y,z),[(0,.004),(r*.42,.0),(r*.45,.006),(r*.16,.02),(r*.16,.05),(r*.6,.062),(r,.10),(r*1.02,.103),(r*.6,.072),(0,.066)],m,40)
    R=random.Random(3)
    for i in range(34): a=i*2.4; q=r*.78*math.sqrt(R.random()); rbox((0,0,0),(.036,.017,.016),.0078,'date',Tm(x+q*math.cos(a),y+q*math.sin(a),z+.092+.030*(1-q/r)*R.random()+.008,R.random()*360,1,R.uniform(-20,20)))
def mabkhara(x,y,z,s=1.):
    M=Tm(x,y,z,20,s); box(-.05,-.05,0,.05,.05,.015,'goldp',M=M); box(-.035,-.035,.015,.035,.035,.03,'walnut',M=M); lathe((0,0,.03),[(.028,0),(.018,.03),(.018,.05)],'goldp',20,M=M)
    v=[(-.03,-.03,.08),(.03,-.03,.08),(.03,.03,.08),(-.03,.03,.08),(-.05,-.05,.15),(.05,-.05,.15),(.05,.05,.15),(-.05,.05,.15)]; add('goldp',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(0,3,2,1)],None,False,M); box(-.045,-.045,.12,.045,.045,.125,'soil',M=M)
    for a in(-1,1):
        for b in(-1,1): add('walnut',[(a*.05,b*.05,.15),(a*.03,b*.05,.15),(a*.05,b*.03,.15),(a*.05,b*.05,.185)],[(0,1,3),(0,3,2),(1,2,3)],None,False,M)
def coffeeset(x,y,z,r=.24,rot=0):
    lathe((x,y,z),[(0,.004),(r-.02,.004),(r,.018),(r+.004,.018),(r-.01,0),(0,0)],'goldp',56); a=math.radians(rot); P=lambda q,t:(x+q*math.cos(a+t),y+q*math.sin(a+t)); dallah(*P(r*.42,2.2),z+.005,.85,rot+40); dates(*P(r*.48,.1),z+.005,.075)
    for i in range(3): finjan(*P(r*.62,3.6+.55*i),z+.005)
# ------------------------------------------------ palms
simple('plaster2',(.7,.7,.7),.5); simple('ptrunk',(.17,.105,.060),.95,nz=9,bs=45,bst=1.); petal('pleaf',(.075,.135,.040)); petal('pleafi',(.055,.165,.042))
def palmmesh(name,hT=5.,n=36,Lf=2.5,nl=44,m='pleaf',seed=1,wl=.032,base=.17,up=(.05,1.75),ll=.52,droop=-.28,cv=1.):
    r=random.Random(seed); v=[];f=[];mi=[]
    if hT:
        k=20; rows=int(hT/.055)
        for j in range(rows+1):
            z=hT*j/rows; R=base*(1.12-.32*j/rows)*(1.035 if j%2 else .975); ox=.10*math.sin(z*.6)
            v+=[(ox+R*math.cos(6.283*(i+.5*(j%2))/k),R*math.sin(6.283*(i+.5*(j%2))/k),z) for i in range(k)]
        for j in range(rows):
            for i in range(k): f.append((j*k+i,j*k+(i+1)%k,j*k+k+(i+1)%k,j*k+k+i)); mi.append(0)
        ox=.10*math.sin(hT*.6)
    else: ox=0
    for q in range(n):
        a=q*2.39996+r.random()*.2; t0=up[0]+(up[1]-up[0])*((q+.5)/n)**.8; Lq=Lf*r.uniform(.85,1.1); P=[];d=t0; x=.04;z=hT; N_=12
        for i in range(N_+1): P.append((x,z)); x+=math.sin(d)*Lq/N_; z+=math.cos(d)*Lq/N_; d+=cv*(.95+.25*r.random())/N_*(1.2+i*.10)
        ca,sa=math.cos(a),math.sin(a); W=lambda x,y,z:(ox+x*ca-y*sa,x*sa+y*ca,z)
        b=len(v)
        for i,(x,z) in enumerate(P): w=.022*(1-i/N_)+.003; v+=[W(x,-w,z),W(x,w,z)]
        for i in range(N_): f.append((b+2*i,b+2*i+1,b+2*i+3,b+2*i+2)); mi.append(1)
        for i in range(nl):
            t=.10+.90*(i+.5)/nl; u=t*N_; j=min(N_-1,int(u)); g=u-j; x=P[j][0]*(1-g)+P[j+1][0]*g; z=P[j][1]*(1-g)+P[j+1][1]*g; tx,tz=P[j+1][0]-P[j][0],P[j+1][1]-P[j][1]; e=math.hypot(tx,tz); tx/=e;tz/=e; le=Lq*ll*.42*math.sin(math.pi*min(1,.16+.80*t))**.7*r.uniform(.9,1.1)
            for sg in(-1,1):
                b=len(v); dr=droop-.25*r.random(); mx,my,mz=x+tx*le*.32,sg*le*.45,z+tz*le*.32+.10*le; ex,ey,ez=x+tx*le*.72,sg*le*.86,z+tz*le*.72+dr*le*.6; h=wl/2
                v+=[W(x-tx*h,0,z-tz*h),W(x+tx*h,0,z+tz*h),W(mx+tx*h,my,mz+tz*h),W(mx-tx*h,my,mz-tz*h),W(ex,ey,ez)]; f+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)]; mi+=[1,1]
    return mesh(name,v,f,['ptrunk',m],mi)
PALM=[palmmesh('palm1',5.2,44,2.7,66,seed=1,wl=.021),palmmesh('palm2',4.4,42,2.5,66,seed=2,wl=.021),palmmesh('palm3',6.4,44,2.8,66,seed=3,wl=.021)]
ARECA=palmmesh('areca',0,30,1.05,44,'pleafi',4,.015,up=(.02,.34),ll=.46,droop=.12,cv=.42)
def palm(x,y,z,k=0,s=1.): inst(PALM[k],'palm',Tm(x,y,z,random.random()*360,s),'green')
def potpalm(x,y,z=0.,h=.42,r=.19,m='gold',s=1.,kind='areca'):
    lathe((x,y,z),[(0,0),(r*.66,0),(r*.74,.02),(r,h*.62),(r*.98,h-.02),(r*1.03,h),(r*.92,h),(r*.9,h-.05),(0,h-.05)],m,44); cyl((x,y,z+h-.06),r*.88,.012,'soil',26)
    if kind=='areca':
        for i in range(2): inst(ARECA,'areca',Tm(x+.03*(i*2-1),y,z+h-.06,random.random()*360,s*(1-.18*i)))
    else: put(kind,x,y,z+h-.10,random.random()*360,s)
# ------------------------------------------------ mirrors, doors
def archmirror(ax,c,d,a0,z0,w,h,led=True,fr=.045):
    """pointed-arch mirror with a brass frame and halo"""
    p=archpts(w,h); f=lambda u,z,o:(a0+u,c+d*o,z0+z) if ax=='x' else (c+d*o,a0+u,z0+z); add('mirror',[f(u,z,.030) for u,z in p],[tuple(range(len(p)))],None); tube([f(u,z,.030) for u,z in p],fr*.45,'goldp',12,closed=True); tube([f(u*(1-.05/w*1.6),z0_+(z-z0_)*(1-.05/h*1.6) if 0 else z*(1-.10/h)+.05,.034) for u,z in p for z0_ in(0,)],.004,'goldp',8,closed=True)
    if led: add('ledsoft',[f(u*(1+.055/w),(z-h/2)*(1+.055/h)+h/2,.006) for u,z in p],[tuple(range(len(p)))],None)
def mirrorpanel(ax,c,d,a,b,z0,z1,n=1,led=True):
    wb(ax,c+d*.012,c+d*.028,a,b,z0,z1,'mirror')
    for r in((a-.03,a,z0-.03,z1+.03),(b,b+.03,z0-.03,z1+.03),(a,b,z0-.03,z0),(a,b,z1,z1+.03)): wb(ax,c,c+d*.045,*r,'goldp')
    for i in range(1,n): x=a+(b-a)*i/n; wb(ax,c+d*.026,c+d*.032,x-.005,x+.005,z0,z1,'goldp')
    if led: wb(ax,c+d*.001,c+d*.006,a-.07,b+.07,z0-.07,z1+.07,'ledsoft')
def gdoor(ax,c,a,b,z,h=DI,hinge=0,sw=1,opened=84):
    """walnut-framed fluted glass door"""
    a,b=min(a,b),max(a,b); op(ax,c,a,b,z,z+h); frame(ax,c,a,b,z,h); w=b-a-.056; hh=h-.03; p=a+.028 if hinge==0 else b-.028; d=1 if hinge==0 else -1; hx,hy=(p,c) if ax=='x' else (c,p)
    g=f'leaf{len(LEAF)}'; GRP.append(g)
    for r in((0,.09,.008,hh),(w-.09,w,.008,hh),(.09,w-.09,.008,.22),(.09,w-.09,hh-.10,hh)): box(r[0],-.021,r[2],r[1],.021,r[3],'walnut','z')
    quad([(.09,0,.22),(w-.09,0,.22),(w-.09,0,hh-.10),(.09,0,hh-.10)],'fluted',((0,0),(w,0),(w,hh),(0,hh)))
    for sg in(-1,1):
        for r in((.09,.096,.22,hh-.10),(w-.096,w-.09,.22,hh-.10),(.09,w-.09,.22,.226),(.09,w-.09,hh-.106,hh-.10)): box(r[0],sg*.018,r[2],r[1],sg*.025,r[3],'goldp')
        x=w-.045; tube([(x,sg*.021,.85),(x,sg*.065,.85),(x,sg*.065,1.35),(x,sg*.021,1.35)],.009,'goldp',10)
    GRP.pop(); base={('x',1):0,('x',-1):180,('y',1):90,('y',-1):-90}[(ax,d)]; LEAF.append((g,(hx,hy,z),base,sw,opened))
def maindoor(ax,c,a,b,z,h,hinge,sw,opened):
    a,b=min(a,b),max(a,b); op(ax,c,a,b,z,z+h); w=.14
    for d in(-1,1):
        f0,f1=c+d*.06,c+d*.125
        for r in((a-w,a,z,z+h+w),(b,b+w,z,z+h+w),(a,b,z+h,z+h+w)): wb(ax,f0,f1,*r,'nero')
        for r in((a-w-.012,a-w,z,z+h+w+.012),(b+w,b+w+.012,z,z+h+w+.012),(a-w,b+w,z+h+w,z+h+w+.012),(a-.010,a,z,z+h),(b,b+.010,z,z+h)): wb(ax,f0,f1+d*.005,*r,'goldp')
    for r in((a,a+.03,z,z+h),(b-.03,b,z,z+h),(a+.03,b-.03,z+h-.03,z+h)): wb(ax,c-.075,c+.075,*r,'walnut','z')
    p=a+.032 if hinge==0 else b-.032; d=1 if hinge==0 else -1; leaf(*((p,c) if ax=='x' else (c,p)),z,b-a-.064,h-.036,ax,d,sw,opened,'walnut',grand=True)
def shelfcloset(ax,c,d,a,b,h=2.6,dep=.42,seed=1): wardrobe(ax,c,d,a,b,0,h,dep,seed=seed)
def closedrobe(ax,c,d,a,b,h=2.75,dep=.50,m='walnut',n=None,mid='fluted'):
    """sliding wardrobe: walnut and bronze-glass doors with brass trims, lit from inside"""
    a,b=min(a,b),max(a,b); n=n or max(2,round((b-a)/.72)); w=(b-a)/n; wb(ax,c,c+d*(dep-.03),a,b,0,h,'walnutd','z'); wb(ax,c,c+d*(dep+.004),a,b,h,h+.03,'goldp'); wb(ax,c,c+d*(dep-.05),a,b,0,.07,'black')
    for i in range(n):
        p,q=a+w*i+.003,a+w*(i+1)-.003; k=i in((n//2,) if n%2 else (n//2-1,n//2))
        if k: wb(ax,c+d*(dep-.03),c+d*(dep-.004),p,q,.07,h,'mirror')
        else:
            wb(ax,c+d*(dep-.03),c+d*(dep-.006),p,q,.07,h,m,'z'); g=int((q-p-.10)/.045)
            for j in range(g): x=p+.05+(q-p-.10)*(j+.5)/g; wb(ax,c+d*(dep-.008),c+d*(dep+.006),x-.0145,x+.0145,.90,h-.10,m,'z')
            wb(ax,c+d*(dep-.008),c+d*(dep+.008),p+.04,q-.04,.885,.893,'goldp')
        for r in((p,p+.010,.080,h-.010),(q-.010,q,.080,h-.010),(p,q,.07,.080),(p,q,h-.010,h)): wb(ax,c+d*(dep-.03),c+d*(dep+.002),*r,'goldp')
        x=(q-.045) if i<n/2 else (p+.045); wb(ax,c+d*dep,c+d*(dep+.028),x-.007,x+.007,.95,1.55,'goldp')
