# 第1形態の すそ(49章): とがった長い布を 1枚ずつ 重ねる。手本の 前・横・後ろの絵の 布の先(y と 奥ゆき)を読んだ。phi=0 前, 90 横, 180 後ろ
EXP('bezier')
rs=np.random.RandomState(23); Us=rs.uniform
_yk={sd:yoko(sd) for sd in (-1,1)}
def KS1(phi,y,k=1.,uchi=12):
    """白い布と 同じ面(前 Hf・後ろ Hb・横 yoko)の uchi だけ 内がわ。k>1 の分は 外へ"""
    a=radians(phi); Y=float(np.clip(y,540,1478)); A=float(Af(Y))*1.0; c,f,b=float(Zc(Y)),float(Zf(Y)),float(Zb(Y)); s_,co=sin(a),cos(a); sd=1 if s_>=0 else -1; r=abs(s_)**.9
    o=min(A*.985,A*r); z=float(Hf(512.+sd*o,Y)) if co>0 else float(Hb(512.+sd*o,Y)); z=max(c,z) if co>0 else min(c,z)
    lim=abs(float(_yk[sd](np.array([400.-z]),np.array([Y]))[0,0])-512); o=min(o,lim) if r>.55 else o; n_=unit(A_(sd*max(.05,r)*1.,0,(1 if co>0 else -1)*max(.05,1-r)*1.6)); q=A_(X+sd*o,y,z)-n_*uchi
    return q+n_*A_(1,0,1)*((k-1)*A)
def kire(phi,y0,y1,w,mat,tone,d=0,uc=12,soto=.0,hane=0,wt=None,ha=3,gr=.20,m=23,sori=None):
    """1枚の布: phi から d 度 ながれて y1 で とがる。soto=先で 外へ, hane=先の はね上がり, ha=ふちの ぎざぎざの数"""
    f0=rs.rand()*6; t=np.linspace(0,1,m); P=np.array([KS1(phi+d*u**1.5+1.3*sin(f0+u*4.5)*u,y0+(y1-y0)*(u-hane*max(0,(u-.62)/.38)**2),1+soto*u**2.3,uc+14*max(0,1-u/.3)**1.5) for u in t])
    for _ in range(6): P[1:-1]=P[1:-1]*.4+(P[:-2]+P[2:])*.3
    q_=np.clip((t-.45)/.55,0,1)**2; cb=max(0,-cos(radians(phi))); sb=sin(radians(phi)); P=P+q_[:,None]*A_(sb*(10+16*cb),0,-(58 if sori is None else sori)*cb)*min(1,(y1-y0)/330); P[:,1]-=q_*cb*(10 if y1>1380 else 24)
    T=unit(np.gradient(P,axis=0)); ou=P-np.stack([np.full(m,float(X)),P[:,1],np.array([float(Zc(min(1478,max(540,y)))) for y in P[:,1]])],1); o=unit(ou*A_(1,0,1)); o=unit(o-T*(o*T).sum(1,keepdims=True)); S_=np.cross(T,o)
    h=np.interp(t,[0,.12,.35,.6,.78,.9,1],[.55,.80,1.,1.02,.80,.46,0]); rl,rr=h.copy(),h.copy()
    sL,sR=np.zeros(m),np.zeros(m)
    for q in range(ha):       # 裂け目: 急に細くなって そのすぐ上が 下へ とがる
        i=rs.randint(int(m*.46),m-4); g=rs.randint(2); R_r,sh=((rl,sL),(rr,sR))[g]; c_=Us(.58,.80); R_r[i+2:]*=c_; R_r[i+1]*=(1+c_)/2-.08; R_r[i]*=Us(1.02,1.16); sh[i]+=Us(.3,1.0); sh[i+1]-=Us(0,.5)
    wv=np.sin(f0+t*3)*.5; L_=nl(np.diff(P,axis=0),axis=1).mean(); K=[(-1,-.04),(-.52,.10),(.0,.19),(.50,.10),(1,-.04)]; V_=[]
    for a_,b_ in K: r=rl if a_<0 else rr; sh=(sL if a_<-.9 else sR if a_>.9 else 0*t); V_.append(P+S_*(a_*r*w)[:,None]+o*((b_+.16*wv*a_)*w*np.minimum(1,h*1.3))[:,None]+T*(sh*L_)[:,None])
    V_=np.stack(V_,1); v=V_.reshape(-1,3); F=gridF(m,5); f=v[list(F[m*2][:3])]; F=F if np.dot(np.cross(f[1]-f[0],f[2]-f[0]),o[m//2])>0 else F[:,::-1]
    Tn=(.5+tone+gr*(t-.5)[:,None]-.16*np.clip(.18-t,0,1)[:,None]/.18+np.array([-.07,.01,.06,-.01,-.09])[None]).reshape(-1); e=P[-1]; w_=wt or (wAll if abs(sin(radians(phi)))<.28 else wS['L' if P[-1][0]>X else 'R'])
    put(B,mat,v,F,Tn,w_); put(B,ND if mat!=NL else NL,v-np.repeat(o,5,0)*1.6,F[:,::-1],Tn-.14,w_)
# (phi, y0, y1, 幅, 色, 明るさ, 流れ, k0, 外へ, はね)
SU=[ # 下の段: 床の近くまで
 (14,1010,1322,30,NV,-.04,-3,16,.0,0),(28,970,1385,40,ND,-.14,2,18,.0,0),(42,950,1456,46,NV,.03,0,20,.0,0),(57,940,1415,42,NV,-.12,3,22,.0,0),(72,930,1458,48,NV,.0,3,22,.0,0),(88,930,1462,50,ND,-.12,4,22,.0,0),(104,920,1464,52,NV,.02,4,20,.0,0),(120,920,1456,52,NV,-.12,2,20,.02,.04),(135,920,1450,50,NV,.04,0,20,.04,.06),(149,940,1446,48,ND,-.10,-3,18,.06,.06),(162,960,1440,42,NV,.05,-8,18,.02,.02),(173,990,1330,28,NV,-.08,-5,16,.0,0),
 # まん中の段: 後ろへ 長く流れる
 (98,850,1300,42,NV,.09,9,12,.01,.02),(115,830,1345,46,ND,-.05,9,12,.05,.06),(130,820,1356,46,NV,.12,6,12,.10,.11),(144,820,1300,42,NV,-.04,3,12,.15,.14),(158,840,1345,40,NV,.10,-3,12,.08,.10),(169,870,1270,32,NV,-.02,-6,12,.03,.04),
 # 上の段: 短く はねる
 (90,820,1190,34,NV,.14,9,4,.02,.0),(108,790,1215,36,ND,.03,11,5,.07,.07),(124,780,1165,36,NV,.15,9,6,.16,.15),(139,780,1120,34,NV,.0,6,8,.22,.20),(152,800,1160,32,NV,.12,0,10,.18,.16)]
for sd,s in SG:
    for ph,y0,y1,w,mt_,tn,d,uc,so,hn in SU: kire(sd*(ph+Us(-2,2)),y0+Us(-20,20),y1+Us(-10,10),w,mt_,tn*1.4+Us(-.03,.03),d=sd*d,uc=uc,soto=so,hane=hn,ha=rs.randint(1,4)); [kire(sd*(ph+g_*Us(5,9)),y0+(y1-y0)*.45,y1-Us(30,90),w*Us(.28,.42),mt_,tn-.07,d=sd*(d+g_*3),uc=uc+3,soto=so,hane=hn,ha=1,m=14) for g_ in (-1,1) if mt_!=NP and rs.rand()<.34]
    for i in range(5):      # すきまを うめる 細い布
        ph=rs.choice([Us(20,80),Us(80,172),Us(95,160)]); kire(sd*ph,Us(980,1120),Us(1300,1430),Us(18,26),NV,Us(-.16,.10),d=sd*Us(-3,5),uc=Us(16,26),soto=Us(.0,.04),hane=Us(0,.06),ha=3)
print('すその布',len(B.P))
