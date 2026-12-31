# 裂けた布の 帯を 衣(KR=Koromo)の形にそって 重ねる(48章)。phi=0 前, 90 横, 180 後ろ
def KS(phi,y,k=1.,up=0):
    a=radians(phi); Y=float(np.clip(y,482,1478)); A=float(KR.Af(Y)); c,f,b=float(KR.Zc(Y)),float(KR.Zf(Y)),float(KR.Zb(Y)); s_,co=sin(a),cos(a); e=lambda v,p:np.sign(v)*abs(v)**p
    return A_(X+e(s_,.88)*A*k,y,c+((f-c) if co>0 else -(b-c))*e(co,.88)*k)
def boro(phi,y0,y1,w,mat,tone,d=0,soto=.05,hane=0,wt=None,yure=5,sg=11,saki=2,k0=1.015,rg=np.random.RandomState(4)):
    """1枚: phi から はじまり d 度ながれて y1 で終わる。soto=すそで外へ, hane=先の はね上がり"""
    f0=rg.rand()*6; m=9; P=[]; k0-=.022*(abs(sin(radians(phi)))<.62)*(cos(radians(phi))>0)*(k0<1.03)
    for i in range(m):
        t=i/(m-1); P.append(KS(phi+d*t**1.4+1.2*yure/6*sin(f0+t*5),y0+(y1-y0)*t-hane*max(0,(t-.72)/.28)**2,k0-.10*max(0,1-t/.30)**1.5+soto*t**2.2+.012*sin(f0+t*7)))
    P=np.array(P); ou=P-np.stack([np.full(m,float(X)),P[:,1],np.array([float(KR.Zc(min(1478,max(482,y)))) for y in P[:,1]])],1); o=unit(ou.mean(0)*A_(1,0,1)); s='L' if P[-1][0]>X else 'R'; wt=wt or (wAll if abs(sin(radians(phi)))<.28 else wS[s]); si=unit(np.cross(P[-1]-P[-3],o))
    hb=[(0,.10),(.14,.42),(.32,.80),(.55,.98),(.72,1.),(.84,.78),(.93,.40),(1,0)]
    taba(awase(P,3),w,wt,mat,tone,atsu=.13,out=o,haba=hb,seg=sg,ura=-.10)
    for q in range(saki):        # 裂けた先: わきから 分かれて はねる 小さな舌
        i=rg.randint(4,7); g=rg.choice((-1,1)); l=(y1-y0)*rg.uniform(.16,.30); b=P[i]+si*g*w*.45; e=P[min(m-1,i+2)]+si*g*w*rg.uniform(1.3,2.0)+o*rg.uniform(2,14)+A_(0,l*.35,0)
        taba([b-A_(0,l*.35,0),b+(e-b)*.3,b+(e-b)*.72+A_(0,l*.10,0),e],w*rg.uniform(.42,.62),wt,mat,tone-.05,atsu=.13,out=o,haba=[(0,.2),(.3,.95),(.6,.8),(.85,.4),(1,0)],seg=6,ura=-.10)
