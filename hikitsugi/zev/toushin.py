# 頭身を 立ち絵(原作 zev_st.png)に 合わせる(70章のあと, 1/2 19:37 本人「立ち絵の頭身を重視 / 動画だと細くて背が高い / アストラルとエルフィンを見習って」)
# 頭(髪の上〜あご)=1 として 立ち絵で 測った 高さ: あご0, ベルト上1.22, 短パンすそ1.82, タイツ上2.06, ブーツ上3.42, 底4.58 → 5.6頭身。動画のままだと 0,1.40,2.00,2.30,4.02,5.21 → 6.2頭身
# やり方: 骨ごとに「長さ方向・横・前後」の のび縮みを 決め, 重みで まぜる(服・革ひも・マントも 一緒に ついてくる)。頭は そのまま
def _pw(k,v):k,v=np.array(k,float),np.array(v,float);return lambda y:np.interp(y,k,v)
def _integ(k,s,y0):      # 高さごとの のび率 s を 足し合わせた 変かん(y0 で 0)
    g=np.linspace(-60,960,2041);r=np.interp(g,k,s);c=np.concatenate([[0],np.cumsum((r[1:]+r[:-1])/2*np.diff(g))]);c-=np.interp(y0,g,c);return lambda y:np.interp(y,g,c)
TK={'X':1.06,'Z':1.06}
def _tou():
    J={n:np.array(BP[n],float) for n in NB};PA={n:pa for n,pa,_ in BONES};M={}
    # 種類ごとの [高さの変かん, 横, 前後]
    def typ(n):
        m=n.rstrip('0123456789');
        if n in('head','ahoge') or n.startswith('kb'):return ('k',1,1,1)
        if n=='chest' or n.startswith('sako'):return ('k',1.02,.87,1.03)
        if n=='hips' or n=='root' or n=='kusari':return ('k',1.02,.98,1.03)
        if n.startswith('leg'):return ('leg',)
        if n.startswith('shin') or n.startswith('foot'):return ('shin',)
        if n.startswith('arm'):return ('k',.87,1.03,1.03)
        if n.startswith('fore'):return ('k',.84,1.03,1.03)
        if n.startswith(('hand','palm','weapon','fg')):return ('k',1.0,1.0,1.0)
        if n.startswith(('sd',)):return ('k',.87,1.0,1.02)
        if n.startswith(('tl','tm')):return ('k',1.02,.87,1.04)
        if n.startswith('ob'):return ('k',1.05,.875,1.05)
        raise KeyError(n)
    yl=_integ([0,150,166,285,300,415,432],[.975,.975,.80,.79,.79,.82,.90],432.);wl=_pw([0,60,120,150,175,240,290,360,420],[1.17,1.15,1.12,1.10,1.10,1.10,1.07,1.04,1.02]);zl=_pw([0,60,120,150,175,240,290,360,420],[1.08,1.08,1.10,1.10,1.10,1.10,1.07,1.05,1.03])
    def cx(s,y):return np.interp(y,[0,62,272,432],[28.5,28.5,26,33])*s
    N_={};
    def mp(n):
        t=typ(n)
        if t[0]=='k':
            k=np.array(t[1:],float);j,jn=J[n],N_[n];return (lambda P:jn+(P-j)*k),(lambda P:np.broadcast_to(1/k,P.shape))
        s=1 if n.endswith('L') else -1;a=N_['leg'+('L' if s>0 else 'R')];
        def f(P):y=P[:,1];c=cx(s,y);return np.stack([a[0]+(c-cx(s,432.))*1.0+(P[:,0]-c)*wl(y),a[1]+yl(y),a[2]+(P[:,2]-J['leg'+('L' if s>0 else 'R')][2])*zl(y)],1)
        def g(P):y=P[:,1];e=.5;dy=(yl(y+e)-yl(y-e))/(2*e);return np.stack([1/wl(y),1/dy,1/zl(y)],1)
        return f,g
    for n,pa,_ in BONES:
        if pa is None:N_[n]=J[n].copy()
        else:N_[n]=M[pa][0](J[n][None])[0]
        M[n]=mp(n)
    dy=J['head'][1]-N_['head'][1];return N_,M,dy
def toushin(K):
    N_,M,dy=_tou();ys=[]
    for p in K.L:
        P,N,W=p['P'],p['N'],p['W'];Q=np.zeros_like(P);G=np.zeros_like(P)
        for i,n in enumerate(NB):
            w=W[:,i]
            m=w>1e-4
            if not m.any():continue
            f,g=M[n];Q[m]+=f(P[m])*w[m,None];G[m]+=g(P[m])*w[m,None]
        s=W.sum(1,keepdims=True);p['P']=Q/s;p['N']=nz(N*G);ys.append(p['P'][:,1].min())
    lo=min(ys);hi=max(p['P'][:,1].max() for p in K.L if p['name']!='ahoge')
    for p in K.L:p['P']=p['P']-A_(0,lo,0)
    for i,(n,pa,_) in enumerate(BONES):BP[n]=N_[n]-A_(0,lo,0)
    hd=N_['head'][1]-lo-664;print('頭身: 全体',round(hi-lo,1),'頭のずれ',round(hd,1),'頭身',round((hi-lo)/129.,2));return hd
