import sys,cv2; from chk import look
a=cv2.imread('site2/p/lv2_d.jpg'); i=look(cv2.imread('site2/p/h0_d.jpg'),222,-12,88,1200,630); cv2.imwrite('site2/share.jpg',i,[1,86])
