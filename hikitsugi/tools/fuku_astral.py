# アストラルの服を 手本の動画に合わせて 縫い直す: python3 fuku_astral.py 元.glb 出力.glb
import sys,numpy as np; from nui import *
SRC,DST=sys.argv[1:3]; n=Nui(SRC); rng=np.random.default_rng(3)
KURO=np.array((14,10.5,11.5));KURO2=np.array((19,15,17));AKA=np.array((128,5,12));AKA2=np.array((58,2,6));SIRO=np.array((214,210,222));SIRO2=np.array((150,146,172));KIN=np.array((128,84,42));KIN2=np.array((165,116,62))
# ---- 外す部品 ----
A='Arm_L'
n.prim(A,'body');M=n.g.j
cap=[p for p in n.T if p['mn']==A and p['mat']=='body'][1];cap['keep'][:]=0;[p for p in n.T if p['mn']==A and p['mat']=='metal'][1]['keep'][:]=0      # 前のマント
n.drop(A,'body',[1,2,5,115,110,143,172,233,11,10,109,122,124,123,148,4,8,9,74,70,84,86,67]); n.drop(A,'metal',[16,12,19,43,150,159,167,186,154,158,149,165,170,187,188,151,85])
n.drop(A,'line',list(range(18,42))+[48,49,50,52,54,64])
isg=lambda c:c[0]>60 and c[1]>30 and c[1]<130 and c[2]<80
n.drop(A,'metal',box=(.07,1.0,-.12,.29,1.30,.14)); n.drop(A,'metal',box=(-.24,1.05,-.09,-.055,1.28,.11)); n.drop(A,'body',box=(.115,.98,-.12,.30,1.29,.10)); n.drop(A,'body',box=(-.24,1.04,-.08,-.10,1.28,.10))
n.drop(A,'metal',box=(.12,.37,-.13,.31,.83,-.03)); n.drop(A,'body',box=(.12,.37,-.13,.31,.83,-.03))
n.drop(A,'body',box=(-.09,1.08,.09,.07,1.21,.15),col=lambda c:c[0]>40 and c[1]<20)
n.drop(A,'body',[60,61,94,96,79,81,82,83,66,69,71,72,80,87,91]);n.drop(A,'metal',[106,110,113]);n.drop(A,'body',[120,121]);n.drop(A,'metal',[54,112])      # 前の肩当ての もよう・前のマントの えり
t_=n.prim(A,'body')
for c_ in(56,58):       # ケープの下に かくれる 上着の肩を 少し内へ(層の間を あける)
    q_=(t_['L']==c_);P_=t_['a']['POSITION'];k_=ss(.062,.085,np.abs(P_[q_,0]))*ss(1.13,1.17,P_[q_,1]);P_[q_,0]*=(1-.13*k_).astype('f4');P_[q_,1]-=(.012*k_).astype('f4')
for k_,dx_,dy_ in((82,.004,.017),(128,.010,.017)):t_=n.prim(A,'metal');q_=t_['L']==k_;t_['a']['POSITION'][q_]+=np.array((dx_,dy_,-.001),'f4')
n.bvh()
exec(open('pete.py').read())
def curve(ctrl,t):
    c=np.array(ctrl,float);return np.stack([PchipInterpolator(c[:,0],c[:,i])(t) for i in range(1,c.shape[1])],-1)
ib0=np.array(n.g.arr(M['skins'][0]['inverseBindMatrices'])[0]).reshape(-1,4,4).transpose(0,2,1);B0={b:np.linalg.inv(ib0[i])[:3,3] for i,b in enumerate(n.nm)};a68=np.radians(68.);J0=B0['armL'];Rz=np.array([[np.cos(a68),-np.sin(a68),0],[np.sin(a68),np.cos(a68),0],[0,0,1]])
def tp(P,wa):P=np.asarray(P,float);wa=np.asarray(wa)[...,None];return P*(1-wa)+((P-J0)@Rz.T+J0)*wa      # 形 → 手本のTポーズ (wa=腕の重み)
def tpi(P,wa):      # 手本のTポーズ → 形
    P=np.asarray(P,float);wa=np.broadcast_to(np.asarray(wa,float),P.shape[:-1]);O=P.copy()
    for i in np.ndindex(wa.shape):M_=np.eye(3)*(1-wa[i])+Rz*wa[i];O[i]=np.linalg.solve(M_,P[i]-wa[i]*(J0-Rz@J0))
    return O
iaL=[i for i,b in enumerate(n.nm) if b in('armL','foreL','handL')]
from scipy.ndimage import gaussian_filter as GF
# ---- 肩のケープ(右=黒, 左=赤) ----
def cape(sx,Nc,Hc,bul,R,K,col,back,gap,fold):
    f=np.linspace(-1,1,K);a=curve(Nc,f);b=curve(Hc,f);sh=np.array((.11*sx,1.2,0.));m=(a+b)/2;o=nz((m-sh)*[1,0,1]);m=m+o*bul[0]+np.array((0,bul[1],0));s=np.linspace(0,1,R)[:,None,None]
    P=(1-s)**2*a+2*s*(1-s)*m+s*s*b;w=fold(f[None,:],s[...,0]);c=np.zeros_like(P);d=P-sh;d[...,1]=0;d=nz(d);P=P+d*w[...,None]
    ax=lambda y:(sx*(.095+max(0,1.2-y)*.36),.002);P0_=P.copy();P=n.wrap(P,ax,gap,.16,3);A_=np.array([[ax(y) for y in q] for q in P0_[...,1]]);r0=np.hypot(P0_[...,0]-A_[...,0],P0_[...,2]-A_[...,1]);D_=P-P0_;bad=r0<.034      # 軸に近すぎる点は 向きが ひっくり返る → となりの動きから 決める
    for c_ in range(K):
        ok=np.where(~bad[:,c_])[0]
        for r_ in np.where(bad[:,c_])[0]:D_[r_,c_]=np.nan if not len(ok) else D_[ok[np.argmin(np.abs(ok-r_))],c_]*.6
    D2=np.stack([GF(D_[...,i_],(.8,1.6),mode='nearest') for i_ in range(3)],-1);wb_=GF(bad.astype(float),(1.,2.),mode='nearest')[...,None];wb_=np.clip(wb_*2.5,0,1);P=P0_+D_*(1-wb_)+D2*wb_;sd=(1+w*22).clip(.62,1.35)
    W=n.wts(P.reshape(-1,3),bones=['chest','arm','fore'],mats=('body','metal'),k=24);W=W.reshape(R,K,-1)
    for _ in range(10):q=np.pad(W,((1,1),(1,1),(0,0)),mode='edge');W=(q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:]+W*2)/6
    bk=np.asarray(back,float)*np.ones((R,K,1));tp=ss(.20,.10,s[...,0])[...,None]*np.ones((1,K,1));bk=bk*(1-tp)+np.array((9.,6,7))*tp      # えり元の 裏は 黒
    N=n.sheet(P,col,bk,W,d,.004,sh=sd);return f,P,N,W
def on(P,N,W,pts,k=1,off=.003):       # (列0..1, 行0..1) の点を 布の上の位置に
    from scipy.ndimage import map_coordinates as mc
    R,K=P.shape[:2];pts=np.array(pts,float);t=np.linspace(0,1,k*(len(pts)-1)+1);u=np.interp(t,np.linspace(0,1,len(pts)),pts[:,0])*(K-1);v=np.interp(t,np.linspace(0,1,len(pts)),pts[:,1])*(R-1);g=lambda X:np.stack([mc(X[...,i],[v,u],order=1,mode='nearest') for i in range(X.shape[-1])],-1)
    q=nz(g(N));return g(P)+q*off,q,g(W)
def edge(P,N,W,w,h=.002,col=KIN,sides=('bot','l','r'),off=.0015):
    L=[]
    if 'l' in sides:L+=[(0,v) for v in np.linspace(.06,1,P.shape[0])]
    if 'bot' in sides:L+=[(u,1) for u in np.linspace(0,1,P.shape[1])]
    if 'r' in sides:L+=[(1,v) for v in np.linspace(1,.06,P.shape[0])]
    q,m,ww=on(P,N,W,L,1,off);n.rt(q,m,w,h,col,ww)
Nr=[(-1,-.066,1.226,.072),(-.4,-.078,1.258,.045),(0,-.088,1.268,.0),(.5,-.075,1.262,-.045),(1,-.03,1.255,-.066)]
Hr=[(-1,-.112,1.088,.112),(-.6,-.162,1.100,.086),(-.2,-.202,1.104,.040),(.2,-.212,1.104,-.016),(.6,-.172,1.106,-.066),(1,-.095,1.112,-.092)]
f,P,N,W=cape(-1,Nr,Hr,(.024,.023),15,43,KURO,AKA,.0065,lambda f,s:.0045*s**1.4*(np.sin(f*9+.6)+.5*np.sin(f*17+2)))
edge(P,N,W,.0062,.0024);C_=lambda L,w=.0024,c=KIN2:n.rt(*(lambda q:(q[0],q[1],w,.0016,c,q[2]))(on(P,N,W,L,6)))
C_([(.03,.80),(.12,.86),(.30,.88),(.50,.89)],.0018)
C_([(.10,.10),(.16,.42),(.24,.66),(.33,.88)],.0024);C_([(.16,.08),(.22,.40),(.30,.63),(.40,.88)],.0024)      # 胸から そで口への2本
C_([(.44,.88),(.47,.46)],.0024);C_([(.47,.46),(.66,.84)],.0024);C_([(.07,.80),(.12,.62)],.0018);C_([(.12,.62),(.20,.88)],.0018)                                    # 山形
Nl=[(-1,.098,1.190,.088),(-.4,.108,1.232,.052),(0,.112,1.246,.0),(.5,.104,1.240,-.045),(1,.04,1.250,-.066)]
Hl=[(-1,.128,1.030,.100),(-.8,.165,1.040,.090),(-.4,.224,1.062,.058),(0,.246,1.076,.000),(.5,.212,1.080,-.066),(1,.105,1.100,-.098)]
f,P,N,W=cape(1,Nl,Hl,(.026,.012),17,43,AKA,AKA2,.0045,lambda f,s:.005*s**1.4*(np.sin(f*8+1.1)+.5*np.sin(f*15+.4)))
edge(P,N,W,.0068,.0026);PL,NL,WL=P,N,W
q,m,w=on(P,N,W,[(.05,.87),(.13,.90),(.22,.90)],5);n.rt(q,m,.0018,.0012,KIN2,w,taper=np.linspace(1,.1,len(q)))
Fq=tp(P.reshape(-1,3),W.reshape(-1,W.shape[-1])[:,iaL].sum(1));FR=lambda x,y:divmod(int(np.argmin(np.where(Fq[:,2]>.02,np.hypot(Fq[:,0]-x,Fq[:,1]-y),9))),P.shape[1]);r1_,c1_=FR(.180,1.126);r2_,c2_=FR(.247,1.192);print('星',r1_,c1_,r2_,c2_,P.shape)
for r_,c_,sz,ln,tw in((r1_,c1_,.040,(.88,.50,.84,.50,1.18,.50,.84,.50),.10),(r2_,c2_,.025,(1,.8,1.05,1.05,.8),-.2)):       # 金の星2つ
    q,m,w=P[r_,c_][None]+N[r_,c_]*.004,N[r_,c_][None],W.reshape(P.shape[0],P.shape[1],-1)[r_,c_][None];up=np.array((np.sin(tw),np.cos(tw),0));n.hoshi(q[0],m[0],up,sz,KIN2,w[0],ln,.36 if len(ln)>5 else .40,.26,.05)
# ---- 白い肩当て ----
KT=[(-1.,[(.106,1.258,.070),(.1055,1.249,.082),(.107,1.239,.091),(.110,1.228,.098),(.116,1.217,.102),(.124,1.211,.105),(.133,1.207,.107)]),
(-.78,[(.107,1.264,.056),(.120,1.262,.080),(.134,1.251,.096),(.146,1.236,.105),(.152,1.222,.108),(.155,1.211,.110),(.157,1.204,.112)]),
(-.50,[(.111,1.270,.040),(.130,1.274,.068),(.151,1.261,.087),(.166,1.240,.098),(.171,1.216,.101),(.174,1.198,.104),(.178,1.181,.109)]),
(-.22,[(.116,1.280,.020),(.138,1.283,.040),(.163,1.273,.055),(.183,1.253,.066),(.192,1.232,.072),(.201,1.211,.078),(.211,1.194,.086)]),
(.02,[(.120,1.283,.0),(.142,1.286,.002),(.169,1.278,.004),(.189,1.260,.006),(.201,1.242,.008),(.219,1.232,.010),(.244,1.225,.012)]),
(.35,[(.114,1.277,-.026),(.137,1.281,-.046),(.163,1.271,-.060),(.183,1.252,-.070),(.193,1.233,-.074),(.206,1.218,-.077),(.220,1.208,-.082)]),
(.68,[(.108,1.268,-.046),(.125,1.268,-.074),(.143,1.256,-.090),(.156,1.238,-.099),(.162,1.218,-.102),(.165,1.203,-.104),(.169,1.194,-.107)]),
(1.,[(.100,1.262,-.060),(.103,1.254,-.078),(.106,1.243,-.090),(.110,1.230,-.097),(.114,1.217,-.101),(.119,1.207,-.103),(.125,1.200,-.105)])]
f=np.linspace(-1,1,61);R=27;kf=np.array([k for k,_ in KT]);KP=np.array([p for _,p in KT]);KP[:,0,1]+=.017*(1-kf**2*.8);KP[:,1,1]+=.007*(1-kf**2*.8);KP[:,0,0]-=.004;KP[:,1:4,1]-=np.array((.007,.007,.004))*(1-kf**2*.8)[:,None];sv=np.linspace(0,1,7);P=PchipInterpolator(sv,PchipInterpolator(kf,KP,axis=0)(f),axis=1)(np.linspace(0,1,R)).transpose(1,0,2);_h=ss(1.195,1.255,P[...,1]);P[...,2]*=np.where(P[...,2]>0,1-.30*_h,1-.36*_h);s=np.linspace(0,1,R)[:,None]
wa=.10+.34*ss(.25,1.,s)*np.ones((1,61));P=tpi(P,wa);PLf=PL.reshape(-1,3)      # 首がわは 胸に, すそは 腕に少しつく
i=cKDTree(PLf);d,ix=i.query(P.reshape(-1,3));q=((P.reshape(-1,3)-PLf[ix])*NL.reshape(-1,3)[ix]).sum(1);ad_=(np.maximum(0,.008-q)*(d<.03)*(q>-.045)).reshape(R,61)
for _ in range(6):q_=np.pad(ad_,1,mode='edge');ad_=np.maximum(ad_*.7,(q_[:-2,1:-1]+q_[2:,1:-1]+q_[1:-1,:-2]+q_[1:-1,2:])/4)
P=P+nz(P-np.array((.12,1.17,0)))*ad_[...,None]
from scipy.ndimage import gaussian_filter as GF
P=np.stack([GF(P[...,i],(.7,.9),mode='nearest') for i in range(3)],-1);W=np.stack([n.W({'chest':1},1)[0]*(1-x)+n.W({'armL':1},1)[0]*x for x in wa.ravel()]).reshape(R,61,-1);o=P-np.array((.12,1.17,0));sh=np.clip(1.06-.20*np.exp(-((s-.60)/.10)**2)+.05*np.exp(-((s-.40)/.08)**2),.70,1.12)*np.ones((1,61))
N=n.sheet(P,SIRO,SIRO2,W,o,.005,sh=sh);edge(P,N,W,.0052,.0032,KIN,('bot','l','r'),.002)
for v_,w_,h_,of_ in((.0,.0078,.0048,.0052),(.085,.0026,.0024,.0022)):q,m,w=on(P,N,W,[(u,v_) for u in np.linspace(0,1,61)],1,of_);n.rt(q,m,w_,h_,KIN,w,sides=10)      # 首がわの 二重の輪
def uzu(cx,cy,r,tn,a0,sg=1,k=22,sx=.75):t=np.linspace(0,1,k);a=a0+sg*t*tn*2*np.pi;rr=r*(1-.82*t);return [(cx+np.cos(x)*y*sx,cy+np.sin(x)*y*1.35) for x,y in zip(a,rr)]
HO=np.array((172,170,192))
for L in(uzu(.20,.40,.075,1.4,2.6),uzu(.44,.50,.070,1.3,.3,-1),uzu(.56,.72,.055,1.2,3.4),uzu(.30,.72,.050,1.2,-.6,-1),uzu(.66,.44,.06,1.3,2.2),uzu(.80,.62,.055,1.2,.2,-1),[(.24,.62),(.33,.55),(.40,.36),(.42,.20)],[(.48,.84),(.52,.60),(.60,.50),(.64,.25)],[(.14,.56),(.22,.66),(.30,.86)],[(.70,.75),(.74,.60),(.84,.42)]):
    q,m,w=on(P,N,W,L,1 if len(L)>8 else 6,.0032);n.rt(q,m,.0010,.0009,HO,w,mat='line',sides=5,taper=np.sin(np.linspace(.25,np.pi-.05,len(q)))**.6)
PP,NP,WP=P,N,W
# ---- くさりと ひも ----
q0,m0,w0=on(PP,NP,WP,[(.115,.99),(.115,.99)],1,.006);PLT=tp(PL,WL[...,iaL].sum(-1));i_=np.argmin(np.where(PLT[...,2]>.0,np.hypot(PLT[...,0]-.243,PLT[...,1]-1.203),9));i_=np.unravel_index(i_,PLT.shape[:2]);q1,m1,w1=PL[i_][None]+NL[i_]*.006,NL[i_][None],WL[i_][None]
def tare(a,b,sag,k=30):t=np.linspace(0,1,k)[:,None];return a*(1-t)+b*t-np.array((0,1,0))*sag*4*t*(1-t)
def out(Q,g,src=((PL,NL),(PP,NP))):
    Q=Q.copy()
    for X,Y in src:
        d,ix=cKDTree(X.reshape(-1,3)).query(Q);q=((Q-X.reshape(-1,3)[ix])*Y.reshape(-1,3)[ix]).sum(1);k=d<.05;Q[k]+=Y.reshape(-1,3)[ix][k]*np.maximum(0,g-q)[k][:,None]
    return Q
def mix(a,b,k=30):t=np.linspace(0,1,k)[:,None];return a*(1-t)+b*t
for sg,dx in((.026,0),(.040,.004)):n.kusari(out(tare(q0[0]+[dx,0,0],q1[0],sg),.006),mix(w0[0],w1[0]),KIN2,.0050,.0013)
qa=np.array((.104,1.155,.112));qb=np.array((.108,1.085,.128));qc=np.array((.150,1.080,.112));qd=np.array((.134,1.155,.108));wc=n.W({'chest':1.},1)[0]
def fwd(Q,g=.006):       # 胸の服より前へ
    Q=Q.copy()
    for i,p in enumerate(Q):
        r=n.tree.ray_cast(Vector((p[0],p[1],.4)),Vector((0,0,-1)),.5)
        if r[0] is not None:Q[i,2]=max(p[2],r[0][2]+g)
    return Q
for a,b in((qa,qb+[.012,0,0]),(qd,qc-[.020,0,0]),(qd+[.006,0,0],qc)):t=np.linspace(0,1,14)[:,None];Q=fwd(a*(1-t)+b*t+np.array((0,0,.004))*np.sin(np.pi*t));n.rt(Q,(0,0,1),.0021,.0016,KIN,np.tile(wc,(14,1)))
n.kusari(out(fwd(tare(qb-[.004,-.004,0],qc+[.006,.006,0],.016)),.005),np.tile(wc,(30,1)),KIN2,.0055,.0016)
q,m,w=on(PP,NP,WP,[(.05,.93),(.05,.93)],1,.004);n.hoshi(q[0],m[0],(0,1,0),.014,KIN2,w[0],(1,.7,.9,.9,.7),.36,.3,.1)
# ---- そで ----
ib=np.array(n.g.arr(M['skins'][0]['inverseBindMatrices'])[0]).reshape(-1,4,4).transpose(0,2,1);B={b:np.linalg.inv(ib[i])[:3,3] for i,b in enumerate(n.nm)}
def sode(s,prof,bands,wr):
    a,b,c=B['arm'+s],B['fore'+s],B['hand'+s];L1=np.linalg.norm(b-a);L2=np.linalg.norm(c-b);cs=CubicSpline([-.03,0,L1,L1+L2],np.array([a-nz(b-a)*.03,a,b,c]));K=26
    for d0,d1,r0,r1,col,kind in prof:
        k=9 if kind!='fur' else 11;d=np.linspace(d0,d1,k);C=cs(d);T=nz(cs(d,1));u=nz(np.cross(T,(0,0,1)));v=np.cross(T,u);t=np.linspace(0,1,k);r=r0+(r1-r0)*t
        if kind=='fur':r=r0+(r1-r0)*np.sin(np.pi*t)**.55
        if kind=='flare':r=r0+(r1-r0)*t**1.6
        if kind=='flareR':r=r1+(r0-r1)*(1-t)**1.25
        if kind=='end':r=r0+(r1-r0)*t+.0015*np.sin(np.pi*t)
        if kind=='puff':r=r0+(r1-r0)*t+.004*np.sin(np.pi*t)
        an=np.arange(K)/K*2*np.pi;w=np.zeros((k,K))
        if kind!='fur':w=.0012*np.sin(an*3+d[:,None]*70)*np.sin(np.pi*t)[:,None]+.0009*np.sin(an*5-d[:,None]*110+1)
        else:w=.0008*rng.normal(size=(k,K))*np.sin(np.pi*t)[:,None]
        rr=(r[:,None]+w);P=C[:,None]+(u[:,None]*np.cos(an)[None,:,None]+v[:,None]*np.sin(an)[None,:,None])*rr[...,None];o=P-C[:,None]
        W=n.wts(C,bones=['arm'+s,'fore'+s,'chest'],mats=('body',),k=60);dd=np.clip((d-(L1-.035))/.07,0,1);dd=dd*dd*(3-2*dd);W=n.W({'arm'+s:1},k)*(1-dd[:,None])+n.W({'fore'+s:1},k)*dd[:,None];sh0=np.clip(1-d/.05,0,1)[:,None]*.45;W=W*(1-sh0)+n.W({'chest':1},k)*sh0;W=np.repeat(W[:,None],K,1)
        n.sheet(P,np.array(col),None,W,o,.0,cl=True,sh=(1+w*110).clip(.6,1.3) if kind!='fur' else 1+w*25)
        if d1>=wr and 0:pass
        if kind in('flare','fur','end','flareR'):      # 口を ふさぐ内がわ
            if kind=='flareR':P,C,T,W=P[::-1],C[::-1],-T[::-1],W[::-1]
            E=np.stack([P[-1],C[-1]+(P[-1]-C[-1])*.55-T[-1]*.012]);n.sheet(E,np.array(col)*.45,None,W[-2:],-T[-1]*0+T[-1],0.,cl=True)
    for d0,w_,col in bands:
        k=26;C=cs(d0);T=nz(cs(d0,1));u=nz(np.cross(T,(0,0,1)));v=np.cross(T,u);an=np.arange(k)/k*2*np.pi;r=[p for p in prof if p[0]<=d0<=p[1]][-1];t=(d0-r[0])/(r[1]-r[0]);rr=r[2]+(r[3]-r[2])*(t**1.6 if r[5]=='flare' else 1-(1-t)**1.25 if r[5]=='flareR' else t);dd=float(np.clip((d0-(L1-.035))/.07,0,1));Q=C+(np.outer(np.cos(an),u)+np.outer(np.sin(an),v))*(rr+.0028);n.rt(Q,Q-C,w_,.0014,col,n.W({'arm'+s:1-dd+1e-6,'fore'+s:dd},k),cl=True,sides=6)
red_=lambda c:c[0]>50 and c[1]<20
n.drop(A,'body',box=(.185,.765,-.07,.29,.875,.04),col=red_);n.drop(A,'body',box=(-.33,.75,-.07,-.19,.935,.07),col=red_);n.drop(A,'body',box=(.21,.80,-.06,.27,.835,.04),col=lambda c:c[0]<30)
sode('R',[(-.02,.198,.036,.044,KURO,'puff'),(.186,.210,.0465,.0520,SIRO,'fur'),(.206,.226,.0480,.0490,KURO,'puff'),(.220,.264,.0480,.0590,SIRO,'fur'),(.250,.330,.0370,.0365,KURO,'puff'),(.316,.408,.0520,.0305,KURO,'flareR'),(.402,.462,.0275,.0225,KURO,'puff')],[(.3245,.0019,KIN2),(.3345,.0019,KIN2)],.35)
sode('L',[(-.02,.285,.036,.0505,KURO,'puff'),(.281,.345,.0505,.0400,KURO,'end'),(.318,.404,.0230,.0205,KURO,'puff')],[(.266,.0020,KIN2),(.278,.0020,KIN2)],.30)
def tekubi(s,d,r,w):       # 手首の 赤い帯と 小さな ちょう結び
    a,b,c=B['arm'+s],B['fore'+s],B['hand'+s];L1=np.linalg.norm(b-a);L2=np.linalg.norm(c-b);cs=CubicSpline([-.03,0,L1,L1+L2],np.array([a-nz(b-a)*.03,a,b,c]));C=cs(d);T=nz(cs(d,1));u=nz(np.cross(T,(0,0,1)));v=np.cross(T,u);k=30;an=np.arange(k)/k*2*np.pi;D_=np.outer(np.cos(an),u)+np.outer(np.sin(an),v);W=n.W({'fore'+s:.45,'hand'+s:.55},k);R_=6;q=np.linspace(-1,1,R_)[:,None]
    P=C+T*(q*w)[...,None]+D_[None]*(r+.0022*(1-q*q)+.0008*np.sin(an*5)[None])[...,None];n.sheet(P,AKA*.95,None,np.tile(W[None],(R_,1,1)),D_[None]*np.ones((R_,1,1)),0.,cl=True,sh=1.05-.25*np.abs(q)**3*np.ones((1,k)))
    sg=1 if s=='L' else -1;o=nz(np.array((sg*.75,.15,.25)));o=nz(o-np.dot(o,T)*T);musubi(C+o*(r+.004),T,np.cross(o,T),o,.030,.032,AKA,W[0],None,kn=.9,knot=False);n.tama(C+o*(r+.008),.0075,AKA*.9,W[0],'body',10,(1,1,1))
# ---- スカーフ(ひだの ある 2本の たれ) ----
def hira0(cx,cy,cz,w,h,nf,ph,til,col,layer):      # ひだの扇: 上が せまく 下が広い, すそは ジグザグ
    R,K=8,nf*6+1;u=np.linspace(-1,1,K);v=np.linspace(0,1,R)[:,None];zz=np.abs(((u*nf/2+ph)%1)*2-1);X=u*w*(.42+.58*v);Y=-h*v*(1-.16*zz*v+.10*u*til);Z=.010*v*(zz-.5)*2+.004*layer-.012*u*u*v;P=np.stack([cx+X+til*.35*h*v,cy+Y+0*u,cz+Z],-1)
    P=np.stack([fwd(q,.004+.003*layer) for q in P]) if layer==0 else P;W=n.W({'chest':1},R*K).reshape(R,K,-1);n.sheet(P,col,AKA2*1.2,W,(0,0,1),.0024,sh=(.52+.62*zz)*np.ones((R,1)))
def hira(cx,cy,cz,w,h,nf,ph,til,col,layer,ue=.40):      # 大きな ひだ: 山と谷が はっきり, すそは 斜めの ぎざ
    K=int(nf*8)+1;R=9;u=np.linspace(-1,1,K);v=np.linspace(0,1,R)[:,None];saw=((u+1)*nf/2+ph)%1;zz=np.where(saw<.72,saw/.72,(1-saw)/.28);X=u*w*(ue+(1-ue)*v**.8);Y=-h*v*(1-.30*zz*v+.16*u*til);Z=.013*v**.7*(zz-.5)*2+.004*layer-.010*u*u*v;P=np.stack([cx+X+til*.30*h*v,cy+Y,cz+Z],-1);W=n.W({'chest':1},R*K).reshape(R,K,-1);n.sheet(P,col,AKA2*1.2,W,(0,0,1),.0024,sh=(.55+.60*zz)*np.ones((R,1)))
def dandan(sg,O,I,z0):       # 段々の たれ: 外の線 O と 内の線 I の間。段ごとに 前へ/奥へ
    R=33;K=9;t=np.linspace(0,1,R);a=np.array(O,float);b=np.array(I,float);ta=np.linspace(0,1,len(a));tb=np.linspace(0,1,len(b));A_=np.stack([np.interp(t,ta,a[:,i]) for i in(0,1)],-1);B_=np.stack([PchipInterpolator(tb,b[:,i])(t) for i in(0,1)],-1);u=np.linspace(0,1,K)[None,:]
    X=-.008+sg*(B_[:,:1]*(1-u)+A_[:,:1]*u);Y=B_[:,1:]*(1-u)+A_[:,1:]*u;ph=t*(len(a)-1)/2;sw=np.abs((ph%1)*2-1)[:,None];Z=z0+.013*(1-sw)*u**.8-.010*t[:,None]+.004*np.sin(u*np.pi);P=np.stack([X,Y,Z],-1);sh=np.clip(1.10-.58*sw**1.5*(.35+.65*u)-.10*(1-u),.42,1.15);W=n.W({'chest':1},R*K).reshape(R,K,-1);n.sheet(P,AKA,AKA2*1.2,W,(0,0,1),.0022,sh=sh)
for sg in(-1,1):dandan(sg,[(.034,1.226),(.050,1.204),(.036,1.198),(.066,1.181),(.043,1.168),(.060,1.150),(.044,1.116)],[(.004,1.228),(.012,1.200),(.022,1.174),(.031,1.150),(.044,1.116)],.133)
hira(-.003,1.250,.128,.056,.052,2.0,.36,0.,AKA*1.04,2,.20)
WC=n.W({'chest':1},1)[0];XR,YU=np.array((1.,0,0)),np.array((0,1.,0));zf_=lambda g:(lambda X,Y:np.array([[fwd(np.array([[x,1.0+y,.02]]),g)[0][2] for x,y in zip(a,b)] for a,b in zip(X,Y)]))
for mr in(1,-1):      # 白いえりの 左右の羽 / 黒い上着の えり(金の ふち)
    sb=lambda X,Y:.0215+(.291-Y)*.58+.0016*np.sin(np.clip((X-.046)/.06,0,1)*np.pi);P_,W_=peteF((np.array((0,1.0,0)),XR,YU,np.array((0,0,1.)),WC),[(46,291),(62,288),(80,281)],[(80,281),(98,264),(107,238)],[(46,291),(52,264),(58,238),(80,235),(107,238)],.0014,.0,KURO,fold=(),ura=.7,lip=0.,mir=mr,zf=sb)
    q=np.r_[P_[:,-1],P_[-1,::-1][1:12]];n.rt(q+np.array((0,0,.0015)),(0,0,1),.0034,.0018,KIN2,np.tile(WC,(len(q),1)),sides=8);
    for L_,w_ in(([(60.5,282),(57.5,270),(56,254),(55.5,236)],.0026),([(62,283),(68.5,279),(72.5,267),(77.5,254),(88,246.5),(103,243.5)],.0020)):      # 金の たての棒 と S字(手本の正面から)
        t_=np.linspace(0,1,len(L_));u_=np.linspace(0,1,26);X_,Y_=[PchipInterpolator(t_,np.array(L_)[:,i]*1e-3)(u_) for i in(0,1)];q=np.stack([mr*X_,1+Y_,sb(X_,Y_)+.0022],-1);n.rt(q,(0,0,1),w_,.0016,KIN2,np.tile(WC,(26,1)),sides=8,taper=np.clip(np.minimum(u_*9+.35,(1-u_)*9+.35),0,1))
    zc=float(fwd(np.array([[0,1.262,.02]]),.010)[0][2])+.0055;peteF((np.array((0,1.0,zc)),XR,YU,np.array((0,0,1.)),WC),[(4,263),(11,269),(19,275)],[(19,275),(25,262),(30,249)],[(4,253),(15,249),(30,249)],.0060,.0,AKA*.92,fold=((-.1,.05,.12,.5),(.2,-.05,.09,.35)),mir=mr)
wb=n.W({'chest':1},1)[0]      # えりの 緑の宝石 2つ (金のふち つき)
for c_,r_ in(((0,1.2580,zc+.0070),.0080),((-.0015,1.2350,.1385),.0066)):
    a_=np.arange(24)/24*2*np.pi;Q_=np.array(c_)+np.stack([np.cos(a_)*r_*1.12,np.sin(a_)*r_*1.12,0*a_],-1);n.rt(Q_,(0,0,1),r_*.20,r_*.26,KIN2,np.tile(wb,(24,1)),cl=True,sides=8);n.tama(c_,r_,(42,92,58),wb,'body',12,(1,1,.55));n.tama(np.array(c_)+(-r_*.32,r_*.34,r_*.44),r_*.22,(205,232,210),wb,'line',6,(1,1,.4))
# ---- ベルトの かなぐ と 腰の紋 ----
wh=n.wts(np.array([[-.02,.98,.15]]),k=8)[0]
def waku(c,w,h,r,up,nr,wd,hh,col,W0,k=28):
    a=np.arange(k)/k*2*np.pi;sq=lambda x:np.sign(x)*np.abs(x)**.32;up=nz(up);nr=nz(nr);x=np.cross(up,nr);Q=np.array(c)+np.outer(sq(np.cos(a))*w,x)+np.outer(sq(np.sin(a))*h,up);n.rt(Q,nr,wd,hh,col,np.tile(W0,(k,1)),cl=True,sides=8)
up=nz(np.array((.16,1,0)));bw=lambda x,y,g:fwd(np.array([[x,y,.10]]),g)[0]
xs=np.linspace(-.086,.088,30);yc=lambda x:1.0125-.160*(x+.018);T=np.array([[bw(x,yc(x)+dy,.0035) for x in xs] for dy in(.0225,.0205,.007,-.007,-.0205,-.0225)]);T[...,2]=GF(np.maximum(T[...,2],T[...,2].max(0,keepdims=True)-.003),(0,1.6),mode='nearest')+np.array((-.0012,0,.0010,.0010,0,-.0012))[:,None];n.sheet(T,KURO*1.05,KURO*.6,n.wts(T.reshape(-1,3),bones=['hips','spine','chest'],k=20).reshape(6,30,-1),(0,0,1),.002,sh=np.array((.62,1.05,1.05,1.05,1.05,.62))[:,None]*np.ones((1,30)))      # 太い革の帯(前)
c=bw(-.018,yc(-.018),.0068);waku(c,.0280,.0195,0,up,(-.10,0,1),.0030,.0026,KIN,wh);t=np.linspace(0,1,8)[:,None];xr=np.cross(up,(0,0,1));xr=nz(xr*np.sign(xr[0]));n.rt(c+xr*(-.027*(1-t)+.004*t)+up*.003+np.array((0,0,.0030)),(0,0,1),.0024,.0019,KIN2,np.tile(wh,(8,1)))
for x_,w_,l_ in((.021,.0048,.0232),(.056,.0042,.0238)):      # 板の 留め
    q=np.array([bw(x_+k*.16*l_,yc(x_)+k*l_,.0072) for k in np.linspace(1,-1,9)]);q[:,2]=q[:,2].max()-.0016*np.linspace(-1,1,9)**4;n.rt(q,(0,0,1),w_,.0022,KIN,np.tile(wh,(9,1)),sides=10)
a_=np.linspace(-np.pi/2,np.pi/2,11);E=np.array([(.066,.0185),(.078,.0185)]+[(.086+np.cos(x)*.013,-np.sin(x)*.0185) for x in a_]+[(.078,-.0185),(.066,-.0185)]);Et=np.array([bw(x,yc(x)-.006+y,.0078) for x,y in E]);Et[:,2]=Et[:,2].max()-.0010*np.arange(len(Et))*0-.10*np.maximum(0,E[:,0]-.075);ce=Et.mean(0)+np.array((0,0,.0012));k=len(Et);n.add('body',np.r_[Et,ce[None]],np.tile((.15,0,1.),(k+1,1)),KURO*1.5,np.tile(wh,(k+1,1)),[(i,(i+1)%k,k) for i in range(k)])      # 帯の まるい先
T0=n.tree;n.bvh(ids=(A,'body',[6,55,99,62]));r=n.tree.ray_cast(Vector((.112,.940,.4)),Vector((0,0,-1)),.5);n.tree=T0;p=np.array(r[0]);nn=nz(np.array(r[1])*np.sign(r[1][2]));wq=n.wts(p[None],k=8)[0]
n.hoshi(p+nn*.004+[0,-.006,0],nn,(0,-1,0),.042,KIN,wq,(1,.55,.72,.40,.72,.55),.52,.22,.05);n.hoshi(p+nn*.009+[0,.010,0],nn,(0,1,0),.026,KIN2,wq,(1,.55,.9,.9,.55),.32,.30,.05)
# ---- フリル(白い2枚) ----
old=np.load('/tmp/furiru.npy') if 0 else None
t=n.prim(A,'body');F0=t['a']['POSITION'][np.isin(t['L'],[8])].astype(float);cz=.065;an=np.arctan2(F0[:,0],F0[:,2]-cz);K=192;th=np.arange(K)/K*2*np.pi-np.pi
def per(fn,q=.11):
    r=[]
    for a in th:
        d=np.abs((an-a+np.pi)%(2*np.pi)-np.pi)<q;r.append(fn(F0[d]))
    r=np.array(r);k=np.exp(-np.linspace(-2,2,17)**2);k/=k.sum();return np.convolve(np.r_[r[-8:],r,r[:8]],k,'valid')
hem=per(lambda p:p[:,1].min());rad=per(lambda p:np.percentile(np.hypot(p[:,0],p[:,2]-cz),92))
top=.985;rt0=.105;T0=n.tree;n.bvh(ids=(A,'body',[6,55,99,62,16]));SK=n.tree;n.tree=T0
def furi(dr,dy,nw,amp,ph,col,back,y0,seed):
    R=16;v=np.linspace(0,1,R)[:,None];rg=np.random.default_rng(seed);w=np.cumsum(1+.38*np.sin(np.arange(K)/K*2*np.pi*5+seed)+.2*np.sin(np.arange(K)/K*2*np.pi*9+2*seed));w=w/w[-1]*2*np.pi*nw+ph;wave=np.sin(w)+.28*np.sin(2*w+.7);H=hem+dy;Y=y0+(H-y0)*v;rm=rt0+(rad-rt0)*np.clip((top-Y)/(top-hem),0,1)**.80;r=rm+dr+amp*v**2.4*wave;Y=Y+.010*v**3*np.cos(w);tt=th+.030*v**2.4*np.cos(w)
    Y=np.broadcast_to(Y,r.shape);cap=np.full(r.shape,9.)       # 上の黒い布より内がわに おさめる
    for i_ in np.ndindex(r.shape):
        h_=SK.ray_cast(Vector((0,Y[i_],cz)),Vector((np.sin(tt[i_]),0,np.cos(tt[i_]))),.4)
        if h_[3] is not None:cap[i_]=h_[3]-.007
    for _ in range(3):q_=np.pad(cap,((1,1),(1,1)),mode='wrap');q_[0]=q_[1];q_[-1]=q_[-2];cap=np.minimum(cap,np.minimum(np.minimum(q_[1:-1,:-2],q_[1:-1,2:])+.006,np.minimum(q_[:-2,1:-1],q_[2:,1:-1])+.007))
    r=np.minimum(r,cap+0*dr);r=np.maximum(r,.06)
    P=np.stack([np.sin(tt)*r,Y,cz+np.cos(tt)*r],-1);sh=np.clip(1.0+.30*wave*v**1.2-.16*(1-v),.50,1.14);W=n.wts(P.reshape(-1,3),bones=['hips','leg'],mats=('body',),k=20)
    n.sheet(P,col,back,W,np.stack([np.sin(tt),0*tt,np.cos(tt)],-1),.0022,cl=True,sh=sh)
furi(.002,.020,21,.021,0.,SIRO,SIRO2,.985,1);furi(-.030,-.006,18,.012,1.3,SIRO*.92,SIRO2,.90,2)
# ---- 左の腰の うしろの布 (2枚) ----
def koshi(x0,x1,ytop,hemc,z0,z1,R,K,fold,col):
    u=np.linspace(0,1,K);hc=np.array(hemc);h=np.interp(u,hc[:,0],hc[:,1]);xb=np.interp(u,hc[:,0],hc[:,2]);v=np.linspace(0,1,R)[:,None];xt=x0+(x1-x0)*u;X=xt+(xb-xt)*v**.8;Y=ytop+(h-ytop)*v;w=np.sin(u*fold+.5)+.45*np.sin(u*fold*2.1+1.7);Z=z0+(z1-z0)*v+.012*v**.8*w+(.030*(1-u)**2-.018*u)*0-.020*np.sin(np.pi*u)*v
    P=np.stack([X,Y+0*u,Z],-1);W=n.W({'hips':1},R*K).reshape(R,K,-1);sh=np.clip(1+.42*w*v**.7,.5,1.7);N=n.sheet(P,col,col,W,(.25,0,-1),.0035,sh=sh)
    edge(P,N,W,.0028,.0024,KIN,('bot','r'),.0);N0=N;
    for N in(N0,-N0):
     C2=lambda L,w:n.rt(*(lambda q:(q[0],q[1],w,.0014,KIN2,q[2]))(on(P,N,W,L,1,.0026)));C2([(q,.945) for q in np.linspace(.03,.94,K)],.0011);C2([(.94,q) for q in np.linspace(.10,.945,R)],.0011)
    return P
koshi(.080,.185,.830,[(0,.640,.095),(.22,.600,.125),(.62,.498,.205),(.80,.555,.236),(1,.660,.252)],-.026,-.086,22,41,9.5,KURO2)
koshi(.105,.200,.828,[(0,.715,.135),(.30,.668,.165),(.60,.612,.205),(.82,.668,.238),(1,.735,.250)],-.012,-.056,18,33,8.0,KURO2*1.15)
# ---- 腰の くさりと 飾り ----
n.bvh(new=True)
n.drop(A,'metal',box=(-.27,.76,.05,.075,.965,.27),col=lambda c:c[0]<158); n.drop(A,'metal',box=(-.155,.78,.15,-.085,.95,.27))
Z_=lambda x,y,g=.005:fwd(np.array([[x,y,.02]]),g)[0];pz=lambda a,b:np.array(((a-320)/641*.63,(.64-.38*b/609)*1.575))
def swag(p,q,sag,k=34):
    t=np.linspace(0,1,k)[:,None];a,b=pz(*p),pz(*q);Q=a*(1-t)+b*t;Q[:,1]-=sag*4*(t*(1-t))[:,0];Q=np.array([Z_(x,y) for x,y in Q]);z=np.maximum(Q[:,2],np.convolve(np.r_[Q[:1,2],Q[:,2],Q[-1:,2]],[.25,.5,.25],'valid'));Q[:,2]=z;return Q
H1=n.W({'hips':1},40)
for p,q,sg in(((165,82),(366,34),.030),((82,146),(228,128),.012),((228,128),(398,62),.028)):Q=swag(p,q,sg);n.kusari(Q,H1[:len(Q)],KIN2,.0058,.0016)
x,y=pz(228,128);c=Z_(x,y,.009);n.hoshi(c,(-.15,.1,1),(0,1,0),.034,KIN2,H1[0],(1,1,1,1),.30,.30,.08);x,y=pz(224,180);c=Z_(x,y,.012);n.hoshi(c,(-.1,.1,1),(0,1,0),.022,KIN2,H1[0],(1,.55,1,.55),.62,.40,.2)
# ---- マント ----
exec(open('manto_astral.py').read())
# ---- くつ ----
exec(open('kutsu_astral.py').read())
tekubi('R',.419,.0305,.0125);tekubi('L',.391,.0275,.0105)
# ---- 頭 ----
exec(open('kami_astral.py').read())
for t in n.T:
    if t['mat']=='metal':c=t['a']['COLOR_0'];g=(c[:,0]>c[:,1])&(c[:,1]>c[:,2]);c[g,:3]=np.clip(c[g,:3].astype(float)*(.80,.84,.90),0,255).astype('u1')
for t in n.T:      # 肌: 手本の うすい桃色へ
    if t['mat']=='skin':c=t['a']['COLOR_0'];c[:,:3]=np.clip(c[:,:3].astype(float)*np.array((1.,.985,1.06)),0,255).astype('u1')
hv=nz(B['fgR21']-B['handR']);kn_=np.dot(B['fgR21']-B['handR'],hv)
for t in n.T:
    if t['mat']!='skin':continue
    a=t['a'];P=a['POSITION'].astype(float);J=a['JOINTS_0'];Wt=a['WEIGHTS_0'].astype(float);dm=J[np.arange(len(J)),Wt.argmax(1)];nm_=np.array(n.nm)[dm];q=(P[:,0]<-.2)&(np.char.startswith(nm_,'fgR')|np.isin(nm_,['handR','palmR','foreR']));th_=np.char.startswith(nm_,'fgR0');tv=nz(B['fgR02']-B['fgR01'])
    if not q.any():continue
    f=np.where(th_,(P-B['fgR01'])@tv-.010,(P-B['handR'])@hv-kn_-.010);f=np.where(np.isin(nm_,['handR','palmR','foreR']),np.minimum(f,-.004),f)
    v=n.wakeru(t,n.kiru(t,f,q));a['COLOR_0'][v,:3]=np.array((12,9,10));a['POSITION'][v]+=(a['NORMAL'][v]/32767.*.0012).astype('f4');print('手ぶくろ',len(v))
n.save(DST)
