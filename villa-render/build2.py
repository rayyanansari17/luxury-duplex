import json,os,sys,glob,shutil,base64,cv2,numpy as np
from fin import fin as fin0
from soft import soft
SRC,OUT=sys.argv[1],sys.argv[2]; q=.3048
for k in 'bhlza': os.makedirs(f'{OUT}/{k}',exist_ok=True)
d=json.load(open('nodes.json')); G=json.load(open('grid.json')); MAIN=list(d['nodes'])
def strip(p,W): a=cv2.imread(p); assert a is not None and a.shape[1]==W,(p,None if a is None else a.shape); return a
def seam(f):
    f=f.astype(np.float32); w=f.shape[1]; r=max(24,w//64); e=cv2.GaussianBlur((f[:,0]-f[:,-1])[:,None],(0,0),1.2)[:,0]; e=np.clip(e,-26,26); t=(.5*(1-np.arange(r)/r)**2)[None,:,None]; f[:,:r]-=e[:,None]*t; f[:,-r:]+=e[:,None]*t[:,::-1]; return np.clip(f,0,255).astype('uint8')
def fin(a,**k): p=a.shape[1]//16; return fin0(cv2.copyMakeBorder(a,0,0,p,p,cv2.BORDER_WRAP),**k)[:,p:-p]
Q=(cv2.IMWRITE_JPEG_QUALITY,84,cv2.IMWRITE_JPEG_OPTIMIZE,1); ok=[]
PT=os.environ.get('PART')
for n in (MAIN[int(PT)::2] if PT else MAIN):
    f=[f'{SRC}/{n}_{x}.jpg' for x in('band','top','bot')]
    if not all(map(os.path.exists,f)): print('missing',n); continue
    ok.append(n)
    if os.path.exists(f'{OUT}/h/{n}_15.jpg') and os.path.getmtime(f'{OUT}/h/{n}_15.jpg')>max(map(os.path.getmtime,f)): continue
    band,top,bot=seam(strip(f[0],8192)),seam(strip(f[1],4096)),seam(strip(f[2],4096)); hb=band.shape[0]; b0=(4096-hb)//2   # the band is centred on the horizon
    full=np.zeros((2048,4096,3),np.float32); w=np.zeros((2048,1,1),np.float32); s=cv2.resize(band,(4096,hb//2),interpolation=cv2.INTER_AREA).astype(np.float32); y0=b0//2; F=64
    r=np.ones(len(s),np.float32); r[:F]=np.linspace(0,1,F); r[-F:]=np.linspace(1,0,F); base=np.zeros((2048,4096,3),np.float32); base[:len(top)]=top; base[-len(bot):]=bot; m=np.zeros((2048,1,1),np.float32); m[y0:y0+len(s),0,0]=r; tmp=np.zeros_like(base); tmp[y0:y0+len(s)]=s; full=np.clip(base*(1-m)+tmp*m,0,255).astype('uint8')
    a=fin(full,con=.26,lift=.05); cv2.imwrite(f'{OUT}/l/{n}.jpg',cv2.resize(a,(768,384),interpolation=3),(1,72))
    for i in range(8): cv2.imwrite(f'{OUT}/b/{n}_{i}.jpg',a[(i>>2)*1024:(i>>2)*1024+1024,(i&3)*1024:(i&3)*1024+1024],Q)
    H=fin(band,con=.26,lift=.05)[1024-b0:1024-b0+2048]
    for i in range(16): cv2.imwrite(f'{OUT}/h/{n}_{i}.jpg',H[(i>>3)*1024:(i>>3)*1024+1024,(i&7)*1024:(i&7)*1024+1024],Q)
    from soft3 import soft as s3; s3(f'd5/{n}.png',f'{OUT}/z/{n}.png'); print(n,end=' ',flush=True)
if PT: sys.exit()
bits=lambda f:base64.b64encode(np.packbits((cv2.imread(f,0)>0).ravel(),bitorder='little').tobytes()).decode()
rad=lambda y,p:[round(float(np.radians(y)),3),round(float(np.radians(p)),3)]; box=lambda *b:[[round(v*q,3) for v in r] for r in b]; at=lambda x,y:[round(x*q,3),round(y*q,3)]
R=[('Landing and lift',"Lift 5'1\" × 4'7\"",(32.6,27.2),(344,-3),box((26.6,25.7,41,38.6))),('Hall',"12'5\" × 12'5\"",(33.2,22.9),(222,-9),box((23.3,13,36.3,25.7))),('Living room',"13'1\" × 12'2\"",(16.2,27.5),(336,-7),box((8,25.7,21.6,38.4))),('Balcony','',(6.3,35.4),(322,-7),box((-.4,33.2,8,38.6))),('Dining','',(22.5,15.6),(236,-10),box((13,8,23.3,17.5))),('Kitchen',"9'10\" × 7'10\"",(20.6,20.5),(298,-10),box((13.2,17.4,23.3,25.7))),
 ('Master bedroom',"12'6\" × 12'6\"",(26.2,9.7),(150,-12),box((23.2,-.4,36.3,12.9))),('Bedroom 3',"12'10\" × 12'6\"",(9.9,9.75),(208,-12),box((-.4,-.4,13.1,12.9))),('Bedroom 2',"12'10\" × 12'6\"",(9.6,15.0),(306,-12),box((-.4,12.9,13.1,25.8))),('Large bathroom',"7'7\" × 6'11\"",(4.4,28.5),(300,-12),box((-.4,25.8,8,33.2))),('Bathroom',"4'7\" × 7'10\"",(16.2,6.3),(196,-11),box((13.1,-.4,18.1,8.1))),('Dressing room',"4'7\" × 7'10\"",(20.6,6.0),(156,-8),box((18.1,-.4,23.2,8.1))),('Powder room',"4'3\" × 5'7\"",(24.4,34.2),(290,-12),box((22,32.3,26.6,38.6))),('Passage','',(24.6,28.3),(268,-5),box((21.6,25.7,26.6,32.3)))]
rooms=[dict(name=n,size=s,at=at(*a),look=rad(*l),box=b) for n,s,a,l,b in R]
T=lambda x,y,yw,p,r,pan=.8: dict(at=at(x,y),look=rad(yw,p),r=r,pan=pan)
tour=[T(32.6,27.2,344,-3,'Landing and lift',1.3),T(33.2,22.9,222,-9,'Hall',.5),T(28,21.4,140,-9,'Hall',.9),T(22.5,15.6,236,-10,'Dining',.7),T(20.6,20.5,298,-10,'Kitchen',.7),T(26.2,9.7,150,-12,'Master bedroom',-.9),T(34.4,9.6,240,-10,'Master bedroom',.6),T(9.9,9.75,208,-12,'Bedroom 3',.8),T(9.6,15,306,-12,'Bedroom 2',.6),T(4.4,28.5,300,-12,'Large bathroom',.9),T(24.6,28.3,268,-5,'Passage',.5),T(16.2,27.5,336,-7,'Living room',.6),T(6.3,35.4,322,-7,'Balcony',.7)]
D=dict(v=os.environ.get('V','15'),nodes=[dict(k=n,p=d['nodes'][n]['p']) for n in ok],grid=G,walk=bits('walk.png'),eye=bits('eye.png'),rooms=rooms,tour=tour,start=[*at(33.2,22.9),*rad(222,-8)],map=[-.5,12.2,13.2,12.7])
h=open('web/flat.src.html').read().replace('/*DATA*/null',json.dumps(D,separators=(',',':'))); open(OUT+'/index.html','w').write(h); shutil.copy('web/plan.svg',OUT); shutil.copy('web/logo_w.svg',OUT)
g=lambda p:glob.glob(p)[0]; shutil.copy(g('/tmp/vend/f/*marcellus*/files/marcellus-latin-400-normal.woff2'),OUT+'/a/marcellus.woff2'); shutil.copy(g('/tmp/vend/f/*hanken*/files/hanken-grotesk-latin-500-normal.woff2'),OUT+'/a/hanken-500.woff2'); print(len(ok),'viewpoints')
