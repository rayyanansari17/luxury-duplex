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
DAY=os.environ.get('DAYONLY')
have=[k for k in d['nodes'] if f(k,'day') and (DAY or f(k,'night')) and os.path.exists(f'depth/{k}.png')]
SZ={'Hall':"12'5\" × 12'5\"",'Living room':"13'1\" × 12'2\"",'Kitchen':"9'10\" × 7'10\"",'Bedroom with green tones':"12'10\" × 12'6\"",'Bedroom with blue tones':"12'10\" × 12'6\"",'Master bedroom':"12'6\" × 12'6\"",'Large bathroom':"7'7\" × 6'11\"",'Bathroom':"4'7\" × 7'10\"",'Dressing room':"4'7\" × 7'10\"",'Powder room':"4'3\" × 5'7\"",'Entrance and lift':"Lift 5'1\" × 4'7\""}
N={k:dict(p=[round(x,3) for x in v['p']],label=v['label'],look=v['look'],f=1,sz=SZ.get(v['label'],'')) for k,v in d['nodes'].items() if k in have}
V={}
LF={}
for k in have:
    shutil.copy(f'depth2/{k}.png',f'{OUT}/z/{k}.png')
    for m in(('day',) if DAY else ('day','night')):
        o=f'{OUT}/p/{k}_{m[0]}.jpg'; s=f(k,m)
        if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(s): continue
        a=fin(cv2.imread(s),con=.26,lift=LF.get(k,.05)); cv2.imwrite(o,a,[1,86]); cv2.imwrite(f'{OUT}/l/{k}_{m[0]}.jpg',cv2.resize(a,(768,384),interpolation=3),[1,70])
R='g0 p0 h1 lv1 d1 k0 m0 a1 b0 bb ba dr bt bal p1'.split(); TR='g0 e0 p0 h0 h1 h2 d1 d4 k0 ps lv1 lv2 bal b0 b3 bb a1 a2 m0 m2'.split()
seen=set(); RR=[]
for k in R:
    if k in have and N[k]['label'] not in seen: seen.add(N[k]['label']); RR.append(k)
D=dict(nodes=N,edges=[e for e in d['edges'] if e[0] in have and e[1] in have],night=not DAY,start='h0',rooms=RR,tour=[k for k in TR if k in have])
h=open('web/index.src.html').read().replace('/*DATA*/null',json.dumps(D,separators=(',',':'))); open(OUT+'/index.html','w').write(h)
shutil.copy('web/plan.svg',OUT)
import glob
os.makedirs(OUT+'/a',exist_ok=True)
for a,b in((glob.glob('/tmp/vend/package/build/three.module.min.js')[0],'three.module.min.js'),(glob.glob('/tmp/vend/f/*marcellus*/files/marcellus-latin-400-normal.woff2')[0],'marcellus.woff2')): shutil.copy(a,OUT+'/a/'+b)
for w in(500,): shutil.copy(glob.glob(f'/tmp/vend/f/*hanken*/files/hanken-grotesk-latin-{w}-normal.woff2')[0],f'{OUT}/a/hanken-{w}.woff2')
print(len(have),'viewpoints',RR,D['tour'])
