# 顔の下半分の 輪かくを 手本の 7つの向き(0=正面へ向いた面, 90=真横)に 全部同時に 合わせる。数字は rin.py の絵から読んだ mm (左右の平均)。kami_astral.py から exec
_YT=[1293.5,1296,1300,1305,1310,1315,1320,1325,1330,1335,1340,1350,1360,1370]
_HT={90:[3,10,19,27.5,35.5,42.5,48.5,52,56,57.7,59.5,64,71,75],75:[20,26,34,42,50,58,63.5,68,72,75.5,78,82,86,88],60:[43,48,56,63.5,69.5,75,79.7,84,87.3,89.5,91,94,97,99],45:[62,66,71,76.5,81.5,87,91.5,94.5,97,98.3,99,100.3,102,103],
     30:[76,78,80.5,84,87,90,93,96,98,99.7,101,None,None,None],15:[81.5,83,86,89,92,95,98,100,102,104.5,107,None,None,None],0:[86,87,89.5,91.7,94,96.7,99.5,102.2,105,None,None,None,None,None]}
def _rin(fc):      # 読んだ点は 1mmほど ぶれる → 1〜2mm より離れない中で 一番なめらかで へこまない断面を選び(凡ジニアさんの教え), その断面へ 面を のせる
    P=fc['a']['POSITION'];q=P[:_NF].astype(float);y=q[:,1];q[:,1]=y+np.interp(y,[1.2975,1.305,1.315,1.328,1.338,1.347],[-.0055,-.0055,-.0050,-.0040,-.0018,0.])
    T_=fc['I'][(fc['I']<_NF).all(1)];ys=np.arange(1.2935,1.4105,.0015);TH=np.array([0,15,30,45,60,75,90]);nd=np.arange(-90,91,7.5);M=len(nd);dr=np.radians(7.5)
    def cast(q):      # 高さ×向き の 半径 (中心 x=0,z=.02)
        B=BVHTree.FromPolygons(q.tolist(),T_.tolist(),all_triangles=True);R=np.full((len(ys),len(PH)),np.nan)
        for i,t in enumerate(ys):
            for j,p in enumerate(np.radians(PH)):
                d=np.array((np.sin(p),0,np.cos(p)));h=B.ray_cast(Vector(np.array((0,t,.02))+d*.25),Vector(-d),.25)
                if h[0] is not None:R[i,j]=np.hypot(h[0][0],h[0][2]-.02)
        return R
    PH=np.arange(-150,151,5.);R0=cast(q);G=[]
    for th in TH:
        v=_HT[th];ok=[i for i,x in enumerate(v) if x is not None];G.append(PchipInterpolator(np.array(_YT)[ok]/1e3,np.array(v,float)[ok]/1e3,extrapolate=False)(ys))
    G=np.stack(G,1);old=np.full(G.shape,np.nan);phr=np.radians(PH)
    for i in range(len(ys)):
        r=R0[i];m=~np.isnan(r)&(np.abs(PH)<=130)&~((np.abs(r*np.sin(phr))<.017)&(ys[i]>1.336));x_=r*np.sin(phr);z_=.02+r*np.cos(phr)
        if m.sum()>3:old[i]=[np.max(x_[m]*np.sin(t)+z_[m]*np.cos(t)) for t in np.radians(TH)]
    Hs=np.zeros((len(ys),M));idx=[int(np.argmin(abs(nd-t))) for t in TH];idm=[int(np.argmin(abs(nd+t))) for t in TH]
    for i in range(len(ys)):
        A=[];b=[]
        for j in range(len(TH)):
            g,w=(G[i,j],1.) if not np.isnan(G[i,j]) else (old[i,j],.7)
            if np.isnan(g):continue
            for k in(idx[j],idm[j]):a=np.zeros(M);a[k]=w;A.append(a);b.append(w*g)
        rad=np.zeros((M,M))
        for k in range(1,M-1):rad[k,k-1]=rad[k,k+1]=1/dr**2;rad[k,k]=1-2/dr**2
        for k in range(2,M-1):A.append((rad[k]-rad[k-1])*.012);b.append(0.)
        A0,b0=np.array(A),np.array(b);ex=[]
        for _ in range(12):
            AA=np.vstack([A0]+[rad[k:k+1]*3. for k in ex]);bb=np.r_[b0,[.016*3.]*len(ex)];h=np.linalg.lstsq(AA,bb,rcond=None)[0];rr=rad@h;nw=[k for k in range(1,M-1) if rr[k]<.0155 and k not in ex]
            if not nw:break
            ex+=nw
        Hs[i]=h
    Hs=gf1(Hs,1.6,axis=0,mode='nearest');tf=np.arange(-90,91,1.);RT_=np.full((len(ys),len(PH)),np.nan)
    for i in range(len(ys)):
        c=CubicSpline(np.radians(nd),Hs[i]);t=np.radians(tf);h,hp=c(t),c(t,1);x=h*np.sin(t)+hp*np.cos(t);z=h*np.cos(t)-hp*np.sin(t);f=np.degrees(np.arctan2(x,z-.02));o=np.argsort(f);r=np.hypot(x,z-.02);RT_[i]=np.interp(PH,f[o],r[o],left=np.nan,right=np.nan)
    D=RT_-R0
    for i in range(len(ys)):      # 顔の横より うしろは なめらかに 0 へ
        m=~np.isnan(D[i])
        if m.sum()<2:D[i]=np.nan;continue
        a,b=PH[m].min(),PH[m].max();D[i]=np.interp(PH,np.r_[a-45,PH[m],b+45],np.r_[0,D[i][m],0])
    for i in range(len(ys)-2,-1,-1):
        if np.isnan(D[i]).any():D[i]=D[i+1]
    i3=int(np.argmin(np.abs(ys-1.3045)));D[:i3]=D[i3]
    ns=np.exp(-(np.abs(PH)[None]/15.)**4)*ss(1.330,1.340,ys)[:,None];D=D*(1-ns)*(1-ss(1.385,1.408,ys))[:,None];up=ss(1.332,1.345,ys)[:,None];Dg=np.stack([gf1(gf1(D,2.2,axis=0,mode='nearest'),1.4,axis=1,mode='nearest')])[0];D=D*(1-up)+Dg*up;D=gf1(gf1(D,.8,axis=0,mode='nearest'),.7,axis=1,mode='nearest')
    from scipy.interpolate import RegularGridInterpolator as RG_
    fq=np.degrees(np.arctan2(q[:,0],q[:,2]-.02));r=np.hypot(q[:,0],q[:,2]-.02);d=RG_((ys,PH),D)(np.c_[np.clip(q[:,1],ys[0],ys[-1]),np.clip(fq,-150,150)]);d=np.where(q[:,1]>ys[-1],0,d);rin=RG_((ys,PH),np.nan_to_num(R0,nan=.05))(np.c_[np.clip(q[:,1],ys[0],ys[-1]),np.clip(fq,-150,150)]);d*=np.clip(r/np.maximum(rin,.01),0,1.05);k_=(r+d)/np.maximum(r,1e-6);q[:,0]*=k_;q[:,2]=.02+(q[:,2]-.02)*k_
    R1=cast(q);hh=np.full(G.shape,np.nan)
    for i in range(len(ys)):
        rr=R1[i];m=~np.isnan(rr)&(np.abs(PH)<=130)
        if m.sum()>3:hh[i]=[np.max(rr[m]*np.sin(phr[m])*np.sin(t)+(.02+rr[m]*np.cos(phr[m]))*np.cos(t)) for t in np.radians(TH)]
    e=np.abs(G-hh)*1000;print('輪かくのずれ mm 平均%.1f 最大%.1f'%(np.nanmean(e),np.nanmax(e)),'向きごと',np.nanmean(e,0).round(1));P[:_NF]=q.astype('f4')
_rin(fc)
