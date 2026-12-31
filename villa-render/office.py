import sys; from mod import *
WIN=[]
q=.3048; GRP[0]='arch'; X0,XM,X1,Y0,Y1=0.,7.2,14.2,0.,6.0
wall('y',-.1,-.2,6.2,0,H+.02,.1,'ivoryw'); wall('y',14.3,-.2,6.2,0,H+.02,.1,'ivoryw'); wall('x',-.1,-.2,14.4,0,H+.02,.1,'ivoryw'); wall('x',6.1,-.2,14.4,0,H+.02,.1,'ivoryw')
for a,b in((.35,6.85),(7.55,13.85)): glazing('x',6.1,a,b,.06,2.92,1.62); op('x',6.1,a,b,.06,2.92)
CR=dict(N=None,S=None,E=None,W=None,skirt=None,drop=.17,band=.45)
GRP[0]='board'; room(X0,XM,Y0,Y1,0,H,floor='oakfloor',dl=20.,**CR)
line('y',0,1,1.2,4.8,0,H,'marble:emperador',None); line('y',0,1,0,1.18,0,H-.03,'flute:walnut',None); line('y',0,1,4.82,6,0,H-.03,'flute:walnut',None)
tv('y',.02,1,3.0,1.0,2.1); tvsign('y',.02,1,3.0,1.0,2.1); wb('y',.02,.40,1.5,4.5,.34,.60,'walnut','y'); wb('y',.02,.41,1.48,4.52,.60,.625,'nero'); wb('y',.05,.36,1.55,4.45,.33,.338,'led'); mvase(.22,1.85,.625,.24,'matw',('p_white','p_blush'),.12); books(.22,4.15,.625,85,('linen','charcoal'))
panels('x',0,1,0,XM,0,H,'walnut'); panels('x',6,-1,0,.33,0,H,n=1); panels('x',6,-1,6.87,XM,0,H,n=1); frameart('x',.02,1,3.6,1.05,2.2,1.15,'dune','gun'); msconce('x',.02,1,1.9,1.8); msconce('x',.02,1,5.3,1.8)
rug(3.75,3.0,5.2,3.3,'rugs')
for s in(-1.15,1.15): lathe((3.75+s,3.0,0),[(0,0),(.36,0),(.36,.012),(.20,.05),(.15,.36),(.20,.66),(.32,.70),(0,.70)],'bronzeb',72)
P=[(x,y-.67) for x,y in rrect(4.1,1.34,.42,28)]; n=len(P)
for z0,z1,m in((.70,.745,'walnut'),(.745,.752,'calb')):
    k=1. if m=='walnut' else .90; Q=[(3.75+x*k,3.0+y*(k-.12 if k<1 else 1)) for x,y in P]; add(m,[(x,y,z0) for x,y in Q]+[(x,y,z1) for x,y in Q],[tuple(range(n,2*n)),tuple(range(n-1,-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
for i in range(4):
    x=2.25+i*1.0; chair(x,3.92,0,'v_cream'); chair(x,2.08,180,'v_cream')
chair(6.15,3.0,-90,'v_cognac')
def laptop(x,y,rot): M=Tm(x,y,.752,rot); box(-.155,-.105,0,.155,.105,.012,'gun',M=M); M2=M@Tm(0,.105,.012,0,1,-15); box(-.155,0,0,.155,.006,.205,'gun',M=M2); box(-.148,-.0012,.008,.148,0,.198,'tv_logo' if 0 else 'screen',M=M2)
laptop(2.25,3.42,180); laptop(4.25,2.58,0)
for i in range(4):
    for s in(-1,1):
        x=2.25+i*1.0; y=3.0+s*.36
        if not((i==0 and s>0) or (i==2 and s<0)): rbox((0,0,.006),(.21,.29,.012),.003,('linen','charcoal')[(i+s)%2],Tm(x,y+s*.05,.752,3*s))
        lathe((x+.22,y,.752),[(0,.004),(.030,0),(.036,.11),(.033,.11),(.028,.008)],'glassf',24)
bowl(3.75,3.0,.752,.15,'brush'); barlight(3.75,3.0,H-.02,2.25,3.2); mpot(6.75,.45,0,.50,.19,'charcoal',.95); mpot(.42,5.55,0,.50,.19,'planter',.95)
dress('x',5.93,.35,6.85,.02,3.06,'drapeK',.42,side=0)
# glass partition
GRP[0]='part'
for r in((0,6,0,.05),(0,6,H-.25,H-.17),(0,.05,.05,H-.25),(5.95,6,.05,H-.25),(2.0,2.05,.05,H-.25),(3.15,3.20,.05,H-.25)): wb('y',XM-.025,XM+.025,*r,'gun')
for a,b in((.05,2.0),(3.2,5.95)): quad([(XM,a,.05),(XM,b,.05),(XM,b,H-.25),(XM,a,H-.25)],'glassf')
wb('y',XM-.1,XM+.1,0,6,H-.17,H+.02,'ceil')
# reception and lounge
GRP[0]='rec'; room(XM,X1,Y0,Y1,0,H,floor='calf',dl=20.,**CR)
line('y',X1,-1,1.0,5.0,0,H-.03,'flute:walnut',None); line('y',X1,-1,0,.98,0,H,'marble:calb',None); line('y',X1,-1,5.02,6,0,H,'marble:calb',None); panels('x',0,1,XM,X1,0,H); panels('x',6,-1,XM,7.53,0,H,n=1); panels('x',6,-1,13.87,X1,0,H,n=1)
sign('y',X1-.036,-1,3.0,1.98,1.15,'brush',True); ledv('y',X1-.036,-1,1.7,0,H-.05); ledv('y',X1-.036,-1,4.3,0,H-.05)
box(12.2,1.75,.06,12.75,4.25,1.02,'emperador'); box(12.12,1.68,1.02,12.83,4.32,1.06,'nero'); box(12.24,1.80,0,12.72,4.20,.06,'black'); box(12.185,1.80,.055,12.199,4.20,.066,'led'); box(12.75,1.75,.0,13.05,4.25,.74,'walnut'); laptop(12.95,3.3,90) if 0 else None; bouquet(12.45,2.15,1.36,.17,('p_white','p_blush'),34); lathe((12.45,2.15,1.06),[(0,0),(.06,0),(.085,.06),(.08,.16),(.045,.24),(.04,.24)],'matw',40); books(12.45,3.75,1.06,85,('linen','charcoal'))
for y in(2.3,3.0,3.7): cylpend(12.45,y,H-.17,2.15)
M=L(11.05,.12,180); mrun(M,2.9,'v_greige',.92,3); pillow(M,.42,-.40,.42,.48,.48,.17,'v_cognac',-22,-20); pillow(M,2.45,-.40,.42,.48,.48,.17,'v_forest',-22,16)
rug(9.7,1.95,3.3,2.5,'rugt_'); ctable(9.6,1.75,.46,.31,'calb'); ctable(10.1,1.40,.25,.42,'nero','brush'); books(9.55,1.85,.31,15); bowl(10.1,1.40,.42,.08,'brush'); put('lounge',8.55,2.95,0,150,1.,{'abric':'v_forest','heen':'v_forest'}); put('lounge',10.5,3.0,0,-160+360,1.,{'abric':'v_forest','heen':'v_forest'})
halo(9.7,2.2,H-.02,[(.62,2.40,6,0,0,0),(.42,2.62,-8,4,.05,0)],46.); frameart('x',.018,1,9.6,1.15,1.9,1.05,'emerald','gun'); msconce('x',.016,1,8.2,1.8); msconce('x',.016,1,11.4,1.8); mpot(7.65,.45,0,.50,.19,'planter',.95); mpot(11.95,.42,0,.46,.18,'charcoal',.80); mpot(13.75,5.55,0,.5,.19,'charcoal',.95)
dress('x',5.93,7.55,13.85,.02,3.06,'drapeK',.42,side=0)
# city
src=open('outside.py').read().split('\n'); src=[l for l in src if not l.startswith(('box(o0','box(ox1','for (ax,c,d,a,b) in((\'x\',o0'))]; exec('\n'.join(src)); GRP[0]='out'; box(-.4,-.4,GZ,14.6,6.4,-.3,'b3')
for k_ in('Cube','Light','Camera'):
    if k_ in D.objects: D.objects.remove(D.objects[k_])
build_walls(); flush()
for e,st in EM: e.label=f'EM{st}'
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/villa/office.blend',compress=False); print('SAVED',len(D.objects))
