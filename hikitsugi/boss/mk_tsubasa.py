# 魔王の影 第2形態の翼(50章): refs/maou_wing.png の正面図を 2倍にした画素で読んだ 羽の線(根もと→先, 太さ)と, 色で取った 金の枠・光るひび
import cv2,numpy as np,random
from scipy.spatial import Delaunay,cKDTree
from skimage.morphology import skeletonize
_I=cv2.imread('/home/claude/refs/maou_wing.png'); _K={-1:cv2.resize(_I[:1000,0:730],(1460,2000),interpolation=cv2.INTER_CUBIC),1:cv2.resize(_I[:1000,790:1536],(1492,2000),interpolation=cv2.INTER_CUBIC)}
SC=.52; ZK=.50; Z00=-120
def uv(sd,x,y): return (36+((1447-x) if sd<0 else (x-33))*SC, 636+(y-975)*SC)      # 絵の画素 → 体からの横の はなれ, 高さ(px)
def zz(o,y): o=max(0,o-36); return Z00-ZK*o+70*np.sin(min(1,o/860)*np.pi)*.6-.00012*(y-600)**2*min(1,o/300)
def P3(sd,x,y,k): o,v=uv(sd,x,y); n=np.array((sd*ZK*.9,0,1.)); n/=np.linalg.norm(n); return np.array((X+sd*o,v,zz(o,v)))+n*k
def put_(sd,s,mat,vs,fs,cs,smooth=True,keep=False):
    B.add('wA'+s,mat,[tuple(p) for p in vs],[tuple(int(i) for i in f) for f in fs],[tuple(c) for c in cs],smooth); B.WT[len(B.P)-1]=wgw(s)(B.P[-1][2]); keep and B.keep.add(len(B.P)-1)
def crm(P,n):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; from scipy.interpolate import CubicSpline as CS; return (CS(d/d[-1],P)(np.linspace(0,1,n)) if len(P)>2 else P[0]+(P[-1]-P[0])*np.linspace(0,1,n)[:,None])
HW=[(0,.34),(.10,.58),(.30,.90),(.50,1.),(.68,.88),(.82,.60),(.93,.26),(1,.0)]
def hane1(sd,s,L,w,mat,k,tone,rg,yabu=0,seg=13,sori=8,kage=.10):
    """羽1枚: まん中に軸の折れ目。片がわは少し暗い(絵の 平らな2色)。yabu=ふちの やぶれ"""
    C=crm(L,seg); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; t=np.linspace(0,1,seg); W=w*np.interp(t,*zip(*HW)); S=(-1,-.45,0,.45,1); vs=[];cs=[]; g0=rg.choice((-1,1)); ln=np.linalg.norm(np.diff(C,axis=0),axis=1).sum()
    for bk in (0,1):
        for i in range(seg):
            a=[W[i]*(1-yabu*(rg.random()**1.6)*min(1,max(0,(t[i]-.30)/.25)))*(1+(.28*yabu if rg.random()<.3 else 0)) for _ in (0,1)] if not bk else A_[i]
            if not bk: (A_:=globals().setdefault('_Aq',{}))[i]=a
            for j,q in enumerate(S):
                e=a[0 if q<0 else 1]; p=C[i]+N[i]*q*e+(T[i]*(rg.uniform(-.5,.5)*w*yabu*.5) if abs(q)==1 and not bk and yabu else 0); kk=k+(1-abs(q))*w*SC*.16*(-1 if bk else 1)+sori*np.sin(t[i]*np.pi)-(2.2 if bk else 0)-10*t[i]**2
                vs.append(P3(sd,p[0],p[1],kk)); tn=tone(t[i]) if callable(tone) else tone; cs.append((1.,.5+tn-(kage if q*g0>0 else 0)+(.07 if q==0 else 0)-(.10 if bk else 0),.5))
    M=len(S); fs=[]; n=seg*M; fl=sd<0
    for b in (0,1):
        for i in range(seg-1):
            for j in range(M-1):
                a,c,d,e=[b*n+v for v in (i*M+j,i*M+j+1,(i+1)*M+j+1,(i+1)*M+j)]; q=(a,c,d,e)
                fs.append(q if (b==0)==(not fl) else q[::-1])
    V_=np.array([tuple(v) for v in vs]); f=fs[len(fs)//4]; nn=np.cross(V_[f[1]]-V_[f[0]],V_[f[2]]-V_[f[0]])
    if nn[2]<0: fs=[q[::-1] for q in fs]
    put_(sd,s,mat,vs,fs,cs,True)
def kata_(m,eps,step):      # 形 → (点, 三角, ふちからの深さ)
    m=m.astype(np.uint8); D=cv2.distanceTransform(m,cv2.DIST_L2,5); P=[]; nb=0
    for c in cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        if len(c)<24: continue
        a=cv2.approxPolyDP(c,eps,True)[:,0].astype(float)
        for p,q in zip(a,np.roll(a,-1,0)): r=max(1,int(np.hypot(*(q-p))/(step*1.3))); P+=[p+(q-p)*h/r for h in range(r)]
    nb=len(P); sk=skeletonize(m>0)&(D>3); ys,xs=np.nonzero(sk); oc=np.zeros_like(m)
    for i in np.argsort(-D[ys,xs]):
        if oc[ys[i],xs[i]]: continue
        cv2.circle(oc,(int(xs[i]),int(ys[i])),int(step*.8),1,-1); P.append(np.array((xs[i],ys[i]),float))
    P=np.array(P); t=Delaunay(P).simplices; c=P[t].mean(1).round().astype(int); t=t[m[np.clip(c[:,1],0,m.shape[0]-1),np.clip(c[:,0],0,m.shape[1]-1)]>0]; h=np.r_[np.zeros(nb),D[P[nb:,1].astype(int),P[nb:,0].astype(int)]]; return P,t,h
def iro_(sd): q=cv2.cvtColor(cv2.GaussianBlur(_K[sd],(0,0),1.2),cv2.COLOR_BGR2HSV).astype(int); return q[...,0]*2,q[...,1]/2.55,q[...,2]/2.55
def okii(m,a): n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); return np.isin(l,[i for i in range(1,n) if st[i,4]>a])
def kin(sd,s):      # 金の枠: 絵の金の形。まん中の線が 山になる とがった板(表と裏)
    H,S,V_=iro_(sd); m=((H<56)|(H>345))&(S>17)&(V_>14)&(V_<99.5); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); m=okii(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),6000)
    if sd<0: z=np.zeros_like(m,np.uint8); cv2.fillPoly(z,[np.array([(760,215),(880,40),(1120,240),(1130,420),(1460,980),(1400,980),(1300,870),(1180,760),(1000,560),(900,480),(690,525),(690,490),(860,405),(890,330)])],1); m=m&(cv2.dilate(z,np.ones((9,9)))>0)
    f=m.astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(1-f); [f.__setitem__(l==i,1) for i in range(1,n) if st[i,4]<5000]; m=cv2.GaussianBlur(f.astype('f4'),(0,0),1.6)>.5
    P,t,h=kata_(m,1.8,24); _sk=cKDTree(P[h>0]); _hh=h[h>0]; usu=lambda x,y:2.5+min(9,_hh[_sk.query((x,y))[1]]*.42); print('金',sd,int(m.sum()),'点',len(P))
    for g in (1,-1):
        Q=[P3(sd,x,y,g*(usu(x,y)+min(24,a*1.05))) for (x,y),a in zip(P,h)]; vs=[];fs=[];cs=[]
        for a,b,c in t:
            p=[Q[a],Q[b],Q[c]]; nn=np.cross(p[1]-p[0],p[2]-p[0]); p=p if nn[2]*g>0 else [p[0],p[2],p[1]]; nn=nn*np.sign(nn[2]*g); nn/=np.linalg.norm(nn)+1e-9; i=len(vs); vs+=p; fs.append((i,i+1,i+2)); cs+=[(1.,.5+float(np.clip(nn@np.array((-.45,-.62,.64))*.10-.02,-.2,.2)),.5)]*3
        put_(sd,s,'r_mkG',vs,fs,cs,False,True)
    # ふち(表と裏をつなぐ 細い帯)
    for c in cv2.findContours(m.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        if len(c)<24: continue
        a=cv2.approxPolyDP(c,1.6,True)[:,0].astype(float); vs=[];fs=[]; n=len(a)
        for x,y in a: e_=usu(x,y); vs+=[P3(sd,x,y,e_),P3(sd,x,y,-e_)]
        for i in range(n): j=(i+1)%n; fs.append((2*i,2*j,2*j+1,2*i+1))
        ar=cv2.contourArea(a.astype('f4'),True); fs=[q[::-1] for q in fs] if (ar>0)==(sd<0) else fs; put_(sd,s,'r_mkG',vs,fs,[(1.,.36,.5)]*len(vs),False,True)
def hibi(sd,s):      # 光るひび: 絵の 光っている所の形
    H,S,V_=iro_(sd); m=(V_>63)&(S>46)&(H>255)&(H<345); m=okii(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),330); P,t,h=kata_(m,1.3,9); pk=cv2.GaussianBlur(((H>300)&m).astype('f4'),(0,0),9)
    for g in (1,-1):
        vs=[P3(sd,x,y,g*33.) for x,y in P]; cs=[]
        for (x,y),a in zip(P,h): q=min(1,pk[int(y),int(x)]*2.2); c=np.array(lin('#9a35ff'))*(1-q)+np.array(lin('#ff3fb0'))*q; w=min(1,a/9)*.45; cs.append(tuple(c*(1-w)+np.array(lin('#f2c8ff'))*w))
        fs=[]
        for a,b,c in t: nn=np.cross(vs[b]-vs[a],vs[c]-vs[a]); fs.append((a,b,c) if nn[2]*g>0 else (a,c,b))
        put_(sd,s,'glow',vs,fs,cs,False,True)
SH1=[([(850,222),(760,140),(600,60),(345,22)],56),([(800,230),(560,190),(330,320),(148,443)],60),([(740,260),(430,390),(210,505),(15,665)],66),([(680,300),(390,560),(170,740),(25,963)],74),([(620,420),(270,800),(95,1080),(20,1450)],84),([(520,700),(280,1050),(200,1350),(192,1622)],58),([(500,760),(270,1150),(285,1550),(435,1902)],84),([(540,760),(360,1200),(460,1500),(645,1795)],92),([(560,640),(470,1050),(545,1250),(682,1467)],78),([(600,540),(455,850),(520,1050),(635,1173)],70),([(760,480),(640,820),(640,1050),(715,1230)],66),([(860,520),(800,760),(815,930),(865,1078)],54),([(700,520),(560,760),(540,900),(600,1060)],60)]
SH2=[([(760,220),(660,310),(606,450),(598,593)],54),([(620,300),(505,520),(545,720),(650,885)],70),([(640,330),(440,600),(455,760),(520,880)],58),([(660,300),(445,520),(405,660),(420,795)],50),([(770,205),(620,225),(500,280),(440,345)],44),([(640,310),(430,410),(330,480),(262,605)],50),([(560,520),(265,1000),(215,1180),(240,1340)],50),([(520,620),(275,960),(330,1150),(470,1255)],62),([(600,400),(360,640),(260,760),(255,885)],56),([(560,600),(470,820),(460,1000),(470,1230)],54),([(700,250),(480,330),(300,400),(200,470)],52),([(620,430),(330,700),(200,880),(120,1060)],60)]
SH3=[([(1110,690),(950,1000),(930,1080),(910,1165)],50),([(1170,740),(1070,930),(1040,1030),(1032,1130)],46),([(1220,780),(1160,980),(1130,1100),(1130,1225)],50),([(1290,820),(1255,1000),(1260,1110),(1280,1220)],46),([(1335,860),(1360,960),(1375,1030),(1378,1095)],34),([(1385,890),(1400,950),(1410,1000),(1420,1040)],26),([(1260,800),(1200,960),(1190,1040),(1200,1090)],40),([(1040,620),(930,820),(915,900),(935,980)],46),([(960,560),(820,780),(800,860),(805,925)],50),([(900,430),(700,560),(640,660),(610,790)],60),([(930,340),(760,310),(680,340),(620,420)],50),([(910,330),(740,420),(680,500),(640,600)],54)]
KR1=[([(900,210),(1160,420),(1370,690),(1482,945)],78),([(960,280),(1260,680),(1420,1080),(1455,1495)],92),([(940,340),(1200,800),(1290,1200),(1220,1550)],74),([(880,300),(1120,780),(1150,1350),(1010,1720),(828,1948)],112),([(1100,1380),(1040,1520),(960,1640),(880,1740)],44),([(880,380),(1040,850),(1030,1200),(890,1440)],70),([(800,300),(950,690),(985,940),(890,1145)],66),([(640,430),(770,800),(790,1150),(778,1455)],78),([(510,520),(590,800),(565,980),(580,1140)],60),([(560,500),(660,760),(640,900),(605,1010)],52),([(245,760),(270,960),(345,1180),(368,1340)],52),([(190,820),(165,1030),(210,1160),(220,1275)],46),([(130,880),(100,980),(78,1060),(93,1158)],36),([(330,700),(390,900),(430,1000),(465,1060)],54),([(1150,1000),(1290,1180),(1390,1260),(1410,1370)],56),([(1120,300),(1180,480),(1230,620),(1245,740)],50),([(930,640),(960,800),(985,950),(1020,1050)],56)]
KR2=[([(700,240),(900,420),(975,640),(985,840)],74),([(800,215),(1040,370),(1130,520),(1170,650)],74),([(640,260),(740,300),(790,360),(820,420)],46),([(560,480),(640,590),(680,680),(700,770)],46),([(620,360),(820,520),(900,640),(960,790)],70),([(880,230),(1080,560),(1180,820),(1200,1060)],76),([(960,250),(1180,460),(1270,640),(1300,830)],62),([(700,420),(800,600),(830,740),(820,900)],58),([(470,560),(540,680),(560,760),(555,850)],44),([(880,430),(1040,700),(1100,960),(1085,1240)],78),([(960,420),(1200,900),(1250,1100),(1210,1340)],66)]
def dan3(sd,s,BL,mats,tone,rg,yabu,rows,w0,ln,k0):      # 枠にそって 小さい羽を 段にして 並べる(うろこの ように)
    B_=crm(BL,60)
    for r,(l,w,n) in enumerate(rows):
        for i in range(n):
            u=(i+.5*(r%2)+rg.uniform(-.15,.15))/n; p=B_[int(np.clip(u,0,1)*59)]; an=np.interp(u,[0,.4,1],ln); d=np.array((np.cos(np.radians(an)),np.sin(np.radians(an)))); q=np.array((-d[1],d[0]))*(1 if sd>0 else -1); L=l*rg.uniform(.85,1.15)*np.interp(u,[0,.5,1],w0); o=p-d*18
            hane1(sd,s,[o,o+d*L*.5+q*L*.05,o+d*L-q*L*.06],w*rg.uniform(.9,1.12)*np.interp(u,[0,1],[1.1,.8]),mats,k0+r*3.0,tone(r)+rg.uniform(-.05,.05),rg,yabu,seg=8,sori=4,kage=.07)
def tsubasa_(sd,s):
    rg=random.Random(7+sd); W_=sd<0; F,Fd=('r_mkF','r_mkFs') if W_ else ('r_mkB','r_mkB'); A,C=(SH1,SH2) if W_ else (KR1,KR2); ya=0 if W_ else .62
    up=(lambda t:.06-.10*t) if W_ else (lambda t:-.08+.30*t**1.4)
    for k_,dt in ((-12,-.10 if W_ else -.07),(-1,0)):      # 長い羽: 奥にもう1枚 少しずらして 厚みと すき間ふさぎ
        for i,(L,w) in enumerate(A):
            L=np.array(L,float)
            if k_<-5: L=L+np.array((rg.uniform(14,26)*(1 if W_ else -1),-rg.uniform(20,60)))*np.linspace(.2,1,len(L))[:,None]
            hane1(sd,s,L,w*(1.05 if k_<-5 else 1),Fd if k_<-5 else F,k_+(i%4)*1.7,(lambda t,dt=dt+rg.uniform(-.05,.05):up(t)+dt),rg,ya,seg=15)
    for g in (1,-1):      # 表と裏に 中くらいの羽
        for i,(L,w) in enumerate(C): hane1(sd,s,L,w,F,(4+(i%4)*1.5)*g-(0 if g>0 else 4),(.07 if W_ else .02)+rg.uniform(-.03,.03)*(1 if W_ else 2.4),rg,ya*.35,seg=12,sori=5)
        if W_:
            if g>0: [hane1(sd,s,L,w,Fd,-3+(i%3)*1.6,-.03+rg.uniform(-.03,.03),rg,0,seg=11) for i,(L,w) in enumerate(SH3)]
            dan3(sd,s,[(930,300),(960,420),(1060,560),(1200,720),(1330,830),(1410,920)],Fd,lambda r:-.03+.035*r,rg,0,[(330,40,9),(250,38,11),(180,34,13),(120,28,15)],[1.15,1.,.42],[165,128,84],(-7 if g>0 else -14))
        else:
            dan3(sd,s,[(700,215),(570,330),(560,450),(470,560),(330,690),(190,820),(90,930)],F,lambda r:-.12+.03*r,rg,.18,[(330,44,10),(240,40,12),(165,34,14)],[1.25,1.,.40],[42,58,96],(-6 if g>0 else -13))
    kin(sd,s)
    if not W_: hibi(sd,s)
