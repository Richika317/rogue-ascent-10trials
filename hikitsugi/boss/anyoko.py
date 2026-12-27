# 横顔の線を 絵と3Dで 高さごとに測って重ねる → /tmp/yoko.png と 数字
import subprocess,sys,numpy as np,cv2
K=6; o=[]
E_={1:[(4,3.6),(9.5,9),(10.5,11.7),(12.5,15.5),(13.5,18),(16.5,23),(21.6,31),(23.6,37),(25.5,39.6)],2:[(5,4.5),(10,9),(12.3,12.8),(14.5,16.5),(17.6,22),(20.8,30),(23,38),(26,41)],3:[(4,5.5),(7.5,10.7),(9.5,14.5),(12.5,21),(15.5,30),(17.6,36),(21,38)]}
for n in map(int,sys.argv[1:] or (1,2,3)):
    S={1:262,2:266,3:248}[n]; ey={1:196,2:216,3:309}[n]; ch={1:256,2:276,3:364}[n]; to={1:1478,2:1500,3:1448}[n]+6; H=130; y0=ey-45
    a=cv2.imread(f'/home/claude/refs/angel{n}.png')[:, 1024:2048]; a=a[y0:y0+H]
    def line(im,bg,k,th,x0=0):      # 左から見て 最初の体の点
        m=abs(im.astype(int)-bg).max(2)>th; m[:,:int(x0*k)]=0; R=[]
        for v in range(H):
            r=m[int(v*k)]; x=np.nan; w=int(3*k)
            for q in np.nonzero(r)[0]:
                if r[q:q+w].mean()>.8: x=q/k; break
            R.append(x)
        return np.array(R)
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}_n&a=90&o={H*2/S}&y={(to-y0-H)/S}','/tmp/k6.png',str(H*2*K),str(H*2*K)],capture_output=True); b=cv2.imread('/tmp/k6.png')[:H*K+K]; M=line(b,b[3,3].astype(int),K,20)
    if n==1: M=line(b,b[3,3].astype(int),K,20,np.nanmin(M[40:70])+10)
    r=slice(int(45+.22*(ch-ey)),int(45+.46*(ch-ey))); nb=np.nanargmin(M[r])+r.start; na={1:357,2:967-644,3:1597-1288}[n]/4.954; A=line(a,a[3,3].astype(int),1,38); xa=np.nanmin(A[r])-25+{1:138,2:110,3:128}[n]/4.954; xb=M[nb]
    print(f'第{n} 鼻先の高さ 絵{na-45:.0f} 3D{nb-45}  下へ/絵/3D/差(+なら3Dが前に出すぎ):',[(d,e,round(float(M[int(round(nb+d))]-xb),1),round(float(e-(M[int(round(nb+d))]-xb)),1)) for e,d in E_[n][:-1]])
    W=H*K; up=cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); sh=lambda im,x:cv2.warpAffine(im,np.float32([[1,0,(25-x)*K],[0,1,0]]),(W,W),borderValue=(245,245,245)); u,w=sh(up,xa),sh(b,xb); w2=w.copy(); P=np.array([[25*K,(nb+.5)*K]]+[[(25+e)*K,(nb+.5+d)*K] for e,d in E_[n]],np.int32); cv2.polylines(w2,[P],False,(0,0,255),3); o.append(np.hstack([u,w,w2]))
cv2.imwrite('/tmp/yoko.png',np.vstack(o))
