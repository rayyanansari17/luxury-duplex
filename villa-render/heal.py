import cv2,numpy as np
def heal(a):
    '''paint over tiny pure-black specks where two mouldings meet on pale walls'''
    k=(a.max(2)<=12).astype('uint8'); n,l,s,_=cv2.connectedComponentsWithStats(k,connectivity=8); m=np.zeros_like(k); c=0; S=(a.shape[1]/4096)**2; g=cv2.cvtColor(a,6)
    for i in range(1,n):
        x,y,w,h,A=s[i]
        if not 12*S<A<5200*S or max(w,h)>170*a.shape[1]/4096 or not .3<y/a.shape[0]<.9: continue
        y0,y1,x0,x1=max(0,y-14),y+h+14,max(0,x-14),x+w+14; q=g[y0:y1,x0:x1]; r=cv2.dilate((l[y0:y1,x0:x1]==i).astype('uint8'),np.ones((9,9)))==0
        if r.any() and (np.percentile(q[r],12)>95 or (np.percentile(q[r],45)>105 and a[l==i].max()<=9)): m[y0:y1,x0:x1]|=(l[y0:y1,x0:x1]==i).astype('uint8'); c+=1
    if not c: return a,0
    return cv2.inpaint(a,cv2.dilate(m,np.ones((9,9))),5,cv2.INPAINT_TELEA),c
