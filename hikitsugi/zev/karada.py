# ゼヴの 体・服。数字は 回る動画(mid の 0=前 50=右横 102=後ろ 150=左横)を 方眼で 読んだ物。腕の長さだけ low
import os,sys
from kit import *
SKIN=(253,232,222);WHITE=(244,243,249);KAWA=(58,56,63);KAWA2=(40,38,44);SUMI=(66,61,67);SUMI2=(46,38,44);AKA=(160,32,44);AKA2=(104,16,28);TAN=(62,58,64);KIN=(190,160,106);BRASS=(200,172,118);HIMO=(186,36,50);ORI=(206,205,217)
K=Kit();TH=np.linspace(0,2*np.pi,360,endpoint=False);HIPS=W1(hips=1);HD=W1(head=1)
# ---------------- 道具
def clip(p,s,keep=1):      # 部品 p を s>0 の側だけ 残す(はしは なめらかな線)
    s=np.asarray(s,float)*keep;s=np.where(np.abs(s)<1e-4,1e-4,s);F=p['F'];V={k:p[k] for k in('P','N','C','W','ao')};nv=len(s);ins=s>0;n=ins[F].sum(1);o=[F[n==3]];new={};A,B,T=[],[],[]
    def cut(a,b):
        k=(a,b) if a<b else (b,a)
        if k not in new:new[k]=nv+len(A);t=s[k[0]]/(s[k[0]]-s[k[1]]);A.append(k[0]);B.append(k[1]);T.append(t)
        return new[k]
    add=[]
    for f in F[(n==1)|(n==2)]:
        f=list(f);g=[ins[i] for i in f]
        while not(g[0] and not g[2]) or (g[0] and g[1] and g[2]):f=f[1:]+f[:1];g=g[1:]+g[:1]
        if g[1]:x,y=cut(f[1],f[2]),cut(f[2],f[0]);add+=[(f[0],f[1],x),(f[0],x,y)]
        else:add+=[(f[0],cut(f[0],f[1]),cut(f[2],f[0]))]
    if A:
        A,B,T=np.array(A),np.array(B),np.array(T);V={k:np.r_[v,(v[A].T*(1-T)+v[B].T*T).T] for k,v in V.items()};V['N'][nv:]=nz(V['N'][nv:])
    F=np.r_[o[0],np.array(add,int).reshape(-1,3)];u=np.unique(F);m=-np.ones(len(V['P']),int);m[u]=np.arange(len(u));q=dict(p);q.update({k:v[u] for k,v in V.items()});q['F']=m[F];return q
def sdf_part(f,lo,h,mat,C,W,n_tri,name):
    V,F,N=ami(gaussian_filter(f,.5),lo,h,n_tri);K.add(mat,np.asarray(V,float),N,C,W,F,name,keep=1);return K.L[-1]
def gridp(lo,hi,h):lo,hi=np.array(lo,float),np.array(hi,float);n=((hi-lo)/h).astype(int);return lo,np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).astype('f4')
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cone(p,a,b,ra,rb,kz=1.):a,b=np.array(a,float),np.array(b,float);q=p-a;d=b-a;L=d@d;t=np.clip((q@d)/L,0,1);e=q-t[...,None]*d;return np.sqrt(e[...,0]**2+e[...,1]**2+(e[...,2]*kz)**2)-(ra+(rb-ra)*t)
def ell_r(a,f,b,zc,th,n=2.2):s,c=np.abs(np.sin(th)),np.cos(th);d=np.where(c>=0,f-zc,zc-b);return ((s/a)**n+(np.abs(c)/d)**n)**(-1/n)
def uzu(x,y,r,a0,mw,n=12):t=np.linspace(0,1,n);a=np.radians(a0)+t*mw*2*np.pi;q=r*(1-.78*t);return np.stack([x+np.cos(a)*q,y+np.sin(a)*q],1)
# ---------------- 1. 胴の表
DO=tab([(262,11.8,9,-18),(276,13.5,11,-20),(290,24,16,-26),(299,40,20,-29),(308,46,27,-29),(318,41,34,-28),(330,40,40,-26),(345,41.5,43.5,-22),(357,40.5,43,-18),(370,37,42,-15),(385,35,41,-14),(397,35,41.2,-14),(408,37.5,42,-16),(418,42.5,44,-19),(428,47,46.8,-22),(435,48.5,47.5,-24),(441,46,44,-25),(450,48,41,-28)])
ZC=lambda py:np.interp(py,[262,300,345,395,440,510],[0,-4,8,13,9,3])
ys=np.arange(262,450,1.5);TOR=Maru(ys,gaussian_filter(np.array([ell_r(*DO(y),float(ZC(y)),TH,2.15) for y in ys]),(1,2),mode=('nearest','wrap')),ZC)
def joint(P):      # 65章: 関節からの 遠さで 胴・鎖骨・腕を なめらかに 混ぜる
    x=np.abs(P[:,0]);t=(x-47)*2-np.clip(628-P[:,1],0,40)*.9;ar=np.interp(t,[-30,0,20,40,60,85],[0,.13,.27,.58,.84,1]);sk=np.interp(t,[-80,-40,0,20,40,60,85],[0,.42,.63,.50,.25,.09,0])*ss(560,604,P[:,1]);ar=ar*ss(560,600,P[:,1]);return ar,sk
def W_ue(P):
    r=np.zeros((len(P),len(NB)));ar,sk=joint(P);y=P[:,1];hp=ss(548,505,y);r[:,BI['chest']]=(1-ar-sk).clip(0)*(1-hp);r[:,BI['hips']]=(1-ar-sk).clip(0)*hp;x=np.abs(P[:,0]);fo=ss(118,152,x);ha=ss(210,226,x);nk=ss(652,672,y)*(x<26)
    for s,g in(('L',1),('R',-1)):m=P[:,0]*g>0;r[:,BI['arm'+s]]+=ar*m*(1-fo);r[:,BI['fore'+s]]+=ar*m*fo*(1-ha);r[:,BI['hand'+s]]+=ar*m*ha;r[:,BI['sako'+s]]+=sk*m
    r*=(1-nk)[:,None];r[:,BI['head']]+=nk;return r
def jou():
    lo,g=gridp((-216,488,-44),(216,682,56),1.0);x,y,z=g[...,0],g[...,1],g[...,2];py=940-y;zc=ZC(py).astype('f4');th=np.arctan2(x,z-zc);rho=np.hypot(x,z-zc);R=TOR.r(th.ravel(),np.clip(py,262.1,449).ravel()).reshape(x.shape).astype('f4');f=(rho-R)*.9;f=np.maximum(f,np.maximum(262-py,py-449))
    for s in(1,-1):
        q=g*np.array([s,1,1],'f4');a=cone(q,(40,628,-5),(74,624,-6),14.6,13.4);a=smin(a,cone(q,(74,624,-6),(118,621.5,-6),13.4,11.2),3);a=smin(a,cone(q,(118,621.5,-6),(150,620.5,-5.5),11.0,11.3),3);a=smin(a,cone(q,(150,620.5,-5.5),(218,619,-5),11.3,8.2,1.08),3);a=smin(a,np.linalg.norm((q-np.array([47,629,-5]))*np.array([.9,1,1]),axis=-1)-15.6,4);f=smin(f,a,7.)
    return lo,f
lo_,fj=jou();HADA=sdf_part(fj,lo_,1.0,'skin',SKIN,W_ue,16000,'hada')
# ---------------- 2. 白い 服(そでなし): 体の面を 外へ 1.3 ふくらませて わきぐりで 切る
HADA=clip(HADA,HADA['P'][:,1]-(940-352));K.L[-1]=HADA
V,F,N=ami(gaussian_filter(fj-1.5,.5),lo_,1.0,15000);K.add('white',np.asarray(V,float),N,WHITE,W_ue,F,'shirt',keep=1);p=K.L.pop();P=p['P'];py=940-P[:,1];ax=np.abs(P[:,0]);waki=np.interp(py,[296,304,314,324,332,338,346],[35,34.5,34.5,36.5,40,46,60]);eri=np.interp(ax,[0,6,14,26,40],[313,311,304,297,290])
p=clip(p,waki-ax);P=p['P'];py=940-P[:,1];eri=np.interp(np.abs(P[:,0]),[0,6,14,26,40],[314,311,304,297,290]);p=clip(p,py-np.where(P[:,2]>0,eri,299));P=p['P'];p=clip(p,P[:,1]-(940-440.5))
P=p['P'];py=940-P[:,1];a_=np.arctan2(P[:,0],P[:,2]-ZC(py));d=1.1*np.sin(a_*7+py*.06)*ss(398,422,py)+.8*np.sin(a_*13+1)*ss(402,430,py)*ss(441,434,py);p['P']=P+p['N']*(d-3.5*ss(435,441,py))[:,None];K.L.append(p);SHIRT=p
CH=W_ue
def on(M,L,off,n=None):      # L=[(px,py)] 前 / [(px,py,'b')] 後ろ
    q=[]
    for v in L:q.append(M.on([(v[0],v[1])],'b' if len(v)>2 else 'f',off)[0])
    q=np.array(q);return q if n is None else cr(q,n)
def wrap(M,L,off,n=120,cl=False):      # 面に そった ひもの線(θ,py で つなぐ)
    th=[];
    for v in L:th.append(float(M.th([v[0]],[float(v[1])],'b' if len(v)>2 else 'f')[0]))
    th=np.unwrap(np.array(th));py=np.array([v[1] for v in L],float)
    if cl:sg=np.sign(th[-1]-th[0]) or 1;Q=np.r_[[(th[-1]-sg*2*np.pi,py[-1])],np.stack([th,py],1),[(th[0]+sg*2*np.pi,py[0]),(th[1]+sg*2*np.pi,py[1])]];k=len(th);t=np.linspace(0,k,n,endpoint=False);i=np.minimum(t.astype(int),k-1);u=(t-i)[:,None];a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[np.minimum(i+3,len(Q)-1)];R=.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
    else:R=rs(cr(np.stack([th*40,py],1),n*3),n)*np.array([1/40.,1])
    P=M.p(R[:,0],R[:,1],off);N=nz((P-np.stack([0*R[:,0],P[:,1],M.zc(R[:,1])],1))*A_(1,0,1));return P,N
def obi(M,L,off,w,C=KAWA,W=None,n=90,cl=False,t=.8,mat='kuro',name='obi',fuchi=True):
    P,N=wrap(M,L,off,n,cl);himo(K,mat,P,N,w,t,C,W or CH,8,cl,name=name)
    if fuchi:
        T=nz(np.gradient(P,axis=0));B=np.cross(T,N)
        for m in(1,-1):himo(K,'linem',P+B*(w*.80*m)+N*(t*.92),N,.28,.14,(92,92,102),W or CH,4,cl,name=name+'_nui')
    return P,N
def kana(c,N,w,h,rot=0,W=None,th_=.8,C=BRASS,pin=None,hiraki=0):      # 四角い 金具
    N=nz(N);x=nz(np.cross(A_(0,1,0),N));y=np.cross(N,x);r=np.radians(rot);x,y=x*np.cos(r)+y*np.sin(r),y*np.cos(r)-x*np.sin(r);q=np.linspace(0,2*np.pi,28,endpoint=False);f=lambda v:np.sign(v)*np.abs(v)**.3;L=c+x*(f(np.cos(q))*w)[:,None]+y*(f(np.sin(q))*h)[:,None]+N*.5;himo(K,'metal',L,N,th_,th_*.9,C,W or CH,7,True,name='kanagu')
    if pin is not None:himo(K,'metal',np.stack([c+x*w*pin+N*.9,c+N*1.3,c-x*w*pin*.1+N*.9]),y,.7,.6,C,W or CH,6,name='kanagu_bo')
from scipy.interpolate import griddata
def omote(P,y0=300,y1=440,sm=(1.0,2.)):      # 服の 本当の面 → (θ,py) の表
    py=940-P[:,1];th=np.arctan2(P[:,0],P[:,2]-ZC(py))%(2*np.pi);r=np.hypot(P[:,0],P[:,2]-ZC(py));Q=np.concatenate([np.stack([(th+d)*40,py],1) for d in(-2*np.pi,0,2*np.pi)]);y=np.arange(y0,y1,1.5);G=np.stack(np.meshgrid(TH*40,y),-1);T=griddata(Q,np.tile(r,3),G,'linear');B=TOR.r(np.broadcast_to(TH,T.shape),y[:,None]*np.ones(360))+1.5;T=np.where(np.isfinite(T),T,B);return Maru(y,gaussian_filter(T,sm,mode=('nearest','wrap')),ZC)
TS=omote(SHIRT['P']);TR=Maru(ys,np.maximum(TOR.T+1.5,np.array([TS.r(TH,np.full(360,np.clip(y,300,438))) if y>=300 else TOR.r(TH,np.full(360,y))+1.5 for y in ys])),ZC)
def zf(x,py,lv=1.5):      # まっ正面から見た時の 一番手前の面の z(肩のひもに 使う)
    i=int(round(x-lo_[0]));j=int(round(940-py-lo_[1]));c=fj[i,j]-lv;k=np.where((c[:-1]<0)&(c[1:]>=0))[0];k=k[-1];return lo_[2]+k+c[k]/(c[k]-c[k+1])
# ---------------- 3. 胸の 革ひも
def kata(L,w,name):
    L=cr(np.array(L,float),40);P=np.array([(x-360,940-y,zf(x-360,y)+1.3) for x,y in L]);P[:,2]=gaussian_filter(P[:,2],3,mode='nearest');T=nz(np.gradient(P,axis=0));N=nz(np.cross(T,A_(1,0,0)));N=N*np.sign(N[:,2:]);himo(K,'kuro',P,N,w,.9,KAWA,CH,8,name=name)
    for m in(1,-1):himo(K,'linem',P+np.cross(T,N)*(w*.8*m)+N*.82,N,.28,.14,(96,94,104),CH,4,name=name+'_nui')
    return P,N
Pk,Nk=kata([(330,296),(329,306),(327,318),(325.5,329)],4.7,'kata_R');c=Pk[15]+Nk[15]*1.2;kana(c,Nk[15],4.6,5.2,3,pin=None);c=Pk[30]+Nk[30]*1.2;kana(c,Nk[30],4.8,1.0,3,th_=.6)
q=np.linspace(-.15,np.pi+.15,18);c=Pk[-2]+Nk[-2]*1.6;himo(K,'metal',c+np.stack([np.cos(q)*4.9,-np.sin(q)*6.4+2,0*q+np.abs(np.cos(q))*-.6],1),A_(-.2,0,1),.95,.85,BRASS,CH,7,name='D_wa')
obi(TR,[(324,331),(345,325.5),(372,319.5),(397,314.5),(407,313)],.9,3.5,name='mune_1');Pk,Nk=kata([(391,298),(395,308),(399,321)],4.7,'kata_L');c=Pk[26]+Nk[26]*1.3;kana(c,Nk[26],4.9,5.4,14)
c=on(TR,[(348.5,325)],2.1)[0];kana(c,A_(-.1,.05,1),4.3,4.9,10,pin=-1)
obi(TR,[(327,367),(343,362),(364,360.3),(386,362),(401,366),(385,367.5,'b'),(360,368,'b'),(335,368,'b')],.9,4.5,cl=True,n=150,name='mune_2')
for x,w,h in((346.5,3.6,5.2),(371.5,6.6,5.5)):c=on(TR,[(x,362 if x<350 else 360.6)],2.1)[0];kana(c,(c-A_(0,c[1],8)),w,h,0)
obi(TR,[(347,366),(365,378.5),(384,391.5),(398,400.5),(341,404,'b'),(366,401,'b'),(392,397,'b'),(331,393),(349,385.5),(371,377),(399,367)],1.5,4.5,n=170,name='mune_3')
obi(TR,[(342,372,'b'),(363,384,'b'),(388,397,'b')],1.0,4.3,n=40,name='senaka_x')
c=on(TR,[(352,384.3)],3.0)[0];kana(c,(c-A_(0,c[1],8)),6.2,5.0,20,pin=-1);c=on(TR,[(361.5,380.8)],3.0)[0];kana(c,(c-A_(0,c[1],8)),1.0,5.0,20,th_=.6)
# ---------------- 4. 服の線・えりもと・影
sen=lambda L,w=.4,C=(150,148,166),off=.35,W=CH,M=None,side='f',tp=None:(lambda P,N:himo(K,'linem',P,N,w,.16,C,W,4,taper=tp if tp is not None else np.r_[np.linspace(.2,1,5),np.ones(15),np.linspace(1,.2,5)],name='sen'))(*wrap(M or TR,[v if side=='f' else (*v,'b') for v in L],off,30))
def ita(M,A,B,off,C,mat='body',W=CH,n=14,m=7,name='ita',side='f'):      # 2本の線の間の 面
    a,b=[rs(cr(np.array(f2(M,L,side)),40),n) for L in(A,B)];u=np.linspace(0,1,m)[None,:,None];Q=a[:,None]*(1-u)+b[:,None]*u;P=M.p(Q[...,0],Q[...,1],off);return surf(K,mat,P,C,W,P-np.stack([0*P[...,0],P[...,1],M.zc(Q[...,1])],-1),name=name)
f2=lambda M,P,side='f':np.stack([M.th(np.array(P,float)[:,0],np.array(P,float)[:,1],side),np.array(P,float)[:,1]],1)
ita(TR,[(360,311),(364,319),(371.2,333.5)],[(379,311),(376,319),(371.2,333.5)],.5,SKIN,'skin',name='munamoto');ita(TR,[(366.4,323),(369,328),(371.2,334)],[(375.2,323),(374,328),(371.2,334)],.8,HIMO,name='aka_shita');sen([(360,311),(364.5,319),(371.2,333.8)],.55,HIMO,.9);sen([(379,311),(376,319),(371.2,333.8)],.55,HIMO,.9)
for L in([(343,306),(357,318),(372,332.5),(368,345),(364.5,356)],[(350,321),(361,334),(367.5,346)],[(385,309),(379,325),(371.5,345),(366,357)],[(392,322),(381,342),(372.5,356)],[(346,396),(341,418),(338.5,432),(334,439)],[(354.5,391),(350,412),(347.5,438)],[(345.5,369),(346.5,378)]):sen(L)
def kage_(M,L,w,off=.5,C=(211,209,228),W=CH,side='f',mat='linem'):P,N=wrap(M,[v if side=='f' else (*v,'b') for v in L],off,18);himo(K,mat,P,N,w,.07,C,W,6,taper=np.interp(np.linspace(0,1,18),[0,.25,.6,1],[.2,1,.7,.03]),name='kage_')
for L,w in(([(327,343),(332,352),(338,358)],3.2),([(345,338),(346,348),(341,357)],1.6),([(352,336),(360,344),(363,354)],1.5),([(385,352),(393,347),(400,337)],2.6),([(329,372),(334,378),(333,388)],2.2),([(395,372),(394,381),(390,388)],2.4),([(326,404),(333,410),(330,419)],2.6),([(345,404),(336,414),(322,421)],2.0),([(362,402),(372,400),(384,404)],1.4),([(394,407),(386,418),(381,430)],2.8),([(372,418),(362,424),(352,426)],1.6),([(348,436),(362,433),(378,434)],2.2),([(398,420),(400,428),(394,436)],2.4),([(318,426),(326,433),(338,437)],2.4)):kage_(TR,L,w,.55)
for L,w in(([(342,352),(350,358),(362,361)],2.0),([(390,380),(380,390),(366,394)],2.2),([(336,412),(346,420),(352,432)],2.6),([(392,414),(380,424),(376,434)],2.8),([(362,408),(366,418),(362,430)],1.6)):kage_(TR,L,w,.55,side='b')
# ---------------- 5. 短いズボン
SH=tab([(436,46.5,43.5,-26),(450,50,42.5,-30),(464,52.5,42,-34),(480,55,41,-37),(495,57,40,-38),(512,58,40,-37)])
yh=np.arange(436,512,1.5);SHO=Maru(yh,np.array([ell_r(*SH(y),float(ZC(y)),TH,2.3) for y in yh]),ZC)
def W_koshi(P):r=np.zeros((len(P),len(NB)));y=P[:,1];k=ss(468,418,y)*.92;l=ss(-5,5,P[:,0]);r[:,BI['hips']]=1-k;r[:,BI['legL']]=k*l;r[:,BI['legR']]=k*(1-l);return r
def zubon():
    lo,g=gridp((-70,408,-48),(70,506,54),.9);x,y,z=g[...,0],g[...,1],g[...,2];py=940-y;zc=ZC(py);th=np.arctan2(x,z-zc);R=SHO.r(th.ravel(),np.clip(py,436.1,510).ravel()).reshape(x.shape);f=(np.hypot(x,z-zc)-R)*.9;f=np.maximum(f,np.maximum(437-py,py-499));t=1e3
    for s in(1,-1):q=np.hypot((x-s*30.3)/30.4,(z-3)/37.);d=(q-1)*32;d=np.maximum(d,np.maximum(470-py,py-524));t=np.minimum(t,d)
    f=smin(f,t,4.5);f=f+.9*np.sin(x*.16+py*.30)*ss(478,500,py)*ss(4,24,np.abs(x))*.6+.5*np.sin(py*.5-np.abs(x)*.22);return lo,f
lz,fz=zubon();Z=sdf_part(fz,lz,.9,'nuno',TAN,W_koshi,9000,'zubon');K.L.pop();K.L.append(clip(Z,Z['P'][:,1]-(940-515)))
# すその 折り返し(うすい灰色)
ao_=np.linspace(0,2*np.pi,72,endpoint=False)
for s,n_ in((1,'L'),(-1,'R')):
    r=lambda y,k:np.stack([s*30.4+np.sign(np.sin(ao_))*np.abs(np.sin(ao_))**.92*31.2*k-s*1.0*(np.sin(ao_)*s<-.8),np.full(72,940.-y),3.5+np.sign(np.cos(ao_))*np.abs(np.cos(ao_))**.92*38.2*k],1);rows=[r(511.6,.97),r(511.8,1.0),r(513,1.022),r(519,1.03),r(525.5,1.03),r(527.3,1.012),r(527.0,.965),r(517,.94)];P=np.stack(rows);P[:,:,1]+=(1.6*np.sin(ao_*2+s)-1.4*np.cos(ao_))[None]*.7;surf(K,'white',P,ORI,W_koshi,(P-A_(s*30.4,0,3.5))*A_(1,0,1)+A_(0,.001,0),True,'orikaeshi')
for L,w in(([(330,498),(345,505),(360,508)],2.6),([(398,497),(382,502),(366,507)],2.4),([(312,478),(322,490),(338,498)],1.8),([(404,484),(392,488),(380,490)],1.8),([(300,502),(312,506),(324,505)],2.0)):kage_(SHO,L,w,1.6,(40,35,40),W_koshi)
sen([(364,466),(364.5,480),(363,498)],.45,(30,27,31),.9,W_koshi,SHO);sen([(360,462),(360,485),(360,506)],.45,(30,27,31),1.1,W_koshi,SHO,'b')
# 赤い はだ着(ベルトの上に 少し)
obi(SHO,[(311,438),(335,443),(372,444.5),(403,443),(380,443,'b'),(340,443,'b')],.9,1.9,(150,30,40),HIPS,cl=True,mat='body',fuchi=False,name='aka_koshi')
# ---------------- 6. ベルト
BL=[(304,453),(330,455),(365,456.5),(396,458),(412,452),(405,449,'b'),(362,450,'b'),(316,450,'b')]
obi(SHO,BL,2.6,9.3,KAWA,HIPS,n=150,cl=True,t=1.3,name='belt')
c=on(SHO,[(366,456.6)],4.4)[0];kana(c,A_(.05,0,1),8.6,9.2,-1,HIPS,.95,pin=-1)
for x,y_ in((332,455),(383.5,457.5),(391,457.6)):P,N=wrap(SHO,[(x,y_-10.6),(x-.4,y_),(x-.8,y_+10.6)],4.3,14);himo(K,'kuro',P,N,3.0 if x!=391 else 1.2,.9,(58,58,66),HIPS,8,name='belt_wa')
for x,y_ in((321.5,454),(346.5,455.5)):c=on(SHO,[(x,y_)],4.0)[0];enban(K,'body',c,c-A_(0,c[1],5),1.2,.3,(16,15,18),HIPS,10,'ana')
c=on(SHO,[(362,450,'b')],4.4)[0];himo(K,'metal',[c+A_(0,9.4,0),c-A_(0,9.4,0)],A_(0,0,-1),.7,.6,BRASS,HIPS,6,name='belt_ushiro')
# ---------------- 7. 赤い組みひも と クナイの かざり
RP=[(305,477),(326,473.5),(350,469.5),(376,464),(404,464),(385,469,'b'),(360,464.5,'b'),(330,463,'b')];P,N=wrap(SHO,RP,2.6,220,True);a=np.arange(220)*.75;B=np.cross(nz(np.gradient(P,axis=0)),N)
for k in(0,np.pi):himo(K,'body',P+B*(np.cos(a+k)*.95)[:,None]+N*(np.sin(a+k)*.8)[:,None],N,1.15,1.0,HIMO,HIPS,6,True,name='kumihimo')
c=on(SHO,[(326,472)],4.6)[0];KS=W1(kusari=.85,hips=.15);tama(K,'body',c,(3.2,3,2.4),HIMO,HIPS,name='musubi')
for m,w in((1,4.2),(-1,4.6)):himo(K,'body',cr([c,c+A_(m*4,3.6,1),c+A_(m*8.3,2.4,.6),c+A_(m*7.6,-3,.6),c+A_(m*3,-1.5,1.2),c],24),A_(0,0,1),1.5,1.1,HIMO,HIPS,6,name='chou');himo(K,'body',cr([c,c+A_(m*2,-4,1),c+A_(m*3.6,-9,.6)],8),A_(0,0,1),1.3,1.0,HIMO,KS,6,name='fusa')
tama(K,'body',c+A_(.5,7,-.5),(2.2,4.2,1.2),(58,84,52),HIPS,name='ha');ck=A_(c[0],c[1]-11.5,46.5);q=np.linspace(0,2*np.pi,24,endpoint=False);himo(K,'metal',ck+np.stack([np.cos(q)*4.6,np.sin(q)*5.4,0*q],1),A_(0,0,1),1.0,.95,BRASS,KS,7,True,name='wa')
def kunai(c,L,w,C1=(96,110,124),C2=(40,42,52),W=KS,R=np.eye(3),d=.42,name='kunai'):      # 上の先 c から 下へ: ひし形の はがね
    y=[0,-.30*L,-L];S_=[(.5,.5),(w,w*d),(.05,.05)];O=[]
    for i,(yy,(a,b)) in enumerate(zip(y,S_)):O.append([(a,yy,0),(0,yy,b),(-a,yy,0),(0,yy,-b)])
    O=np.array(O,float)
    for i in range(2):
        for j in range(4):
            q=np.stack([O[i,j],O[i,(j+1)%4],O[i+1,(j+1)%4],O[i+1,j]]);n=np.cross(q[1]-q[0],q[3]-q[0]);m=q.mean(0)*A_(1,0,1);n=n if n@m>0 else -n;cc=np.array(C1 if (j in(1,) and i==0) or j==2 else C2,float);K.add('body',q@R.T+c,np.tile(nz(n)@R.T,(4,1)),cc,W,[(0,1,2),(0,2,3)],name)
kunai(ck+A_(0,-5.6,1),52,7.6,(112,128,142),(52,54,64),KS,Rx(-2))
# ---------------- 8. 腰の かばん(右)
def hako(c,R,w,h,d,C,W,mat='kuro',p=5,name='hako'):tama(K,mat,c,(w,h,d),C,W,R,(18,32),p,name)
Rk=Rz(-7)@Ry(-90+6);ck=A_(-63,940-477,17);f=lambda q:np.asarray(q,float)@Rk.T+ck
hako(ck,Rk,16.2,22.5,9.5,KAWA,HIPS,p=7,name='kaban')
x=np.linspace(-1,1,17)*16.9;bot=lambda q:-1.5-4.0*np.clip(1-np.abs(q)/7,0,1)-.4*np.abs(q/17)**6*-4;rows=[]
for t in np.linspace(0,1,16):
    L=[]
    for q in x:
        pr=rs(np.array([(20,-9.8),(23.4,-6),(23.9,2),(22.5,8.6),(18,10.9),(8,11.2),(bot(q),11.0)]),16);i=int(round(t*15));L.append((q,pr[i][0],pr[i][1]))
    rows.append(L)
P=np.array(rows,float);N=gn(P,out=P*A_(.3,1,1));sheet(K,'kuro',f(P),(56,56,64),HIPS,N@Rk.T,1.3,KAWA2,name='futa',ns=.6);himo(K,'linem',f(np.stack([x*.94,[bot(q)+2.0 for q in x],0*x+11.9],1)),A_(0,0,1)@Rk.T,.35,.2,(104,104,116),HIPS,4,name='nui')
b0=f([(0,4.5,11.8)])[0];tama(K,'metal',b0,(3.4,3.2,1.2),(150,122,74),HIPS,Rk,(8,14),name='kaza');himo(K,'metal',f([(0,7.5,12),(0,2,12.6),(0,-3.4,12.2)]),A_(0,0,1)@Rk.T,1.9,.8,(150,122,74),HIPS,6,taper=np.array([.3,1,.1]),name='kaza2')
himo(K,'linem',f([(-15.4,-9,9.75),(15.4,-9,9.75)]),A_(0,0,1)@Rk.T,.3,.2,(30,30,36),HIPS,4,name='nui')
exec(open('/home/claude/zev/ashi.py').read())
exec(open('/home/claude/zev/te.py').read())
