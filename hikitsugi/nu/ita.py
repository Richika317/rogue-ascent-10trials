# 1枚ずつ なぞった布: 手本を方眼(hogan.py)で読んだ りんかくを そのまま 曲がった面へ。ふちに金
def kyoku(S,n=7):
    """S=[(点の列, 金のふちの太さ)] つぎ目は角, 列の中は なめらか → (まわり全部, [(なめらかな列,太さ)])"""
    O=[]; L=[]
    for i,(P,w) in enumerate(S):
        Q=[tuple(map(float,p)) for p in P]
        if i+1<len(S): Q=Q+[tuple(map(float,S[i+1][0][0]))]
        else: Q=Q+[tuple(map(float,S[0][0][0]))]
        Q=[q for j,q in enumerate(Q) if j==0 or q!=Q[j-1]]
        q=cr([(a,b,0) for a,b in Q],max(3,len(Q)*n))[:,:2] if len(Q)>2 else np.array(Q); O+=q[:-1].tolist(); L.append((q,w))
    return np.array(O),L
def ita(f,v,S,pos,out,wt,mo,mi,cls=None,fold=None,tone=0,itone=0,k=1.,sig=2.4,rad=None,step=8,tm=None,mirr=None,base=.66,th=1.7,tw=.55,hole=None,lo=0.,edge=0):
    P,L=kyoku(S)
    if mirr: P=np.c_[mirr-P[:,0],P[:,1]]; L=[(np.c_[mirr-q[:,0],q[:,1]],w) for q,w in L]
    m=MK.reg(P); po=(lambda x,y:pos(x,y)+out(x,y)*fold(x,y)[:,None]) if fold else pos
    if hole:
        for h in hole: m&=~MK.reg(kyoku([(h,0)])[0] if not mirr else np.c_[mirr-kyoku([(h,0)])[0][:,0],kyoku([(h,0)])[0][:,1]])
    r=m&cls if cls is not None and (m&cls).sum()>.12*m.sum() else m; ak=akarusa(f,v,r,mo,base=base,k=k,sig=sig,lo=lo,rad=rad); D=smp(cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)) if edge else None
    kiri(B,m,po,mo,mi,wt,out,lambda x,y:np.clip(ak(x,y)+tone-(edge*np.clip(1-D(x,y)/10,0,1) if edge else 0),-.48,.48),itone=itone,step=step,th=th,o=0,c=0,amin=60,eps=.7)
    for q,w in L:
        if not w: continue
        w0,w1=(w if isinstance(w,tuple) else (w,w)); n=max(5,int(nl(np.diff(q,axis=0),axis=1).sum()/16)); s=np.r_[0,np.cumsum(nl(np.diff(q,axis=0),axis=1))]; u=np.linspace(0,s[-1],n); x,y=np.interp(u,s,q[:,0]),np.interp(u,s,q[:,1]); R=po(x,y)+out(x,y)*1.6; o=out(x,y); t=np.linspace(0,1,n); W=w0+(w1-w0)*t
        tube(B,tm or GD,R,1.,wt,tw,out=lambda Q,o=o:o,raw=True,sharp=True,smooth=False,prof=list(zip(t,W)))
