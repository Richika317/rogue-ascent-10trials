# 絵から 色分けの りんかくだけ読む(色や絵は使わない)
import cv2,numpy as np
_c={}
def hsv(f,v):
    if (f,v) not in _c:
        a=cv2.cvtColor(cv2.imread(f'/tmp/yy/nu/f{f}v{v}.png'),cv2.COLOR_BGR2RGB); b=cv2.bilateralFilter(a,9,40,7); h=cv2.cvtColor(b,cv2.COLOR_RGB2HSV).astype(int); _c[f,v]=(h[...,0]*2,h[...,1],h[...,2],b.astype(int))
    return _c[f,v]
def sil(f,v,th=9):
    a=hsv(f,v)[3]; bg=np.median(np.concatenate([a[:20].reshape(-1,3),a[:,:6].reshape(-1,3)]),0); n=(np.abs(a-bg).max(2)<=th).astype(np.uint8); n=cv2.erode(n,np.ones((2,2),np.uint8)); _,L=cv2.connectedComponents(n); ed=set(np.unique(np.concatenate([L[0],L[:,0],L[:,-1],L[-1]])))-{0}; return ~(cv2.dilate(np.isin(L,list(ed)).astype(np.uint8),np.ones((2,2),np.uint8))>0)
def vio(f,v,s0=66): H,S,V,_=hsv(f,v); return (H>=236)&(H<=306)&(S>s0)&(V>40)
def lav(f,v): H,S,V,_=hsv(f,v); return (H>=236)&(H<=290)&(S>62)&(S<150)&(V>120)
def kin(f,v,mn=40,d=30,e=3):
    """金色の所: 赤−青 の差で見わける(白いピンクや 暗い紫と まちがえない)"""
    if ('k',f,v,d) not in _c: s=cv2.bilateralFilter(cv2.cvtColor(cv2.imread(f'/tmp/yy/nu/f{f}v{v}.png'),cv2.COLOR_BGR2RGB),5,24,4).astype(int); R,G,B=s[...,0],s[...,1],s[...,2]; g=(R-B>d)&(G-B>e)&(R>50); _c['k',f,v,d]=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    g=_c['k',f,v,d]; n,L,st,_=cv2.connectedComponentsWithStats(g); return np.isin(L,[i for i in range(1,n) if st[i,4]>=mn])
def reg(P,sh=(1536,1024)): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.round(np.array(P)).astype(np.int32)],1); return m>0
def clean(m,o=2,c=3,amin=200):
    m=m.astype(np.uint8); k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(c)),cv2.MORPH_OPEN,k(o)) if o else m; n,L,s,_=cv2.connectedComponentsWithStats(m,connectivity=4); return np.isin(L,[i for i in range(1,n) if s[i,4]>=amin])
def outl(m,eps=1.,hole=120,K=3):
    """りんかく → [(外, [穴])]"""
    M=cv2.resize(m.astype(np.uint8)*255,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); M=(cv2.GaussianBlur(M,(0,0),K*.8)>127).astype(np.uint8); C,h=cv2.findContours(M,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=[]
    ap=lambda c:[(p[0][0]/K,p[0][1]/K) for p in cv2.approxPolyDP(c,eps*K,True)]
    for i,c in enumerate(C):
        if h[0][i][3]>=0 or cv2.contourArea(c)<60*K*K: continue
        H=[]; j=h[0][i][2]
        while j>=0:
            if cv2.contourArea(C[j])>hole*K*K: H.append(ap(C[j]))
            j=h[0][j][0]
        P=ap(c)
        if len(P)>2: o.append((P,H))
    return o
if __name__=='__main__':
    import sys; f=int(sys.argv[1]); O=[]
    for v in range(4):
        a=np.full((1536,1024,3),255,np.uint8); s=sil(f,v); a[s]=(210,210,210); a[vio(f,v)&s]=(90,40,170); a[lav(f,v)&s]=(160,140,230); O.append(a)
    cv2.imwrite('/tmp/yy/nu/m.png',cv2.cvtColor(cv2.resize(np.hstack(O),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
def cls(f,v,med=7):
    """1 紫 2 黒 3 白 4 金 5 うす紫"""
    H,S,V,_=hsv(f,v); L=np.zeros(H.shape,np.uint8); L[:]=1; L[(V<78)&((S<125)|(V<46))]=2; L[(S<62)&(V>=120)]=3; L[(S>=62)&(S<112)&(V>150)]=5; L[(H>12)&(H<55)&(S>44)&(V>70)]=4; return cv2.medianBlur(L,med)
