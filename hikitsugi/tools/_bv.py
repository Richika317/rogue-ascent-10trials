from awase_bousi import *
p=np.load('bousi_hyo.npy');r,o=loss(p,True);d=hodoku(p);print(r);print({k:np.round(v,2).tolist() for k,v in d.items()})
C=np.array([(255,255,255),(200,200,200),(60,70,120),(210,170,160)]+[(255,255,255)]*6,'u1');X=[]
for i in range(0,23,3):
    a=C[REF[i][0]];b=C[o[i]];q=a.copy();f=REF[i][0];q[(o[i]>0)&(f==0)]=(60,60,235);q[(o[i]==0)&(f>=2)&(f!=9)]=(235,120,40);q[(o[i]==2)&(f==1)]=(200,60,200);X.append(np.concatenate([a[:92,20:-20],b[:92,20:-20],q[:92,20:-20]],0))
O=np.concatenate(X,1);cv2.imwrite('/tmp/yy/b0.png',cv2.resize(O,None,fx=1.4,fy=1.4,interpolation=cv2.INTER_NEAREST))
