# 破れた長い布の帯を重ねるスカート(第2・第3)。th=0 前, 90 横, 180 うしろ
def ssf(th,y,k=0,sd=1):
    q=radians(th); c,s_=cos(q),sin(q); f=abs(c)**.80*(1 if c>0 else -1); m=ZM(y); z=m+(ZF(y)-m)*max(0,f)-(m-ZK(y))*max(0,-f); o=WX(y)*abs(s_)**.80*(1 if s_>=0 else -1); wv=sin(th/6.2+y/150)*8*sst(660,900,y); n=V((sd*(max(.2,s_) if 8<th<172 else s_),-.05,c)).normalized(); return V((X+sd*o,y,z))+n*(k+wv)
def strip(sd,t0,t1,y0,y1,w0,w1,mat,k,tone=0.,seed=0,rag=1.):
    """帯1本: 上 t0(角度) から すそ t1 へ流れる。下半分は大きく裂け, 2〜3本の とがった先に分かれる"""
    r=random.Random(seed*7+int(t0)*3+int(y1)+(sd>0)); K=3.4; ph=r.uniform(0,6); H=y1-y0
    cen=lambda t:t0+(t1-t0)*t+1.6*sin(t*5+ph)*sst(.2,.8,t); wid=lambda t:(w0+(w1-w0)*min(1,t*1.4))*(1+.10*sin(t*6+ph))
    m=r.choice((1,2,2,3)) if w1>23 else r.choice((1,2)); cut=[0]+sorted(r.uniform(.32,.68) if m==2 else (.30,.66)[h]+r.uniform(-.07,.07) for h in range(m-1))+[1]; tips=[r.uniform(.90,1.02) for _ in range(m)]; tips[r.randrange(m)]=1.03; nk=[r.uniform(.56,.76) for _ in range(m+1)]; nk[0]=r.uniform(.62,.78); nk[-1]=r.uniform(.62,.78)
    pt=lambda u,t:((cen(t)+(u-.5)*wid(t))*K,y0+H*t); P=[pt(0,h*nk[0]/5) for h in range(6)]
    for h in range(m):
        a,b=cut[h],cut[h+1]; c=(a+b)/2+r.uniform(-.12,.12)*1.4+(.14 if t1>t0 else 0); T=tips[h]; n0,n1=nk[h],nk[h+1]
        for q in (.35,.7): t=n0+(T-n0)*q; P.append(pt(a+(c-a)*(q**1.6),t))      # 左のふち(ゆるい弓なり)
        P.append(pt(c,T))
        for q in (.7,.35): t=n1+(T-n1)*q; P.append(pt(b+(c-b)*(q**1.6),t))
        P.append(pt(b,n1))
    P+=[pt(1,h*nk[-1]/5) for h in range(4,-1,-1)]
    cloth_([(P,[])],lambda x,y:ssf(x/K,y,k*1.35*(1+.8*sst(700,1100,y))+13*sin(x/K/3.6+y/230)*sst(700,1150,y),sd),mat,mat,step=17,tone=lambda x,y:tone,fold=lambda x,y:.18*sin(x/K/2.4+ph+y/170)*sst(y0,y0+120,y)-.14*sst(.55,1,(y-y0)/H))
