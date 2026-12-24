import cv2,numpy as np
def soft(p,o):
    a=cv2.imread(p); h,w=a.shape[:2]; v=(a[...,1].astype(np.float32)*256+a[...,0]); v=np.maximum(v,1)  # BGR: G hi, B lo = inverse distance
    P=w//8; pad=lambda x:cv2.copyMakeBorder(cv2.copyMakeBorder(x,0,0,P,P,cv2.BORDER_WRAP),P,P,0,0,cv2.BORDER_REPLICATE)
    v=pad(v); s=w/1024
    L=np.log(v); k=int(4*s)*2+1
    m=L
    for _ in range(3): m=cv2.medianBlur(m.astype(np.float32),5)
    q=np.clip((m-m.min())/(m.max()-m.min())*255,0,255).astype('uint8'); q=cv2.medianBlur(q,int(6*s)*2+1); mm=q.astype(np.float32)/255*(m.max()-m.min())+m.min()
    thin=np.abs(m-mm)>.12; m=np.where(cv2.dilate(thin.astype('uint8'),np.ones((3,3)))>0,mm,m).astype(np.float32)
    g=np.maximum(np.abs(cv2.Sobel(L,cv2.CV_32F,1,0,ksize=1)),np.abs(cv2.Sobel(L,cv2.CV_32F,0,1,ksize=1)))>.16
    dn=cv2.GaussianBlur(g.astype(np.float32),(0,0),9*s); x=np.clip((dn-.13)/(.30-.13),0,1); x=cv2.GaussianBlur(x*x*(3-2*x),(0,0),7*s)
    # clutter becomes one gentle relief
    iv=np.exp(m); W=g.astype(np.float32)*0+1; S=cv2.GaussianBlur(iv,(0,0),16*s); r=iv*(1-x)+S*x
    r=np.clip(r[P:-P,P:-P],1,65535).astype(np.uint16); out=np.zeros((h,w,3),np.uint8); out[...,1]=r>>8; out[...,0]=r&255; cv2.imwrite(o,out); return x[P:-P,P:-P]
if __name__=='__main__':
    import glob,os
    os.makedirs('depth2',exist_ok=True)
    for f in glob.glob('depth/*.png'): soft(f,'depth2/'+os.path.basename(f))
