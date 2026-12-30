# 布 (第1形態): 点は (中心からのよこ, y, z)
def PN(sd,s,L,R,hem,fold,mo,mi,wt,**k):
    kw={a:k.pop(a) for a in ('bul','nu','nv','axis','M','sw','st','seed') if a in k}; L,R=fl(L,sd),fl(R,sd)
    if 'M' in kw: kw['M']=fl(kw['M'],sd)
    if 'sw' in kw: kw['sw']=(kw['sw'][0]*sd,*kw['sw'][1:])
    if k.get('ue') is not None:
        e=k.pop('ue')
        for E in (L,R):
            for i,p in enumerate(E):
                if p[1]>640: E[i]=(p[0],p[1],max(p[2],float(fmae(np.array([p[0]]),np.array([p[1]]))[0,2])+e))
    return Panel(L,R,hem,fold,**kw).put(B,mo,mi,wt,**k)
def SH(sd,P,W,mo,mi,wt,**k):
    P=[(p[0]*q,p[1],-60+(p[2]+60)*q) for p,q in zip(P,[.78,.95]+[1]*9)] if k.pop('hik',1) else P; return shita(B,fl(P,sd),W,mo,mi,wt,**k)
TW=lambda w:[(0,w*.45),(.32,w*1.35),(.58,w*1.25),(.76,w*.80),(.90,w*.30),(1,0)]
# ==== 紫の布: 正面・横・後ろの 絵の りんかく ====
F0,F1,F2=[MK.vio(1,v)&MK.sil(1,v) for v in (0,1,2)]; yy,xx=np.mgrid[0:1536,0:1024]
Aw=PC([540,600,700,800,900,1000,1100,1200,1300,1480],[50,90,150,200,236,264,290,320,350,365]); Zc=PC([540,600,900,1200,1480],[-40,-55,-110,-190,-250]); Zf=PC([540,600,900,1200,1480],[40,48,34,8,-12]); Zb=PC([540,600,850,1100,1250,1480],[-90,-110,-230,-400,-520,-600])
def fmae(x,y): r=np.clip(np.abs(x-511)/(Aw(y)*1.04),0,1); return np.stack([x+1.,y,Zc(y)+(Zf(y)-Zc(y))*np.sqrt(1-r**2.2)],-1)
def fusi(x,y): r=np.clip(np.abs(x-508)/(Aw(y)*1.04),0,1); return np.stack([1020-(x+0.),y,Zc(y)+(Zb(y)-Zc(y))*np.sqrt(1-r**2.4)],-1)
SQ=lambda y,z:np.where(z>Zc(y),.30+.70*np.sqrt(1-np.clip((z-Zc(y))/(Zf(y)-Zc(y)+30),0,1)**2),.50+.50*np.sqrt(1-np.clip((Zc(y)-z)/(Zc(y)-Zb(y)+30),0,1)**2))
def yoko(sd,k=.90): return lambda x,y:(lambda y,z:np.stack([512+sd*((lambda a,b,w:a*(1-w)+b*w)(Aw(y)*k,np.interp(z,[-600,-450,-300,-100,60],[200,250,270,236,226])/np.maximum(.1,SQ(y,z)),np.clip((y-1150)/140,0,1)))*np.where(z>Zc(y),.30+.70*np.sqrt(1-np.clip((z-Zc(y))/(Zf(y)-Zc(y)+30),0,1)**2),.50+.50*np.sqrt(1-np.clip((Zc(y)-z)/(Zc(y)-Zb(y)+30),0,1)**2)),y,z],-1))(y-14,400.-x)
Om=lambda x,y:np.broadcast_to(A_(0,0,1.),(len(x),3)); Ou=lambda x,y:np.broadcast_to(A_(0,0,-1.),(len(x),3))
aF,aB,aS=akarusa(1,0,F0,NV),akarusa(1,2,F2,NV),akarusa(1,1,F1,NV)
wAll=segw(B,[[f'{c}{i}{s}' for i in (1,2,3,4)] for _,s in SG for c in ('sF','sS','sB')],(600,720,'hips'))
wCa=segw(B,[['clav'+s]+[f'cp{i}{s}' for i in (1,2,3,4)] for _,s in SG],(430,520,'chest'))
R_=MK.reg; m2=lambda P,c=511:R_(P)|R_([(2*c-x,y) for x,y in P])

# ==== 絵の 色分けを そのまま 前・横・後ろの面へ ====
RB=Robe(1,511,400,[(540,50),(1480,365)],[(540,-40),(1480,-250)],[(540,40),(1480,-12)],[(540,-90),(1480,-600)],wAll,bx=1020); RB.sg,RB.kk=1.7,1.05
Af=PC([480,540,600,700,800,900,1000,1100,1200,1300,1480],[60,100,205,256,272,294,326,356,392,408,412]); ss_=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def grid_(f,sig=5):
    gx,gy=np.meshgrid(np.arange(0,1024,2.),np.arange(0,1536,2.)); Z=cv2.GaussianBlur(f(gx,gy).astype(np.float32),(0,0),sig); return lambda x,y:cv2.remap(Z,(np.asarray(x)/2).astype(np.float32).reshape(-1,1),(np.asarray(y)/2).astype(np.float32).reshape(-1,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(np.shape(x))
YC=lambda y:np.clip(y,480,1480)
_bz=np.full((768,512),-999.)
for iy in range(240,415,2):
    for ix in range(204,308,2): _bz[iy:iy+2,ix:ix+2]=on(ix*2.+2,iy*2.+2,0).z
def _hf(x,y):
    o=np.abs(x-511); Y=YC(y); c=Zc(Y); a=Zf(Y)+26*ss_((760-y)/200); z=c+(a-c)*np.sqrt(1-np.clip(o/(Af(Y)*1.03),0,1)**2.2); z=z-40*ss_((o-150)/50)*ss_((880-y)/90); b=_bz[np.clip((y/2).astype(int),0,767),np.clip((x/2).astype(int),0,511)]; return np.maximum(z,b+4-80*ss_((y-690)/110)-30*ss_((o-60)/40))
def _hb(x,y):
    o=np.abs(x-511); Y=YC(y); c=Zc(Y); r=np.clip(o/(Af(Y)*1.03),0,1); return c+(Zb(Y)-c)*np.sqrt(1-r**2.4)*(1-.16*ss_((r-.74)/.12))
Hf,Hb=grid_(_hf),grid_(_hb,4)
def yoko(sd,k=.985):
    """横の絵: まん中(Zc)より 前は 正面の布が, ずっと後ろは 後ろの布が 外がわになる"""
    def f(x,y):
        z=400.-x; Y=YC(y-10); c,a,b=Zc(Y),Zf(Y),Zb(Y); df=np.clip((z-c)/(a-c),0,.985); db=np.clip((c-z)/(c-b),0,.985); r=np.where(z>c,(1-df**2)**(1/2.2)*(.965-.22*ss_((z-c+10)/40)),(1-db**2)**(1/2.4)*(1.04-.16*ss_((db-.74)/.14)-.075*ss_((z-c+75)/40))); O=Af(Y)*(k-.05*ss_((z+430)/120)*ss_((y-900)/100))*r*(1-.26*ss_((y-1150)/190)*ss_((z+430)/150)); lim=172+260*ss_((-128-z)/80)+300*ss_((y-800)/110); return np.stack([512+sd*np.minimum(O,lim),y-10,z],-1)
    return f
_o0=RB.out
def _pos(v,sd=1,off=0):
    if v==0: return lambda x,y:np.stack([x+1.,y,Hf(x+1.,y)+off],-1)
    if v==2: return lambda x,y:np.stack([1020-x,y,Hb(1020.-x,y)-off],-1)
    q=yoko(sd); return lambda x,y:q(x,y)+A_(sd*off,0,0)
RB.pos=_pos
_gs={}
def goldm1(v):
    if v not in _gs:
        g=MK.kin(1,v).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1.3)
        if v in(0,2): c=1022 if v==0 else 1020; M=np.float32([[-1,0,c],[0,1,0]]); g=(g+cv2.warpAffine(g,M,(1024,1536)))/2
        g=(g>.40).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); n,L,st,_=cv2.connectedComponentsWithStats(1-g); g[np.isin(L,[i for i in range(1,n) if st[i,4]<130])]=1; n,L,st,_=cv2.connectedComponentsWithStats(g); _gs[v]=np.isin(L,[i for i in range(1,n) if st[i,4]>=70])
    return _gs[v]
_c1=MK._c1=getattr(MK,'_c1',MK.cls)
def cls1(f,v,med=7):
    L=_c1(f,v,3).copy(); g=goldm1(v); _h=MK.hsv(f,v); L[(L==1)&(_h[2]<108)&(_h[1]<112)]=2
    if f!=1: return _c1(f,v,med)
    # 金の下は まわりの布の色で うめる
    K=np.stack([cv2.GaussianBlur(((L==k)&~g).astype(np.float32),(0,0),5) for k in (1,2,3,5)]); F_=np.array([1,2,3,5])[K.argmax(0)]; L=np.where(g|(L==4),F_,L); return cv2.medianBlur(L.astype(np.uint8),med)
MK.cls=cls1
def kin(v,m,sd=1,mat=GD,top=13,step=4.5,wt=None,off=7,sl=.95): g=m&goldm1(v); hagane(B,g,RB.pos(v,sd,off-2),RB.out(v,sd),wt or RB.wt,mat,tone=akarusa(1,v,g,mat,sig=1.8,k=.45))
def iro(v,R,fill,mats,sd=1,step=8,fold=5,base=NV,bmi=ND):
    L=MK.cls(1,v); S=MK.sil(1,v)&~((yy>1405)&(MK.hsv(1,v)[1]<60)&(MK.hsv(1,v)[2]>150)); R=R&S; o=RB.out(v,sd); g=suji(511 if v!=1 else 400,300,3+v)[1]; fo=lambda x,y:fold*g(x,y)*np.clip((y-640)/400,0,1); kiri(B,R|fill,RB.pos(v,sd),base,bmi,RB.wt,o,akarusa(1,v,R&(L==1),base,k=RB.kk,sig=RB.sg,lo=0.,rad=(511 if v!=1 else 420,330,26)),step=step,fold=fo)
    for i,(k,(mo,mi)) in enumerate(mats.items()):
        m=MK.clean(R&(L==k),1,2,160); m=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0; m&=R
        if m.any(): kiri(B,m,RB.pos(v,sd,2.6+2.2*i),mo,mi,RB.wt,o,akarusa(1,v,R&(L==k),mo,k=RB.kk,sig=RB.sg,lo=0.,rad=(511 if v!=1 else 420,330,26)),step=step,fold=fo,th=1.2,o=0,c=1)
ML={2:(NK,NK),5:(NL,NL),3:(NW,NL)}
LR=lambda P,c=1022:R_(P)|R_([(c-x,y) for x,y in P]); f_=lambda P:[(a/.98+20,b/.98+20) for a,b in P]
ta=lambda y:np.interp(y,[540,560,700,800,840,1000,1100,1480],[0,0,0,30,68,64,48,42])
mf=LR([(511,530),(440,530),(390,560),(350,590),(332,630),(334,720),(326,800),(296,860),(236,900),(160,935),(120,1000),(60,1080),(40,1480),(511,1480)])&(np.abs(xx-511)>ta(yy))&(np.abs(xx-511)<Af(np.clip(yy,480,1480))*np.interp(yy,[760,860,1230,1300],[1.1,.93,.93,1.1]))
ff=LR([(511,560),(420,600),(360,690),(300,860),(262,1060),(224,1180),(232,1250),(290,1290),(380,1240),(436,1130),(511,1100)])
iro(0,mf,ff,ML); kin(0,mf&(np.abs(xx-511)<Af(np.clip(yy,480,1480))*np.interp(yy,[1100,1240],[.86,1.1])))
# 腰から胸の 金の つる: 正面の絵の形
_hz=lambda x,y:np.interp(np.abs(x-511),[0,60,120,170,220],[84,76,50,18,-24])
def _ht(x,y): a=_hz(x,y); b=_bz2[np.clip((y/2).astype(int),0,767),np.clip((x/2).astype(int),0,511)]; w=ss_((y-500)/50); return np.where(b>-900,np.maximum(b,a*w+b*(1-w)),a*w-20*(1-w))
_bz2=np.full((768,512),-999.)
for iy in range(190,300,2):
    for ix in range(190,322,2): z=on(ix*2.+2,iy*2.+2,0).z; _bz2[iy:iy+2,ix:ix+2]=z if z!=40 else -999.
Ht=grid_(_ht,3); _pk=RB.pos; RB.pos=lambda v,sd=1,off=0:(lambda x,y:np.stack([x+1.,y,Ht(x+1.,y)+off],-1)); RB.wt=wBd
mt=LR([(511,440),(470,440),(440,470),(420,490),(380,520),(330,590),(300,720),(330,735),(400,690),(440,740),(470,700),(490,640),(511,640)])&~R_([(480,490),(542,490),(560,552),(542,620),(480,620),(462,552)])
_hp=RB.pos(0,1,9)
for P,W in (([(441,552),(439,570),(440,592),(442,616)],[6,5.5,6.5,11]),([(442,610),(422,624),(402,644),(386,664),(366,687),(345,704),(320,721)],[9,7.5,7,8,10.5,9,0]),([(368,696),(372,710),(378,722)],[6,4.5,0]),([(438,612),(428,638),(418,668),(413,698),(410,730)],[10,8.5,6.5,4,0]),([(440,612),(460,621),(483,645)],[10,9,0]),([(482,644),(464,655),(452,671),(443,688)],[3,9,6.5,0]),([(440,570),(431,556),(434,542),(437,528)],[6,6.5,4.5,0]),([(434,556),(422,562),(413,574)],[6,5,0]),([(441,566),(454,553),(467,541),(476,530)],[6,6.5,5,0]),([(448,614),(464,600),(473,586),(488,573),(502,558)],[8,8,6,6.5,5]),([(452,492),(466,503),(479,514),(490,530),(504,547)],[0,6.5,5.5,5.5,6]),([(482,516),(491,502),(487,478)],[4.5,3.5,0]),([(466,556),(474,566),(478,578)],[4,4,0]),([(412,612),(424,612),(438,606)],[0,4,6])):
    for g in (0,1): yaiba_(B,P if not g else [(1022-x,y) for x,y in P],W,_hp,RB.out(0),wBd)
RB.pos=_pk; RB.wt=wAll
ms=R_(f_([(312,1440),(250,1440),(296,1240),(322,900),(314,790),(300,730),(370,640),(420,500),(500,480),(530,530),(560,610),(600,660),(660,760),(730,870),(790,960),(860,1010),(1000,1100),(1000,1440)]))
arm=R_(f_([(360,470),(440,480),(470,580),(440,630),(370,670),(340,720),(335,800),(290,830),(270,700),(330,620)]))
fs=R_([(470,600),(560,640),(700,860),(800,1040),(860,1180),(820,1320),(440,1330),(380,1200),(360,900),(350,740),(420,640)])
_Yc=np.clip(yy-10,480,1480); _db=(Zc(_Yc)-(400.-xx))/(Zc(_Yc)-Zb(_Yc)); mk=ms&(_db<.93); ms=ms&((_db<np.interp(yy,[960,1250],[.96,.975]))|(yy>1262)); fs=fs&(_db<.90)   # 後ろの まん中へ 回りこむ所は 後ろの絵にまかせる
for sd,s in SG: RB.wt=wS[s]; iro(1,ms&~arm,fs,ML,sd=sd); kin(1,mk&~arm,sd)
RB.wt=wAll
mb=LR(f_([(482,690),(430,690),(400,780),(300,790),(250,790),(228,700),(205,790),(160,880),(120,960),(90,1080),(40,1180),(40,1440),(482,1440)]),1020); tb=lambda y:np.interp(y,[540,700,800,900,1000,1100,1480],[36,50,56,62,62,46,40]); mb&=np.abs(xx-510)>tb(yy)
fb_=LR(f_([(482,520),(420,540),(330,600),(262,700),(230,800),(210,900),(200,1000),(180,1100),(200,1180),(420,1160),(482,1080)]),1020)&(np.abs(xx-510)>tb(yy))
iro(2,mb,fb_&(yy<860),ML,base=NW,bmi=NL) if 0 else iro(2,mb,fb_,ML); kin(2,mb)
kiri(B,fb_&(yy<840),lambda x,y:RB.pos(2,1,9)(x,y),NW,NL,wAll,RB.out(2),lambda x,y:-.10+.06*np.sin(x*.12+y*.01),step=11)
for sd,s in SG:
    w1,w2=wS[s],wC[s]
    SH(sd,[(58,850,60),(66,920,92),(62,1040,110),(64,1200,120),(56,1335,138)],[(0,6),(.4,14),(.75,13),(.9,7),(1,0)],NP,NP,w1,seed=6,tone=.02,itone=-.10,notch=1)
    # 9 上腕: 紫のそで → 白い たれ布(外は短く, 内は長い)
    def sode(pts,r0,mo,mi,nw,am,ext,trim,tone=0,n=14,m=41):
        U=np.linspace(0,1,m)[None,:]; Vv=np.linspace(0,1,n)[:,None]; AP=cr(fl(pts,sd),n); d=unit(np.gradient(AP,axis=0)); u_=unit(np.cross(d,A_(0,0,1.))); v_=np.cross(d,u_); r=np.interp(Vv[:,0],np.linspace(0,1,len(r0)),r0); an=U[0]*2*pi; w=np.sin(an*nw+Vv*3+.8*np.sin(an*2)); rr=r[:,None]*(1+am*w*Vv); P=AP[:,None]+(np.cos(an)*rr)[...,None]*u_[:,None]+(np.sin(an)*rr*1.05)[...,None]*v_[:,None]; ou=P-AP[:,None]; inn=np.clip(.5-.6*sd*unit(ou)[...,0],0,1); P=P+A_(0,1,0)*(ext*Vv**2*inn)[...,None]; F=gridF(n,m); q=P.reshape(-1,3); f=F[5]; flp=np.dot(np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]]),ou.reshape(-1,3)[f[0]])<0; F=F[:,::-1] if flp else F
        put(B,mo,q,F,(.5+tone+.14*w*Vv**.6-.10*(w<-.7)*Vv).reshape(-1),wA[s]); put(B,mi,(P-ou*.05).reshape(-1,3),F[:,::-1],.34,wA[s])
        if trim: tube(B,GD,P[-1],trim,wA[s],.6,out=lambda Q,c=AP[-1]:Q-c,raw=True,prof=[(0,1),(1,1)],n=5)
    sode([(104,440,-52),(140,478,-58),(172,520,-62)],[36,44,44],NV,ND,7,.07,0,0,-.14); sode([(142,486,-58),(172,520,-62),(200,556,-66)],[38,52,60],NW,NL,9,.13,58,5.5,-.14)
    for y0,wd in ((506,6),(528,4)): tube(B,GD,fl([(96,y0-14,8),(130,y0-8,2),(164,y0+4,-14),(196,y0+18,-40)],sd),wd,wA[s],.7,out=(sd*.4,0,1),sharp=True,seg=14,prof=[(0,.2),(.3,1),(.7,.8),(1,.05)])
# 肩の よこ: 横の絵の 金と白を 肩の丸みへ
def _kt(sd,off): return lambda x,y:(lambda z:np.stack([512+sd*(48+116*np.sqrt(np.clip(1-(np.maximum(0,y-436)/104)**2-((z+70)/112)**2,0,1))+np.clip(400-y,0,90)*.22+off),y,z],-1))(400.-x)
L1=MK.cls(1,1); hd_=R_([(372,392),(420,372),(452,330),(470,300),(520,280),(562,360),(566,430),(585,470),(580,540),(520,520),(440,500),(380,470)])
for sd,s in SG:
    w_=segw(B,[['clav'+s,'arm'+s]]); o_=RB.out(1,sd)
    ku=hd_&(L1!=3)&(L1!=5)&(yy>372); kiri(B,ku,_kt(sd,2),ND,ND,w_,o_,akarusa(1,1,ku,ND,sig=2.,k=.9),step=9,o=1,c=2,amin=400)
    sh=hd_&((L1==3)|(L1==5))&(yy>396)&(xx<535); kiri(B,sh,_kt(sd,6),NW,NL,w_,o_,akarusa(1,1,sh,NW,sig=2.,k=1.),step=8,o=1,c=1,amin=200)
    hagane(B,hd_&goldm1(1)&(yy>404),_kt(sd,7),o_,w_)
