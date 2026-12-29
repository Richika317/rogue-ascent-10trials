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
n.drop(A,'body',[120,121]);n.drop(A,'metal',[54,112])      # 前の肩当ての もよう・前のマントの えり
t_=n.prim(A,'body')
for c_ in(56,58):       # ケープの下に かくれる 上着の肩を 少し内へ(層の間を あける)
    q_=(t_['L']==c_);P_=t_['a']['POSITION'];k_=ss(.062,.085,np.abs(P_[q_,0]))*ss(1.13,1.17,P_[q_,1]);P_[q_,0]*=(1-.13*k_).astype('f4');P_[q_,1]-=(.012*k_).astype('f4')
n.bvh()
def curve(ctrl,t):
    c=np.array(ctrl,float);return np.stack([PchipInterpolator(c[:,0],c[:,i])(t) for i in range(1,c.shape[1])],-1)
# ---- 肩のケープ(右=黒, 左=赤) ----
def cape(sx,Nc,Hc,bul,R,K,col,back,gap,fold):
    f=np.linspace(-1,1,K);a=curve(Nc,f);b=curve(Hc,f);sh=np.array((.11*sx,1.2,0.));m=(a+b)/2;o=nz((m-sh)*[1,0,1]);m=m+o*bul[0]+np.array((0,bul[1],0));s=np.linspace(0,1,R)[:,None,None]
    P=(1-s)**2*a+2*s*(1-s)*m+s*s*b;w=fold(f[None,:],s[...,0]);c=np.zeros_like(P);d=P-sh;d[...,1]=0;d=nz(d);P=P+d*w[...,None]
    ax=lambda y:(sx*(.095+max(0,1.2-y)*.36),.002);P=n.wrap(P,ax,gap,.16,3);sd=(1+w*22).clip(.62,1.35)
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
Fq=P.reshape(-1,3);FR=lambda x,y:divmod(int(np.argmin(np.where(Fq[:,2]>.02,np.hypot(Fq[:,0]-x,Fq[:,1]-y),9))),P.shape[1]);r1_,c1_=FR(.146,1.072);r2_,c2_=FR(.222,1.146);print('星',r1_,c1_,r2_,c2_,P.shape)
for r_,c_,sz,ln,tw in((r1_,c1_,.040,(.88,.50,.84,.50,1.18,.50,.84,.50),.10),(r2_,c2_,.025,(1,.8,1.05,1.05,.8),-.2)):       # 金の星2つ
    q,m,w=P[r_,c_][None]+N[r_,c_]*.004,N[r_,c_][None],W.reshape(P.shape[0],P.shape[1],-1)[r_,c_][None];up=np.array((np.sin(tw),np.cos(tw),0));n.hoshi(q[0],m[0],up,sz,KIN2,w[0],ln,.36 if len(ln)>5 else .40,.26,.05)
# ---- 白い肩当て ----
f=np.linspace(-1,1,45);R=19
a=curve([(-1,.080,1.222,.080),(-.5,.090,1.262,.056),(0,.094,1.286,.0),(.5,.088,1.277,-.045),(1,.072,1.256,-.068)],f)
b=curve([(-1,.075,1.180,.098),(-.82,.093,1.158,.104),(-.66,.113,1.160,.102),(-.54,.124,1.168,.098),(-.42,.140,1.148,.094),(-.26,.172,1.128,.076),(-.05,.206,1.142,.040),(.2,.222,1.158,.000),(.5,.200,1.166,-.052),(1,.105,1.182,-.092)],f)
s=np.linspace(0,1,R)[:,None,None];m=(a+b)/2+nz((a+b)/2-np.array((.10,1.17,0)))*np.array((.045,.060,.045));P=(1-s)**2*a+2*s*(1-s)*m+s*s*b
P0_=0;rid=np.exp(-((f[None]+.30-.10*(1-s[...,0]))/.10)**2)*np.sin(np.pi*s[...,0])*.010;P=P+nz(P-np.array((.10,1.16,0)))*rid[...,None]        # まん中の折れ筋
Pw=n.wrap(P,lambda y:(.10+max(0,1.2-y)*.33,.002),.010,.16,5);P=P+(Pw-P)*ss(.10,.40,s)
i=cKDTree(PL.reshape(-1,3));d,ix=i.query(P.reshape(-1,3));q=((P.reshape(-1,3)-PL.reshape(-1,3)[ix])*NL.reshape(-1,3)[ix]).sum(1);ad_=(np.maximum(0,.009-q)*(d<.03)*(q>-.05)).reshape(R,45)
for _ in range(6):q_=np.pad(ad_,1,mode='edge');ad_=np.maximum(ad_*.7,(q_[:-2,1:-1]+q_[2:,1:-1]+q_[1:-1,:-2]+q_[1:-1,2:])/4)
P=P+nz(P-np.array((.10,1.14,0)))*ad_[...,None]
from scipy.ndimage import gaussian_filter as GF
P=np.stack([GF(P[...,i],(1.3,1.3),mode='nearest') for i in range(3)],-1)
W=n.W({'chest':.45,'armL':.55},R*45).reshape(R,45,-1);o=P-np.array((.09,1.15,0));sh=np.clip(1+.10*np.sign(f[None]+.30)*-1*np.sin(np.pi*s[...,0])+rid*6,.80,1.12)
N=n.sheet(P,SIRO,SIRO2,W,o,.006,sh=sh);edge(P,N,W,.0062,.0034,KIN,('bot','l','r'),.002)
q,m,w=on(P,N,W,[(u,0) for u in np.linspace(0,1,45)],1,.003);v0_=q+np.array((-.003,.006,0));n.rt(v0_,np.broadcast_to((-.75,.35,0),v0_.shape),.0085,.0036,KIN,w,sides=10)                                                     # 首がわの ふち
def uzu(cx,cy,r,tn,a0,sg=1,k=22,sx=.75):t=np.linspace(0,1,k);a=a0+sg*t*tn*2*np.pi;rr=r*(1-.82*t);return [(cx+np.cos(x)*y*sx,cy+np.sin(x)*y*1.35) for x,y in zip(a,rr)]
HO=np.array((150,150,178))
for L in(uzu(.20,.40,.075,1.4,2.6),uzu(.44,.50,.070,1.3,.3,-1),uzu(.56,.72,.055,1.2,3.4),uzu(.30,.72,.050,1.2,-.6,-1),uzu(.66,.44,.06,1.3,2.2),uzu(.80,.62,.055,1.2,.2,-1),[(.24,.62),(.33,.55),(.40,.36),(.42,.20)],[(.48,.84),(.52,.60),(.60,.50),(.64,.25)],[(.14,.56),(.22,.66),(.30,.86)],[(.70,.75),(.74,.60),(.84,.42)]):
    q,m,w=on(P,N,W,L,1 if len(L)>8 else 6,.0032);n.rt(q,m,.0010,.0009,HO,w,mat='line',sides=5,taper=np.sin(np.linspace(.25,np.pi-.05,len(q)))**.6)
PP,NP,WP=P,N,W
# ---- くさりと ひも ----
q0,m0,w0=on(PP,NP,WP,[(.23,.985),(.23,.985)],1,.006);q1,m1,w1=on(PL,NL,WL,[(.43,.50),(.43,.50)],1,.006)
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
def hira(cx,cy,cz,w,h,nf,ph,til,col,layer):      # 大きな ひだ: 山と谷が はっきり, すそは 斜めの ぎざ
    K=int(nf*8)+1;R=9;u=np.linspace(-1,1,K);v=np.linspace(0,1,R)[:,None];saw=((u+1)*nf/2+ph)%1;zz=np.where(saw<.72,saw/.72,(1-saw)/.28);X=u*w*(.40+.60*v**.8);Y=-h*v*(1-.30*zz*v+.16*u*til);Z=.013*v**.7*(zz-.5)*2+.004*layer-.010*u*u*v;P=np.stack([cx+X+til*.30*h*v,cy+Y,cz+Z],-1);W=n.W({'chest':1},R*K).reshape(R,K,-1);n.sheet(P,col,AKA2*1.2,W,(0,0,1),.0024,sh=(.55+.60*zz)*np.ones((R,1)))
def dandan(sg,O,I,z0):       # 段々の たれ: 外の線 O と 内の線 I の間。段ごとに 前へ/奥へ
    R=33;K=9;t=np.linspace(0,1,R);a=np.array(O,float);b=np.array(I,float);ta=np.linspace(0,1,len(a));tb=np.linspace(0,1,len(b));A_=np.stack([np.interp(t,ta,a[:,i]) for i in(0,1)],-1);B_=np.stack([PchipInterpolator(tb,b[:,i])(t) for i in(0,1)],-1);u=np.linspace(0,1,K)[None,:]
    X=-.008+sg*(B_[:,:1]*(1-u)+A_[:,:1]*u);Y=B_[:,1:]*(1-u)+A_[:,1:]*u;ph=t*(len(a)-1)/2;sw=np.abs((ph%1)*2-1)[:,None];Z=z0+.013*(1-sw)*u**.8-.010*t[:,None]+.004*np.sin(u*np.pi);P=np.stack([X,Y,Z],-1);sh=np.clip(1.10-.58*sw**1.5*(.35+.65*u)-.10*(1-u),.42,1.15);W=n.W({'chest':1},R*K).reshape(R,K,-1);n.sheet(P,AKA,AKA2*1.2,W,(0,0,1),.0022,sh=sh)
for sg in(-1,1):dandan(sg,[(.030,1.219),(.052,1.196),(.034,1.189),(.071,1.171),(.045,1.160),(.066,1.142),(.047,1.112)],[(.004,1.222),(.010,1.196),(.020,1.170),(.030,1.146),(.047,1.112)],.133)
hira(-.008,1.226,.150,.052,.040,2.0,.36,0.,AKA*1.04,2)
wb=n.W({'chest':1},1)[0]      # えりの 緑の宝石 2つ (金のふち つき)
for c_,r_ in(((0,1.2488,.0985),.0100),((-.0065,1.2125,.1385),.0062)):
    a_=np.arange(24)/24*2*np.pi;Q_=np.array(c_)+np.stack([np.cos(a_)*r_*1.12,np.sin(a_)*r_*1.12,0*a_],-1);n.rt(Q_,(0,0,1),r_*.20,r_*.26,KIN2,np.tile(wb,(24,1)),cl=True,sides=8);n.tama(c_,r_,(42,92,58),wb,'body',12,(1,1,.55));n.tama(np.array(c_)+(-r_*.32,r_*.34,r_*.44),r_*.22,(205,232,210),wb,'line',6,(1,1,.4))
# ---- ベルトの かなぐ と 腰の紋 ----
wh=n.wts(np.array([[-.02,.98,.15]]),k=8)[0]
def waku(c,w,h,r,up,nr,wd,hh,col,W0,k=28):
    a=np.arange(k)/k*2*np.pi;sq=lambda x:np.sign(x)*np.abs(x)**.32;up=nz(up);nr=nz(nr);x=np.cross(up,nr);Q=np.array(c)+np.outer(sq(np.cos(a))*w,x)+np.outer(sq(np.sin(a))*h,up);n.rt(Q,nr,wd,hh,col,np.tile(W0,(k,1)),cl=True,sides=8)
c=fwd(np.array([[-.026,.992,.10]]),.005)[0];up=(.10,1,0);waku(c,.0270,.0200,0,up,(-.12,0,1),.0029,.0024,KIN,wh);t=np.linspace(0,1,8)[:,None];n.rt(c+(np.array((-.026,.0,.003))*(1-t)+np.array((.014,.0,.004))*t),(0,0,1),.0026,.002,KIN2,np.tile(wh,(8,1)))
for dx in(.040,.060):c2=fwd(np.array([[c[0]+dx,c[1]-.004,.10]]),.004)[0];waku(c2,.0050,.0225,0,up,(.2,0,1),.0026,.0022,KIN,wh)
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
