import cv2,numpy as np,sys
def fin(a,seed=1,con=.30,lift=0.):
    """camera finish: gentle film contrast, highlight glow, crispness, light grain"""
    h,w=a.shape[:2]; f=a.astype(np.float32)/255; lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(lab); x=np.clip(L/100,0,1); s=x*x*(3-2*x); x=(1-con)*x+con*s; bl=cv2.resize(cv2.GaussianBlur(cv2.resize(x,(w//4,h//4),interpolation=3),(0,0),w/140),(w,h)); x=np.clip(x+.16*(x-bl),0,1)**(1-lift); f=cv2.cvtColor(cv2.merge([x*100,A*1.05,B*1.0]),cv2.COLOR_LAB2BGR)
    hi=np.clip(f-.90,0,1)*1.6; q=cv2.resize(hi,(w//4,h//4),interpolation=3); g=cv2.GaussianBlur(q,(0,0),w/220)*.35+cv2.GaussianBlur(q,(0,0),w/60)*.2; f=1-(1-np.clip(f,0,1))*(1-np.clip(cv2.resize(g,(w,h)),0,.6)); f+=.35*(f-cv2.GaussianBlur(f,(0,0),1.0)); n=np.random.default_rng(seed).normal(0,.007,(h,w)).astype(np.float32); f+=n[...,None]; return (np.clip(f,0,1)*255).astype('uint8')
if __name__=='__main__':
    for p,o in zip(sys.argv[1::2],sys.argv[2::2]): cv2.imwrite(o,fin(cv2.imread(p)),[1,93])
