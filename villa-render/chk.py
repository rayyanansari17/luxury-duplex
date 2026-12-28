import cv2,glob,sys,numpy as np
from fin import fin
sys.argv
def look(a,yaw,pit=0,fov=75,w=900,h=600):
    H,W=a.shape[:2]; f=w/2/np.tan(np.radians(fov/2)); x,y=np.meshgrid(np.arange(w)-w/2,h/2-np.arange(h)); d=np.stack([x,np.full_like(x,f),y],-1).astype(np.float32); d/=np.linalg.norm(d,axis=-1,keepdims=True)
    p=np.radians(pit); yy=d[...,1]*np.cos(p)-d[...,2]*np.sin(p); zz=d[...,1]*np.sin(p)+d[...,2]*np.cos(p)
    u=(np.arctan2(d[...,0],yy)+np.radians(yaw))/(2*np.pi)+.5; v=np.arccos(np.clip(zz,-1,1))/np.pi
    return cv2.remap(a,((u%1)*W).astype(np.float32),(v*H).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
if __name__=='__main__':
    R=[]
    for p in sorted(sys.argv[2:]):
        a=fin(cv2.imread(p),con=.26); print(p,a.shape); R.append(cv2.hconcat([look(a,0),look(a,180)]))
    cv2.imwrite(sys.argv[1],cv2.vconcat(R))
