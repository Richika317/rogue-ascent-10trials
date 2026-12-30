# 顔の面を 最初から なめらかに作り直す: 高さ×向き の数字の表(mm)だけで決まる。古い面の でこぼこは 使わない。kami_astral.py から exec
#  _HT = 向き(0=正面, 90=真横)ごとの 輪かくの出っぱり。1293〜1340 は 手本の絵(rin.py)から, その上は 手本の ななめの線と CC0 のお手本(ago.py)の つくりから。鼻は _HN で 別に足す
_YT=[1293.5,1296,1300,1305,1310,1315,1320,1325,1330,1335,1340,1350,1360,1370,1380,1390,1400,1420,1450,1470]
_HT={90:[3,10,19,27,34.5,41.5,47.5,51.3,55,56.8,58.5,62,65.5,69,72,74.5,76.5,79.5,81.5,82],75:[20,26,33.5,41,49,56.5,62.3,67,71,74.3,77,81,84,86.3,88,89.2,90.2,91.6,92.3,92],60:[42.5,47,54.5,61.5,67.5,73,78,82.5,86,88.3,90,93,95.3,97,98.3,99.2,99.9,100.9,101,100],45:[61.5,65,70,75,80,85.5,90,93,95.5,96.8,97.8,99.3,100.6,101.6,102.4,103,103.6,104.3,103.6,102],
     30:[75.5,77.5,80,83.3,86.3,89.3,92.3,95,97,98.4,99.4,100.4,100.9,101.3,101.9,102.6,103.2,104,103,101.2],15:[82,83.7,86.3,89.2,92,94.8,97.6,99.4,100.6,101.2,101.4,101,100.5,100.4,100.9,101.6,102.2,103,101.7,99.6],0:[85.3,86.8,89,91.3,93.7,96.2,98.8,100.2,101,101.3,101.2,100.5,99.8,99.6,100,100.7,101.3,102,100.6,98.4]}
_HN=([1315,1320,1325,1330,1335,1340,1343,1345.5,1347.5,1349.5,1352,1355,1358,1362,1366,1371],[0,.4,1.7,3.8,6.0,8.4,10.2,11.8,12.7,12.2,9.8,6.6,4.0,1.6,.5,0],[9,9,8.6,8,7.3,6.6,6.2,5.9,5.7,5.6,5.6,5.6,5.6,5.6,5.6,5.6])      # 鼻すじ: 高さ, 出っぱり, 半分の幅
def _rin(fc):
    P=fc['a']['POSITION'];q=P[:_NF].astype(float);y=q[:,1];q[:,1]=y+np.interp(y,[1.2975,1.305,1.315,1.328,1.338,1.347],[-.0055,-.0055,-.0050,-.0040,-.0018,0.])
    T_=fc['I'][(fc['I']<_NF).all(1)];ys=np.arange(1.2935,1.4705,.0015);TH=np.array([0,15,30,45,60,75,90]);nd=np.arange(-135,136,7.5);M=len(nd);dr=np.radians(7.5);PH=np.arange(-150,151,3.);phr=np.radians(PH);C0=.02
    def cast(q):
        B=BVHTree.FromPolygons(q.tolist(),T_.tolist(),all_triangles=True);R=np.full((len(ys),len(PH)),np.nan)
        for i,t in enumerate(ys):
            for j,p in enumerate(phr):
                d=np.array((np.sin(p),0,np.cos(p)));h=B.ray_cast(Vector(np.array((0,t,C0))+d*.25),Vector(-d),.25)
                if h[0] is not None:R[i,j]=np.hypot(h[0][0],h[0][2]-C0)
        return R
    R0=cast(q);G=np.stack([PchipInterpolator(np.array(_YT)/1e3,np.array(_HT[t],float)/1e3)(ys) for t in TH],1);G=gf1(G,1.6,axis=0,mode='nearest');Gk=G.copy();idx=[int(np.argmin(abs(nd-t))) for t in TH];idm=[int(np.argmin(abs(nd+t))) for t in TH]
    rad=np.zeros((M,M))
    for k in range(1,M-1):rad[k,k-1]=rad[k,k+1]=1/dr**2;rad[k,k]=1-2/dr**2
    def men(Gk):      # 出っぱりの表 → 断面の半径
        RT=np.full((len(ys),len(PH)),np.nan);tf=np.arange(-132,133,1.);Hs=np.zeros((len(ys),M))
        for i in range(len(ys)):
            A=[];b=[]
            for j in range(len(TH)):
                for k in(idx[j],idm[j]):a=np.zeros(M);a[k]=1.;A.append(a);b.append(Gk[i,j])
            a_=Gk[i,-1];zc=np.interp(ys[i],[1.2935,1.300,1.310,1.325,1.345,1.40],[.080,.068,.052,.032,.018,.012]);b_=np.interp(ys[i],[1.2935,1.31,1.33,1.36],[.010,.028,.05,.065])
            for k in range(M):      # 真横より うしろ: 耳のほうへ まるく つづく
                if abs(nd[k])>91:t=np.radians(abs(nd[k]));a=np.zeros(M);a[k]=.5;A.append(a);b.append(.5*(np.hypot(a_*np.sin(t),b_*np.cos(t))+zc*np.cos(t)))
            for k in range(2,M-1):A.append((rad[k]-rad[k-1])*.035);b.append(0.)
            A0,b0=np.array(A),np.array(b);ex=[]
            for _ in range(12):
                h=np.linalg.lstsq(np.vstack([A0]+[rad[k:k+1]*3. for k in ex]),np.r_[b0,[.0200*3.]*len(ex)],rcond=None)[0];rr=rad@h;nw=[k for k in range(1,M-1) if rr[k]<.0195 and k not in ex]
                if not nw:break
                ex+=nw
            Hs[i]=h
        Hs=gf1(Hs,1.6,axis=0,mode='nearest')
        for i in range(len(ys)):
            c=CubicSpline(np.radians(nd),Hs[i]);t=np.radians(tf);h,hp=c(t),c(t,1);x=h*np.sin(t)+hp*np.cos(t);z=h*np.cos(t)-hp*np.sin(t);f=np.degrees(np.arctan2(x,z-C0));o=np.argsort(f);RT[i]=np.interp(PH,f[o],np.hypot(x,z-C0)[o],left=np.nan,right=np.nan)
        return RT
    def sup(R):
        S=np.full(G.shape,np.nan)
        for i in range(len(ys)):
            m=~np.isnan(R[i])&(np.abs(PH)<=130)
            if m.sum()>3:S[i]=[np.max(R[i][m]*np.sin(phr[m])*np.sin(t)+(C0+R[i][m]*np.cos(phr[m]))*np.cos(t)) for t in np.radians(TH)]
        return S
    from scipy.interpolate import RegularGridInterpolator as RG_
    q0=q.copy();fq=np.degrees(np.arctan2(q0[:,0],q0[:,2]-C0));r=np.hypot(q0[:,0],q0[:,2]-C0);i3=int(np.argmin(np.abs(ys-1.3045)));pt=np.c_[np.clip(q0[:,1],ys[0],ys[-1]),np.clip(fq,-150,150)];rin=RG_((ys,PH),np.nan_to_num(R0,nan=.05))(pt)
    for kai in range(2):
        RT=men(Gk);RF=np.stack([np.interp(PH,PH[~np.isnan(l)],l[~np.isnan(l)]) if (~np.isnan(l)).sum()>1 else l for l in RT]);D=RT-R0
        for i in range(len(ys)):      # 顔の横より うしろ(120°まで)は なめらかに もとの形へ
            m=~np.isnan(D[i])
            m&=np.abs(PH)<=100
            if m.sum()<2:D[i]=np.nan;continue
            a,b=PH[m].min(),PH[m].max();D[i]=np.interp(PH,np.r_[a-32,PH[m],b+32],np.r_[0,D[i][m],0])
        for i in range(len(ys)-2,-1,-1):
            if np.isnan(D[i]).any():D[i]=D[i+1]
        D[:i3]=D[i3];d=RG_((ys,PH),D)(pt)*np.clip(r/np.maximum(rin,.01),0,1.05);up=1-ss(1.440,1.468,q0[:,1]);nr=r+d*up
        for i in range(len(ys)):
            if np.isnan(RF[i]).any():RF[i]=RF[min(i+1,len(ys)-1)]
        ab=RG_((ys,PH),np.nan_to_num(RF,nan=.05))(pt);w=ss(1.3035,1.3085,q0[:,1])*(1-ss(74,100,np.abs(fq)))*up*ss(.80,.92,r/np.maximum(rin,.01));nr=nr*(1-w)+ab*w
        k_=nr/np.maximum(r,1e-6);q=q0.copy();q[:,0]*=k_;q[:,2]=C0+(q[:,2]-C0)*k_
        if kai<1:er=np.nan_to_num(G-sup(cast(q)));er=np.stack([gf1(er[:,j],2.,mode='nearest') for j in range(len(TH))],1);er[:5]*=.3;Gk=Gk+.6*np.clip(er,-.002,.002)
    e=np.abs(G-sup(cast(q)))*1000;print('輪かくのずれ mm 平均%.1f 最大%.1f'%(np.nanmean(e[4:]),np.nanmax(e[4:])),'向きごと',np.nanmean(e[4:],0).round(1))
    # 目のくぼみ(浅い) と 鼻
    yy=q[:,1]*1e3;x=q[:,0]*1e3;fr=ss(0,.03,q[:,2]);q[:,2]-=.0058*np.exp(-((np.abs(x)-39)/25)**4)*np.exp(-((yy-1379)/21)**4)*fr
    h=PchipInterpolator(_HN[0],_HN[1])(np.clip(yy,_HN[0][0],_HN[0][-1]));s=np.interp(yy,_HN[0],_HN[2]);q[:,2]+=1e-3*h*np.exp(-np.abs(x/s)**1.9)*fr;P[:_NF]=q.astype('f4')
_rin(fc)
