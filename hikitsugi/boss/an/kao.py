# 鼻・口・あご: 資料の頭の鼻と口をいちど なだらかにして, 絵の横顔の線(目の前のはしからの前後)に合わせる
_h0=SO.head; _H,_F=SD['head']; _n=len(_H); _ed=[set() for _ in range(_n)]
for t in _F:
    for q in range(len(t)): a_,b_=int(t[q]),int(t[(q+1)%len(t)]); _ed[a_].add(b_); _ed[b_].add(a_)
FL_=G['ch']-_ey; fy_=lambda f:_ey+FL_*f      # 0=目 1=あご
NZ={1:3.2,2:3.2,3:4.0}[AN]; PRF=[(0.,None),(.12,4.5),(.22,7.6),(.31,11.2),(.365,13.2+NZ),(.40,12.4+NZ*.8),(.455,8.8+NZ*.4),(.53,7.2+NZ*.3),(.60,7.4+NZ*.3),(.645,5.2+NZ*.2),(.70,5.2+NZ*.1),(.80,1.2),(.90,-1.6),(.965,-4.2)]      # (高さ, 目の前からの出っぱり)
# 第1・第2: 絵の横顔を 鼻先から 高さごとに読んだ数字(鼻先から何px うしろか)
_BK={1:[(.43,4.8),(.505,10.6),(.56,11.0),(.62,13.9),(.665,13.9),(.71,16.3),(.76,17.8),(.88,22.1),(.965,24.2)],2:[(.43,5.2),(.515,10.6),(.57,11.9),(.635,15.4),(.68,15.7),(.73,18.4),(.88,21.4),(.965,23.4)],3:[(.465,5.2),(.55,8.0),(.60,8.7),(.645,11.0),(.69,11.2),(.75,13.6),(.88,16.6),(.965,18.4)]}
if AN in _BK: _n0=13.2+NZ; PRF=[p for p in PRF if p[0]<=.366]+[(a,_n0-b) for a,b in _BK[AN]]
def headK(P):
    q=_h0(P)
    if len(q)!=_n: return q
    x=q[:,0]-X; y=q[:,1]; z=q[:,2].copy(); front=z>-14; w=np.exp(-(x/17.)**4)*np.clip((y-fy_(.06))/(FL_*.12),0,1)*np.clip((fy_(.97)-y)/(FL_*.10),0,1)*front
    nb=[np.array(sorted(e)) if e else np.array([i]) for i,e in enumerate(_ed)]; idx=np.where(w>.01)[0]
    for _ in range(60):
        m=np.array([z[nb[i]].mean() for i in idx]); z[idx]+=(m-z[idx])*w[idx]*.8
    from scipy.interpolate import PchipInterpolator as PC2
    # 鼻先・鼻の下の高さに ちょうど点が来るように, 近い点を上下に動かす(点がないと 角が切れて平らになる)
    for f_ in (.365,):
        cc=np.where((abs(x)<1.2)&front&(z>z[front].max()-34))[0]; i0=cc[abs(y[cc]-fy_(f_)).argmin()]; dy_=fy_(f_)-y[i0]; y0_=y[i0]; print('鼻先の点を動かす',round(float(dy_),2),'近くの点',np.round(np.sort(y[cc]-fy_(f_))[abs(np.sort(y[cc]-fy_(f_)))<9],1)); q[:,1]=y=y+dy_*np.exp(-(x/7.)**2-((y-y0_)/3.2)**2)*front
    sg=np.interp(y,[fy_(0),fy_(.2),fy_(.33),fy_(.42),fy_(.52),fy_(.65),fy_(.82),fy_(1.)],[5.4,5.2,5.6,6.8,10,13,16,18]); T=None
    for ps_ in range(3):      # 1回目は なめらかな線で大きく, 2・3回目は 残ったずれを そのまま直す
        gy=np.linspace(fy_(-.1),fy_(.965),60 if ps_==0 else 150); bt=BVHTree.FromPolygons([V((float(p),float(r_),float(t))) for p,r_,t in zip(x,y,z)],[tuple(int(j) for j in t) for t in _F]); gz=[]
        for v in gy: h_=bt.ray_cast(V((.3,float(v),400)),V((0,0,-1)))[0]; gz.append(h_.z if h_ is not None else np.nan)
        gz=np.array(gz); ok=~np.isnan(gz); gz=np.interp(gy,gy[ok],gz[ok])
        if ps_==0: gz=np.convolve(np.pad(gz,2,mode='edge'),[.1,.2,.4,.2,.1],'valid')
        cur=lambda v,gy=gy,gz=gz:np.interp(v,gy,gz)
        if T is None: e0=float(z[(abs(abs(x)-15)<2.5)&(abs(y-_ey)<3)&front].max()); T=PC2([fy_(f) for f,_ in PRF],[cur(fy_(0.))]+[e0+v for _,v in PRF[1:]])
        yc=np.clip(y,fy_(0.),fy_(.965)); dz=T(yc)-cur(yc); dep=np.clip(1-(cur(yc)-6*(x/20)**2-z-3)/30,0,1); dep=dep*dep*(3-2*dep); dz=dz*dep*(y>fy_(0.))
        print('顔 まん中のずらし',np.round((T(gy)-cur(gy))[::len(gy)//10],1)); z=z+dz*np.exp(-(x/sg)**2)
    q[:,2]=z
    # 顔のりんかくを 絵の正面の はばに合わせる(目より下)
    TW={1:([0,10,19,29,38,47,54,60],[44,42,38,33,27,20,11.5,4]),2:None,3:([0,10,18,33.6,44,49,55],[42,39,36,29.5,19.5,12.5,3.5])}[AN]
    if TW:
        gy=np.linspace(_ey,_ey+FL_,40); fr=q[:,2]>-22; w0=np.array([abs(q[(abs(q[:,1]-v)<2.4)&fr][:,0]-X).max() if ((abs(q[:,1]-v)<2.4)&fr).any() else np.nan for v in gy]); ok=~np.isnan(w0); w0=np.interp(gy,gy[ok],w0[ok]); w0=np.convolve(np.pad(w0,2,mode='edge'),[.1,.2,.4,.2,.1],'valid')
        rt=np.clip(np.interp(gy-_ey,*TW)/np.maximum(w0,1),.55,1.12); rt=1-(1-rt)*{1:.45,2:1,3:1}[AN]; kx=np.interp(q[:,1],gy,rt); bl=np.clip((q[:,1]-_ey-1)/11,0,1); bl=bl*bl*(3-2*bl); kx=1+(kx-1)*bl*np.where(fr,1,.8); print('顔はば',np.round(w0[::5],0),np.round(rt[::5],2)); q[:,0]=X+(q[:,0]-X)*kx
    return q
SO.head=headK
