import json,cv2,numpy as np
q=.3048; G=json.load(open('grid.json')); c,x0,y0=G['c'],G['x0'],G['y0']; walk=cv2.imread('walk.png',0)>0; eye=cv2.imread('eye.png',0)>0; low=cv2.imread('low.png',0)
clr=cv2.distanceTransform((low==0).astype(np.uint8),cv2.DIST_L2,5)*c
P=np.argwhere(walk)[::1]; S=P[(P[:,0]%3==0)&(P[:,1]%3==0)]; C=P[(P[:,0]%2==0)&(P[:,1]%2==0)]
def los(a,b):
    n=int(max(abs(a-b))*1.5)+2; t=np.linspace(0,1,n)[:,None]; p=np.round(a+(b-a)*t).astype(int); return not eye[p[:,0],p[:,1]].any()
OLD=json.load(open('nodes_v2.json'))['nodes']; MAN={k:(v['p'][0]/q,v['p'][1]/q) for k,v in OLD.items() if v['label']!='Dining and lobby'}; MAN.update(d1=(22.5,15.6),d2=(18.17,9.3))
import sys; Rc=float(sys.argv[1]) if len(sys.argv)>1 else .95
def cell(x,y): return np.array([round((y*q-y0)/c-.5),round((x*q-x0)/c-.5)])
N={k:cell(*v) for k,v in MAN.items()}
cov=np.zeros(len(S),bool); D=lambda a,B:np.hypot(*(B-a).T)*c
def cover(p): d=D(p,S); r=np.zeros(len(S),bool); [r.__setitem__(i,los(p,S[i])) for i in np.where(d<Rc)[0]]; return r
for k,p in N.items():
    if not walk[tuple(p)]: d=D(p,P); N[k]=P[d.argmin()]; print(k,'moved',round(d.min(),2))
    cov|=cover(N[k])
W_=np.array([min(clr[tuple(p)],.6) for p in C]); K={}
i=0
while cov.mean()<.985:
    best=(-1,None)
    for j,p in enumerate(C):
        d=D(p,S); g=(d<Rc)&~cov
        if g.sum()*(.6+W_[j])<=best[0]: continue
        idx=np.where(g)[0]; n=sum(los(p,S[t]) for t in idx); s=n*(.6+W_[j])
        if s>best[0]: best=(s,j,n)
    if best[2]<4: break
    N[f'q{i:02d}']=C[best[1]]; cov|=cover(C[best[1]]); i+=1
for a in [k for k in N if k[0]=='q' and k[1:].isdigit()]:
    if any(b!=a and np.hypot(*(N[a]-N[b]))*c<.32 for b in N): print('drop',a); del N[a]
ROOMS=[('Hall',"12'5\" × 12'5\"",23.2,13,36,25.6),('Living room',"13'1\" × 12'2\"",8,25.9,21.6,38.3),('Kitchen',"9'10\" × 7'10\"",13.2,17.4,23.2,25.6),('Green bedroom',"12'10\" × 12'6\"",-.3,12.9,13.1,25.6),('Blue bedroom',"12'10\" × 12'6\"",-.3,-.3,13.1,12.7),('Master bedroom',"12'6\" × 12'6\"",23.2,-.3,36.2,12.8),('Bathroom',"4'7\" × 7'10\"",13.1,-.3,18.1,8.1),('Dressing room',"4'7\" × 7'10\"",18.1,-.3,23.2,8.1),('Dining and lobby','',13.0,8.0,23.6,17.5),('Large bathroom',"7'7\" × 6'11\"",-.3,25.6,7.9,33.2),('Balcony','',-.3,33.2,7.9,38.4),('Powder room',"4'3\" × 5'7\"",22,32.3,26.6,38.4),('Passage','',21.5,25.6,26.6,32.4),('Landing, lift and stairs',"Lift 5'1\" × 4'7\"",26.6,25.6,41,38.5)]
def room(x,y):
    for r in ROOMS:
        if r[2]<=x/q<=r[4] and r[3]<=y/q<=r[5]: return r[0]
    return '?'
O={}
for k,(j,i_) in N.items(): x,y=x0+c*(i_+.5),y0+c*(j+.5); O[k]=dict(p=[round(x,3),round(y,3),1.55],label=room(x,y),look=[x,y+1],t=1,f=1)
json.dump(dict(nodes=O,edges=[],rooms=ROOMS),open('nodes.json','w')); from collections import Counter
print(len(O),'coverage',round(cov.mean(),3),dict(Counter(v['label'] for v in O.values())))
v=cv2.cvtColor((walk*120).astype(np.uint8),8); v[low>0]=(200,200,200); v=cv2.resize(v,None,fx=4,fy=4,interpolation=0)
for k,(j,i_) in N.items(): cv2.circle(v,(i_*4+2,j*4+2),7,(0,0,255),-1)
cv2.imwrite('t/nodes.png',v[::-1])

L=[cell(x,y) for x in np.arange(13.4,23.7,.4) for y in np.arange(8.4,17.6,.4)]; L=[p for p in L if not eye[tuple(p)]]
def seg(a,b):
    n=int(max(abs(a-b))*1.5)+2; t=np.linspace(0,1,n)[:,None]; p=np.round(a+(b-a)*t).astype(int); return not eye[p[:,0],p[:,1]].any()
need=[k for k in N if k not in OLD or any(seg(N[k],p) for p in L)]; print('remake',len(need),'keep',[k for k in N if k not in need]); json.dump(need,open('need.json','w'))
for k in N:
    if k in OLD: assert abs(O[k]['p'][0]-OLD[k]['p'][0])<.03 and abs(O[k]['p'][1]-OLD[k]['p'][1])<.03,k; O[k]['p']=OLD[k]['p']
json.dump(dict(nodes=O,edges=[],rooms=ROOMS),open('nodes.json','w'))
