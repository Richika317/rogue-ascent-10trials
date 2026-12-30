# 翼 (3形態で共通): 絵の りんかくと 羽の重なりを読んで, 後ろへ反った面に 段をつけて張る
FM=globals()['FORM']; W_CF={1:dict(k=.80,ry=(470,360),rx=46,z=-118,ang=34,rt=(735,385)),2:dict(k=.86,ry=(470,360),rx=54,z=-120,ang=34,rt=(735,385)),3:dict(k=.92,ry=(480,500),rx=40,z=-96,ang=30,rt=(762,520))}[FM]
import cv2 as _cv
_w=_cv.imread(f'/home/claude/refs/nushi{FM}wing.png'); _H=1024
for v in (0,2):
    a=np.full((1536,1536,3),255,np.uint8); a[:]=np.median(_w[:20,v*1536:v*1536+1536].reshape(-1,3),0); a[200:1224]=_w[:,v*1536:v*1536+1536]; _cv.imwrite(f'/tmp/yy/nu/fw{FM}v{v}.png',a)
_ocls=MK.cls if not hasattr(MK,'_c0') else MK._c0
def clsw(v):
    H,S,V,_=MK.hsv(f'w{FM}',v); L=np.ones(H.shape,np.uint8); L[(S<70)&(V>=128)]=3; L[(S>=70)&(S<122)&(V>150)&(H>230)]=5; L[(V<66)|((V<100)&(S<100))]=2; L[(H>14)&(H<52)&(S>52)&(V>84)]=4; L[(V>150)&(S>150)&(H>262)]=6; return _cv.medianBlur(L,5)
def tsubasa(sd,s):
    cf=W_CF; v=0; L=clsw(v); S=MK.sil(f'w{FM}',v); _a=MK.hsv(f'w{FM}',v)[3]; _g=(np.abs(_a-_a[:20].reshape(-1,3).mean(0)).max(2)<7).astype(np.uint8); _n,_l,_s,_=_cv.connectedComponentsWithStats(_g); S=S&~np.isin(_l,[i for i in range(1,_n) if _s[i,4]>500]); xs=np.arange(1536)[None,:]; half=(xs<768) if sd<0 else (xs>=768); M=S&half; k=cf['k']; rx0,ry0=cf['rt']; ry0+=200; c,sn=cos(radians(cf['ang'])),sin(radians(cf['ang'])); wt=segw(B,[['wA'+s,'wB'+s,'wC'+s,'wD'+s]])
    dxf=lambda x:(rx0-x) if sd<0 else (x-(1536-rx0))
    def pos(off):
        def f(x,y): d=dxf(x)*k; yy=cf['ry'][0]+(y-ry0)*k; z=cf['z']-d*sn-.00042*np.maximum(d,0)**2+.00010*(yy-430)**2*-.6+off; return np.stack([X+sd*(cf['rx']+d*c),yy,z],-1)
        return f
    o=lambda x,y:np.broadcast_to(A_(-sd*sn,0,c),(len(x),3)); dark=(FM>1 and sd<0); base=(NV,NV) if FM==1 else ((ND,ND) if dark else (NH,NH)); mats={1:(NV,ND),2:((ND if FM<3 else NK),ND),3:(NH,NH),5:((NP if FM==1 else 'r_nuM'),)*2,6:(NV,NV)}
    ak=akarusa(f'w{FM}',v,M,base[0],sig=1.6,k=.9); rl=lambda x,y:12*ak(x,y); kiri(B,M,pos(0),*base,wt,o,ak,itone=-.04,step=8,th=2.4,fold=rl,hole=60)
    for n,m in mats.items():
        if m[0]==base[0]: continue
        q=MK.clean(M&(L==n),1,2,160)
        if q.any(): a2=akarusa(f'w{FM}',v,q,m[0],sig=1.6,k=.9); kiri(B,q,pos(2.),m[0],m[1],wt,o,a2,itone=-.04,step=8,th=1.4,fold=lambda x,y,a2=a2:12*ak(x,y),hole=60,amin=160); kiri(B,q,pos(-3.4),m[0],m[1],wt,o,a2,itone=0,step=9,th=1.,fold=lambda x,y,a2=a2:12*ak(x,y),hole=60,amin=160)
    g=MK.clean(M&(L==4),1,3,120)      # 金の骨: 丸く もり上がる
    if g.any() and FM<3:
        D=_cv.distanceTransform(g.astype(np.uint8),_cv.DIST_L2,5); hh=lambda x,y:np.minimum(16,D[np.clip(np.round(y).astype(int),0,1535),np.clip(np.round(x).astype(int),0,1535)]*1.3)
        for sg in (1,-1): kiri(B,g,pos(5*sg),GD,GD,wt,(lambda x,y,sg=sg:o(x,y)*sg),akarusa(f'w{FM}',v,g,GD,sig=1.4,k=.8),step=6,th=1.5,fold=hh,amin=120)
    if FM>1:      # 宝石
        q=MK.clean(M&(L==6),0,2,150); n_,lb,st,ce=_cv.connectedComponentsWithStats(q.astype(np.uint8))
        for i in range(1,n_):
            if 160<st[i,4]<4000 and st[i,3]>st[i,2]*1.25: p=pos(8)(np.array([ce[i][0]]),np.array([ce[i][1]]))[0]; gem(B,'chest',GM,*p,st[i,2]*k*.5,st[i,3]*k*.5,8,(-sd*sn,0,c)); B.WT[len(B.P)-1]=wt(B.P[-1][2])
for sd,s in SG: tsubasa(sd,s)
