import sys,cv2,numpy as np,subprocess
# python3 cmpb.py 名前 原画 S cx sole
n,art,S,cx,sole=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
i=cv2.imread('/home/claude/richika317/rogue-ascent/images/enemies/'+art,-1); H,W=i.shape[:2]; k=1.6 if W>700 else 1.8
def shot(url,out,w,h): subprocess.run(['python3','/home/claude/shot.py','http://localhost:8123/viewb.html?'+url,out,str(w),str(h)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return cv2.imread(out)
w,h=int(W*k),int(H*k); r=shot(f"m={n}&w={W/S}&x={(W/2-cx)/S}&y={(sole-H/2)/S}",'/tmp/b0.png',w,h)
a=cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA); al=a[...,3:]/255.; A=(a[...,:3]*al+225*(1-al)).astype('uint8')
m1=a[...,3]>100; m2=np.abs(r.astype(int)-225).max(2)>8; print('IoU',round((m1&m2).sum()/(m1|m2).sum(),4))
mix=cv2.addWeighted(A,.5,r,.5,0); cv2.imwrite(f'/home/claude/boss/{n}_cmp.png',np.vstack([np.hstack([A,r])]))
o=np.full_like(A,235); o[m1&~m2]=(60,60,230); o[m2&~m1]=(230,120,40); o[m1&m2]=mix[m1&m2]; cv2.imwrite(f'/home/claude/boss/{n}_ov.png',o)
shot(f"m={n}&w={W/S*3.3}&y={(sole-H/2)/S}&a=45,90,180,-45",f'/home/claude/boss/{n}_ang.png',2000,int(2000/3.3*H/W*1.15))
