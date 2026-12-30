# エルフィンを 手本の動画に合わせて 作り直す: python3 elfin_tsukuru.py 元.glb 出力.glb   (部品ごと: elfin_kami2.py=後ろ髪, elfin_bousi.py=帽子, elfin_fuku.py=服)
import sys,os,numpy as np;from nui import *
SRC,DST=sys.argv[1:3];n=Nui(SRC);NM=n.nm
M_=.001746            # 手本の 1画素(m)。 x=(px-360)*M_, y=(950-py)*M_
def addw(t,P,N,C,W,F):      # 表情つきの部品へ 足す: 重みは自分で決める。表情では 動かない
    P=np.asarray(P,float).reshape(-1,3);k=len(P);o=len(t['a']['POSITION']);n.addm(t,P,N,np.asarray(C,float).reshape(-1,3),np.zeros(k,int),F);W=W.reshape(k,-1);q=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,q,1);w=w/w.sum(1,keepdims=True);w8=np.round(w*255).astype(int);w8[:,0]+=255-w8.sum(1);t['a']['JOINTS_0'][o:]=q;t['a']['WEIGHTS_0'][o:]=w8
    for g in t['tg']:
        for q_ in g:g[q_][o:]=0
def wy(y,K_):       # 高さで 骨の重みを なめらかに変える K_=[(高さ,{骨:重み}),…] 上から
    y=np.asarray(y,float).ravel();r=np.zeros((len(y),len(NM)))
    for i in range(len(K_)-1):
        (y1,a),(y0,b)=K_[i],K_[i+1];q=(y<=y1)&(y>y0) if 0<i<len(K_)-2 else (y>y0 if i==0 and len(K_)>2 else y<=y1) if len(K_)>2 else np.ones(len(y),bool);t=np.clip((y[q]-y0)/(y1-y0),0,1)
        for k,x in a.items():r[q,NM.index(k)]+=x*t
        for k,x in b.items():r[q,NM.index(k)]+=x*(1-t)
    return r/r.sum(1,keepdims=True)
for f in os.environ.get('B','elfin_kami2,elfin_bousi,elfin_fuku,elfin_koshi,elfin_me').split(','):
    if os.path.exists(f+'.py'):exec(open(f+'.py').read())
for k_,L_ in n.new.items():
    for i_,p_ in enumerate(L_):
        if not np.isfinite(np.asarray(p_[0],float)).all() or not (np.asarray(p_[3]).sum(1)>.5).all():print("だめな部品",k_,i_,len(p_[0]),np.asarray(p_[0])[:2],np.asarray(p_[3]).sum(1).min())
n.save(DST)
