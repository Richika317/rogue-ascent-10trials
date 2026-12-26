import cv2,sys
f,x0,y0,x1,y1,s,o=sys.argv[1],*map(int,sys.argv[2:6]),float(sys.argv[6]),sys.argv[7]; st=int(sys.argv[8]) if len(sys.argv)>8 else 50
a=cv2.imread(f)[y0:y1,x0:x1]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
for x in range(-(-x0//st)*st,x1,st): X=int((x-x0)*s); cv2.line(a,(X,0),(X,a.shape[0]),(255,120,0),1); cv2.putText(a,str(x),(X+2,14),0,.5,(255,0,0),1,cv2.LINE_AA)
for y in range(-(-y0//st)*st,y1,st): Y=int((y-y0)*s); cv2.line(a,(0,Y),(a.shape[1],Y),(0,150,0),1); cv2.putText(a,str(y),(2,Y-3),0,.5,(0,110,0),1,cv2.LINE_AA)
cv2.imwrite(o,a)
