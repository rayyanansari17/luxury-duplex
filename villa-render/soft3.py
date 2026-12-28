import cv2,numpy as np
def soft(p,o):
    """clean distance map: remove single stray points, keep every wall straight"""
    a=cv2.imread(p); h,w=a.shape[:2]; v=np.maximum(a[...,1].astype(np.float32)*256+a[...,0],1); P=16; L=np.log(cv2.copyMakeBorder(v,0,0,P,P,cv2.BORDER_WRAP)); m=cv2.medianBlur(cv2.medianBlur(L,5),5); r=np.clip(np.exp(m)[:,P:-P],1,65535).astype(np.uint16); out=np.zeros((h,w,3),np.uint8); out[...,1]=r>>8; out[...,0]=r&255; cv2.imwrite(o,out)
