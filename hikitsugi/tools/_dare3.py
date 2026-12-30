# エルフィン第3版: 公開版(kao_mae/elfin.glb)を土台に, 実測(hull_elfin.npz, oku/, tengun.npz)へ合わせて 部品を作り直す: python3 elfin3.py 出力.glb   環境 B=部品名,..
import sys,os,numpy as np,cv2;from nui import *
DST=sys.argv[1];n=Nui('kao_mae/elfin.glb');NM=n.nm;OF=np.array((8.,12.,10.))/1000       # モデル = 手本の立体 − OF
exec(open('elfin_tsukuru.py').read().split("def addw")[1].join(["def addw",""]).split("for f in os.environ")[0]) if 0 else None
def addw(t,P,N,C,W,F):
    P=np.asarray(P,float).reshape(-1,3);k=len(P);o=len(t['a']['POSITION']);n.addm(t,P,N,np.asarray(C,float).reshape(-1,3).clip(0,255),np.zeros(k,int),F);W=W.reshape(k,-1);q=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,q,1);w=w/w.sum(1,keepdims=True);w8=np.round(w*255).astype(int);w8[:,0]+=255-w8.sum(1);t['a']['JOINTS_0'][o:]=q;t['a']['WEIGHTS_0'][o:]=w8
    for g in t['tg']:
        for q_ in g:g[q_][o:]=0
def wy(y,K_):
    y=np.asarray(y,float).ravel();ys=np.array([a for a,_ in K_][::-1]);r=np.zeros((len(y),len(NM)))
    for b in {b for _,d in K_ for b in d}:r[:,NM.index(b)]=np.interp(y,ys,[d.get(b,0) for _,d in K_][::-1])
    return r/r.sum(1,keepdims=True)
lin=lambda c:np.where(np.asarray(c,float)/255<=.04045,np.asarray(c,float)/255/12.92,((np.asarray(c,float)/255+.055)/1.055)**2.4)*255
HZ=np.load('hull_elfin.npz');KK,DX,YY=HZ['K'],HZ['dx'],HZ['y1'];MM=.001746
class Me:      # 手本の1コマ: 画素 → 立体
    def __init__(s,a):z=np.load('oku/%03d.npz'%a);s.i=int(z['i']);s.d=z['d']*(1+(float(z['s'])-1)*.75)/1000;s.w=z['w'];s.r=np.radians(KK[s.i]);s.H=z['H']/1000;s.m=np.load('mask_elfin.npz')['F'][s.i]>0
    def p(s,u,v,d):X=(np.asarray(u,float)-360-DX[s.i])*MM;d=np.asarray(d,float);return np.stack([X*np.cos(s.r)+d*np.sin(s.r),(YY[s.i]-np.asarray(v,float))*MM*np.ones_like(X),-X*np.sin(s.r)+d*np.cos(s.r)],-1)-OF
    def muki(s):return np.array((np.sin(s.r),0,np.cos(s.r)))      # 手前の向き
    def px(s,P):P=np.asarray(P)+OF;return np.stack([360+DX[s.i]+(P[...,0]*np.cos(s.r)-P[...,2]*np.sin(s.r))/MM,YY[s.i]-P[...,1]/MM],-1)
for f in os.environ.get('B','elfin3_kami,elfin3_mae,elfin3_bousi,elfin3_fuku,elfin3_koshi,elfin3_me').split(','):
    if os.path.exists(f+'.py'):exec(open(f+'.py').read())
for k_,L_ in n.new.items():
    for i_,p_ in enumerate(L_):
        if not np.isfinite(np.asarray(p_[0],float)).all() or not (np.asarray(p_[3]).sum(1)>.5).all():print("だめな部品",k_,i_,len(p_[0]))

t=T_;k=t['keep'][t['I']].all(1);tr=BVHTree.FromPolygons(t['a']['POSITION'].astype(float).tolist(),t['I'][k].tolist(),all_triangles=True);LL=t['L'][t['I'][k][:,0]];nm_={b[1]:b[2]+'@%d'%b[3] for b in BAN};nm_.update({b[1]+1:b[2]+'@%d裏'%b[3] for b in BAN})
for (px,py) in ((.40,.38),(.44,.42),(.36,.52),(.30,.66),(.42,.70),(.40,.80),(.38,.85),(.27,.93),(.60,.10),(.56,.15),(.50,.36),(.70,.40),(.78,.55),(.55,.56)):
    X=(-.14+.20*px)*1.62;Y=(.88-.20*py)*1.62;o=Vector((-3,Y,X));d=Vector((1,0,0));r=[]
    for _ in range(4):
        h=tr.ray_cast(o,d)
        if h[0] is None:break
        r.append('%s x=%.3f'%(nm_.get(int(LL[h[2]]),'?%d'%LL[h[2]]),h[0].x));o=h[0]+d*1e-5
    print(px,py,r)
import json;json.dump(BAN,open('/tmp/yy/ban.json','w'));n.save(DST)
