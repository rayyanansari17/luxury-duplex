import json,sys,os,cv2,shutil
import numpy as np
from fin import fin as fin0
def fin(a,**k):
    # the picture wraps round: even out the join, then finish with wrapped margins
    h,w=a.shape[:2]; f=a.astype(np.float32); d=f[:,0]-f[:,-1]; r=max(24,w//64)
    d=cv2.GaussianBlur(d[:,None],(0,0),1.2)[:,0]; d=np.clip(d,-26,26); t=(.5*(1-np.arange(r)/r)**2)[None,:,None]
    f[:,:r]-=d[:,None]*t; f[:,-r:]+=d[:,None]*t[:,::-1]; f=np.clip(f,0,255).astype('uint8'); p=w//16
    return fin0(cv2.copyMakeBorder(f,0,0,p,p,cv2.BORDER_WRAP),**k)[:,p:-p]
OUT=sys.argv[1]; S='pano'; os.makedirs(OUT+'/p',exist_ok=True); os.makedirs(OUT+'/l',exist_ok=True); os.makedirs(OUT+'/z',exist_ok=True)
d=json.load(open('nodes.json')); f=lambda k,m:next((p for p in(f'{S}/{k}_{m}.jpg',f'{S}/{k}_{m}.png') if os.path.exists(p)),None)
have=[k for k in d['nodes'] if f(k,'day') and f(k,'night') and os.path.exists(f'depth/{k}.png')]; N={k:dict(p=[round(x,3) for x in v['p']],label=v['label'],look=v['look'],f=v['f']) for k,v in d['nodes'].items() if k in have}
V=dict(ct=(275,-12),gt=(243,-12),mb=(226,-12),w4=(226,-12),r5=(208,-13),q2=(100,-6),q0=(8,-4),k2=(136,-10),nz=(222,-13),ut=(238,-10))
for k,(y,q) in V.items():
    if k in N: t=np.radians(y); N[k]['look']=[round(float(N[k]['p'][0]+3*np.sin(t)),3),round(float(N[k]['p'][1]+3*np.cos(t)),3)]; N[k]['pit']=round(float(np.radians(q)),3)
LF=dict(q0=.34,cl=.30,w3=.30,r3=.18,r4=.18,sr=.2,k4=.2,ct=.22,q2=.2)
for k in have:
    shutil.copy(f'depth2/{k}.png',f'{OUT}/z/{k}.png')
    for m in('day','night'):
        o=f'{OUT}/p/{k}_{m[0]}.jpg'; s=f(k,m)
        if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(s): continue
        a=fin(cv2.imread(s),con=.26,lift=LF.get(k,.05)); cv2.imwrite(o,a,[1,86]); cv2.imwrite(f'{OUT}/l/{k}_{m[0]}.jpg',cv2.resize(a,(768,384),interpolation=3),[1,70])
R='a0 a1 a3 s1 d1 st0 h1 l0 dn1 k2 nz gb m2 mb ut x0 b1 u1 g9 v1 n1 q1 w2 r2 r5 t2 t6 e2 x4'.split(); TR='a0 a1 a2 a3 s1 d1 d4 st0 sm sl u0 u1 g9 v1 v3 n1 w2 r2 t2 t3'.split()
seen=set(); RR=[]
for k in R:
    if k in have and N[k]['label'] not in seen: seen.add(N[k]['label']); RR.append(k)
D=dict(nodes=N,edges=[e for e in d['edges'] if e[0] in have and e[1] in have],start='a1' if 'a1' in have else have[0],rooms=RR,tour=[k for k in TR if k in have])
h=open('web/index.src.html').read().replace('/*DATA*/null',json.dumps(D,separators=(',',':'))); open(OUT+'/index.html','w').write(h)
for x in('f3.svg','f4.svg','logo_w.svg'): shutil.copy('web/'+x,OUT)
import glob
os.makedirs(OUT+'/a',exist_ok=True)
for a,b in((glob.glob('/tmp/vend/package/build/three.module.min.js')[0],'three.module.min.js'),(glob.glob('/tmp/vend/f/*marcellus*/files/marcellus-latin-400-normal.woff2')[0],'marcellus.woff2')): shutil.copy(a,OUT+'/a/'+b)
for w in(500,): shutil.copy(glob.glob(f'/tmp/vend/f/*hanken*/files/hanken-grotesk-latin-{w}-normal.woff2')[0],f'{OUT}/a/hanken-{w}.woff2')
print(len(have),'viewpoints',RR,D['tour'])
