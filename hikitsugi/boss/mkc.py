# 魔王の影: 絵の色分け(鋼 / 布 / 赤い宝石 / 光)
from dkc import *
_K={}
def mk(n,i):
    if (n,i) in _K: return _K[n,i]
    a=view(n,i); b=cv2.bilateralFilter(a,7,28,5); h=cv2.cvtColor(b,cv2.COLOR_RGB2HSV).astype(int); H,S,Vv=h[...,0]*2,h[...,1],h[...,2]; r,g,bl=[b[...,k].astype(int) for k in range(3)]; bg=(r>225)&(g>220)&(bl>225); k3=np.ones((3,3),np.uint8)
    red=((H>=322)|(H<=12))&(S>135)&(Vv>70)&~bg; vio=(H>=236)&(H<322)&(S>118)&(Vv>52)&~bg
    st=(S<100)&(Vv>74)&~red&~vio&~bg; st=cv2.morphologyEx(cv2.morphologyEx(st.astype(np.uint8),cv2.MORPH_CLOSE,k3),cv2.MORPH_OPEN,k3)>0
    hot=((H>=285)|(H<=8))&(Vv>150)&(S>40)&~bg&~st
    s=sil(n,i,22); _K[n,i]=dict(gold=st&s,red=red,vio=vio,lit=(Vv>42)&~st&~red&~bg&~vio,hi=(Vv>112)&~red&~bg&~vio&st,V=Vv,S=S,H=H,bg=bg,sil=s,hot=hot,rgb=b); return _K[n,i]
if __name__=='__main__':
    O=[]
    for i in (0,1,2):
        c=mk('maou_dark',i); o=np.full((1536,1024,3),255,np.uint8); o[c['sil']]=(30,25,35); o[c['lit']&c['sil']]=(80,70,90); o[c['vio']]=(90,50,220); o[c['red']]=(220,40,60); o[c['gold']]=(200,190,210); o[c['hi']]=(250,240,250); O.append(o)
    cv2.imwrite('/tmp/w/mkc.png',cv2.cvtColor(np.hstack(O),cv2.COLOR_RGB2BGR))
# ---- きれいな線の板 ----
def crv(P,n=5,cor=48):
    """点の列 → なめらかな線。きつく曲がる点(cor度より)は 角のまま残す"""
    P=[V((float(a),float(b))) for a,b in P]; m=len(P); C=[]
    for i in range(m):
        a,b=P[i]-P[i-1],P[(i+1)%m]-P[i]; C.append(a.length<1e-6 or b.length<1e-6 or degrees(a.angle(b))>cor)
    o=[]
    for i in range(m):
        a,b=P[i],P[(i+1)%m]; d=b-a; ta=d if C[i] else (b-P[i-1])*.5; tb_=d if C[(i+1)%m] else (P[(i+2)%m]-a)*.5; L=d.length; ta=ta*(L/max(ta.length,1e-6)); tb_=tb_*(L/max(tb_.length,1e-6)); k=max(1,min(n,int(L/6)))
        for j in range(k): t=j/k; o.append((a*(2*t**3-3*t*t+1)+ta*(t**3-2*t*t+t)+b*(3*t*t-2*t**3)+tb_*(t**3-t*t)))
    return [tuple(p) for p in o]
def mirh(P,cx=512): return list(P)+[(2*cx-x,y) for x,y in reversed(P) if abs(x-cx)>.6]
def plt8(B,bone,mat,P,fn,h=12,bev=14,off=0,back=9,out=(0,0,1),wt=None,holes=(),sd=-1,cx=512,ed=.20,tone=0,step=8,smooth=True,mp=None):
    q=crv(P) if smooth else list(P); hs=[crv(k) for k in holes]
    if mp: q=[mp(*p) for p in q]; hs=[[mp(*p) for p in k] for k in hs]
    elif sd>0: q=[(2*cx-x,y) for x,y in q][::-1]; hs=[[(2*cx-x,y) for x,y in k][::-1] for k in hs]
    blade(B,bone,mat,q,hs,fn,h,bev,off,back,tone,step,out,wt,ed)
def blade(B,bone,mat,O,H,fn,h,bev,off,back,tone,step,out,wt,ed=.2,rd=.26,lw=2.4):
    """なめらかな面の板: 稜線とふちだけが 細く明るい"""
    a=np.array(O); K=2; x0,y0=np.floor(a.min(0)).astype(int)-3; x1,y1=np.ceil(a.max(0)).astype(int)+3; m=np.zeros(((y1-y0)*K,(x1-x0)*K),np.uint8); f=lambda P:[np.round((np.array(P)-(x0,y0))*K).astype(np.int32)]
    cv2.fillPoly(m,f(O),1); [cv2.fillPoly(m,f(q),0) for q in H]; D0=cv2.distanceTransform(m,cv2.DIST_L2,5)/K; mx=D0.max(); sk=skeletonize(m>0)&(D0>lw*.9)
    # 枝の短い稜線は消す
    n_,lb,st,_=cv2.connectedComponentsWithStats(sk.astype(np.uint8),connectivity=8); sk=sk&(np.isin(lb,[k for k in range(1,n_) if st[k,4]>14])); ys,xs=np.where(sk); od=np.argsort(-D0[ys,xs]); oc=set(); g=[]; R=set()
    for i in od:
        x,y=xs[i]/K,ys[i]/K; k=(int(x/step*1.2),int(y/step*1.2))
        if k in oc: continue
        oc.add(k); p=(float(x+x0),float(y+y0)); g.append(p); R.add((round(p[0],2),round(p[1],2)))
    q=[]
    if mx>lw*2.2:
        for M in ((D0>lw).astype(np.uint8),(m-(cv2.dilate(sk.astype(np.uint8),np.ones((3,3)),iterations=int(lw*K*.9)))).clip(0,1).astype(np.uint8)&(D0>lw*1.6)):
            for c in cv2.findContours(M.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]:
                if len(c)>12: q+=[(float(p[0][0]/K+x0),float(p[0][1]/K+y0)) for p in c[::int(step*K*.9)]]
    if bev<mx*.8: q+=[p for p in grid(O,step*1.4) if 0<=int((p[1]-y0)*K)<m.shape[0] and 0<=int((p[0]-x0)*K)<m.shape[1] and D0[int((p[1]-y0)*K),int((p[0]-x0)*K)]>lw*2]
    G=list(g)
    for p in q:
        if all(abs(p[0]-r[0])+abs(p[1]-r[1])>lw*1.1 for r in g): G.append(p)
    v,F,D,_=tri(O,H,G,step)
    if not F: return
    P=[];Bk=[];C=[]
    for (x,y),d in zip(v,D):
        p,n=nrm(fn,x,y,out); k=min(1,d/bev); P.append(p+n*(off+h*(1-(1-k)**1.25))); Bk.append(p+n*(off-back*(1 if d>0 else 0))); r=(round(x,2),round(y,2)) in R and mx>lw*2.2; C.append((1.,.5+tone+(ed if d<=0 else rd if r else -.05),nz(x,y,0,.03)))
    N=len(v); Fr=[]
    for t in F:
        a_,b_,c_=[P[i] for i in t]; nq=nrm(fn,*v[t[0]],out)[1]; Fr.append(t if (b_-a_).cross(c_-a_).dot(nq)>=0 else t[::-1])
    B.put(bone,mat,P,Fr,C,True,None if wt is None else wt(P)); B.keep.add(len(B.P)-1)
    B.put(bone,mat,Bk,[t[::-1] for t in Fr],[(1.,.36,.5)]*N,True,None if wt is None else wt(P)); B.keep.add(len(B.P)-1)
def gemP(B,bone,x,y,z,w,h,d,n=(0,0,1),mat='r_gemR'): gem(B,bone,mat,x,y,z,w,h,d,n); B.WT[len(B.P)-1]=rigid(B,bone,len(B.P[-1][2]))
def toneV(c,k=1.15,ref=(('r_vioM',74),('r_crimM',104),('r_nigM',38)),bl=2.2):
    v=cv2.GaussianBlur(cv2.medianBlur(c['V'].astype(np.uint8),7).astype(np.float32),(0,0),bl); R=dict(ref)
    def f(x,y,mat): q=v[int(min(1535,max(0,y))),int(min(1023,max(0,x)))]; return float(np.clip((q-R.get(mat,60))/110*k,-.34,.30))
    return f
