# 帽子の形を 手本の24方向に 計算で合わせる → bousi_hyo.npy  (表: 帯の中心と大きさ・つばのふち16点・山の中心線)
import numpy as np,cma,sys,cv2
from hakari import *
from scipy.interpolate import CubicSpline,PchipInterpolator
A=[a for a in range(0,360,15) if a not in(300,)];st=2;t=Tehon();ycut=int((Y1-1168)/R_)
REF=[]
for a in A:
    m,l,q,ka=t.e(a);h=np.isin(l,(1,2,3,4,7))&m;h[ycut:]=0;l2=l.copy();fl=np.zeros_like(h)
    k=cv2.connectedComponentsWithStats(cv2.morphologyEx(h.astype('u1'),cv2.MORPH_CLOSE,np.ones((3,3))),connectivity=8);j=1+np.argmax(k[2][1:,4]);h=(k[1]==j)
    # 花・リボンの 穴をうめる
    c,_=cv2.findContours(h.astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);
    f=np.zeros_like(l);f[m]=1;f[h]=np.where(np.isin(l[h],(1,3,7)),2,3)       # 0外 1髪や顔 2帽子の表 3帽子のうら
    z=np.isin(l,(5,6))&m&~h;kk=cv2.connectedComponentsWithStats(z.astype('u1'));
    for i in range(1,kk[0]):
        if kk[2][i,1]+kk[2][i,3]<int((Y1-1430)/R_) and kk[2][i,4]<1200:f[kk[1]==i]=2       # 花(帽子の上)
    f[ycut:]=9;REF.append((f[::st,::st],ka))
NE=16;az=np.arange(NE)*360/NE
OBI=np.array([43.,1445,-52,145,112,-25.2,55.6])      # 帯: 実測の緑の点から(手本の立体の座標)
def hodoku(p):
    p=p.copy();p[:7]=OBI+np.clip(p[:7]-OBI,-6,6);d={};d['BC']=p[:3];d['rb']=p[3:5];d['kt']=p[5:7]/100;d['er']=p[7:7+NE];d['ey']=p[7+NE:7+2*NE];d['sg']=p[7+2*NE:11+2*NE];q=p[11+2*NE:];d['C']=q[:21].reshape(7,3);d['R']=q[21:28];return d
def ami(p,NA=48,NU=7,NT=26,KA=18):
    d=hodoku(p);a=np.arange(NA)*2*np.pi/NA;per=lambda v:CubicSpline(np.r_[az,360],np.r_[v,v[:1]],bc_type='periodic')(np.degrees(a));er,ey=per(d['er']),per(d['ey']);s,c=np.sin(a),np.cos(a);bx,bz_=s*d['rb'][0],c*d['rb'][1];B=np.stack([d['BC'][0]+bx,d['BC'][1]+d['kt'][0]*bx+d['kt'][1]*bz_,d['BC'][2]+bz_],1);E=np.stack([d['BC'][0]+s*er,ey,d['BC'][2]+c*er],1);u=np.linspace(0,1,NU)[:,None,None];sg=(d['sg'][0]+d['sg'][1]*s+d['sg'][2]*c+d['sg'][3]*np.cos(2*a))[None,:,None];P=B[None]*(1-u)+E[None]*u-np.array((0,1.,0))*sg*np.sin(np.pi*u)
    F=[];g=lambda o,R,K:np.concatenate([np.stack([o+i*K+np.arange(K),o+i*K+(np.arange(K)+1)%K,o+(i+1)*K+np.arange(K)],1) if h==0 else np.stack([o+i*K+(np.arange(K)+1)%K,o+(i+1)*K+(np.arange(K)+1)%K,o+(i+1)*K+np.arange(K)],1) for i in range(R-1) for h in(0,1)])
    F1=g(0,NU,NA);tt=np.linspace(0,1,8);CL=np.r_[[d['BC']],d['C']];RD=np.r_[1.,d['R']/100];T=np.linspace(0,1,NT);C=CubicSpline(tt,CL)(T);r=PchipInterpolator(tt,RD)(T);nb=np.array((-d['kt'][0],1,-d['kt'][1]));nb/=np.linalg.norm(nb);Tn=np.gradient(C,axis=0);Tn/=np.linalg.norm(Tn,axis=1,keepdims=True)+1e-9;w=(1-np.clip(T/.25,0,1)**2*(3-2*np.clip(T/.25,0,1)))[:,None];Tn=Tn*(1-w)+nb*w;Tn/=np.linalg.norm(Tn,axis=1,keepdims=True);x=np.array((1.,0,0));b=np.arange(KA)*2*np.pi/KA;Q=[]
    for i in range(NT):x=x-Tn[i]*np.dot(x,Tn[i]);x/=np.linalg.norm(x);y=np.cross(x,Tn[i]);rx,rz=(d['rb'][0]*r[i],(d['rb'][1]*(1-min(1,T[i]*3))+d['rb'][0]*min(1,T[i]*3))*r[i]);Q.append(C[i]+x*np.sin(b)[:,None]*rx-(-1)*(-y)*0+np.cross(x,Tn[i])*np.cos(b)[:,None]*rz)
    Q=np.array(Q).reshape(-1,3);V=np.r_[P.reshape(-1,3),Q];return V,F1,g(NU*NA,NT,KA)
W2,H2=(WW+1)//st,(HH+1)//st;RS=R_*st
def loss(p,ret=False):
    V,F1,F2=ami(p);L=0;out=[]
    N=np.cross(V[F1[:,1]]-V[F1[:,0]],V[F1[:,2]]-V[F1[:,0]])      # つばの 上むき/下むき
    for f,ka in REF:
        r=np.radians(ka);Q=np.stack([(V[:,0]*np.cos(r)-V[:,2]*np.sin(r)-X0)/RS-.5,(Y1-V[:,1])/RS-.5,V[:,0]*np.sin(r)+V[:,2]*np.cos(r)],1);fz=N[:,0]*np.sin(r)+N[:,2]*np.cos(r);up=np.where(N[:,1]>0,1,-1);lab=np.where(fz*up>0,2,3).astype('u1');D=np.full((H2,W2),-1e9);O=np.zeros((H2,W2),'u1');T=np.full((H2,W2),-1);ras(Q,np.r_[F1,F2].astype('i8'),np.r_[lab,np.full(len(F2),2,'u1')],W2,H2,D,O,T);k=f!=9;f_=np.where(f==9,1,f);c=((O==0)&(f_>=2)).sum()+((O>0)&(f_==0)&k).sum()+.8*((O==2)&(f_==1)).sum()+.6*((O>0)&(f_>=2)&(f_!=O)&k).sum();L+=c/max(1,(f_>=2).sum());out.append(O)
    d=hodoku(p);d2=lambda v:np.roll(v,1)-2*v+np.roll(v,-1);g=.000006*((d2(d['er'])**2).mean()+(d2(d['ey'])**2).mean())+.000004*(np.diff(np.r_[[d['BC']],d['C']],2,axis=0)**2).mean()+.000006*(np.diff(d['R'],2)**2).mean()
    r=L/len(REF)+g;return (r,out) if ret else r
def hajime():
    FU=np.array([(0,0,1.430,.236),(30,.140,1.378,.215),(50,.245,1.334,.180),(75,.355,1.296,.105),(92,.408,1.284,.022),(110,.395,1.258,-.080),(130,.325,1.225,-.175),(152,.190,1.202,-.245),(180,0,1.200,-.268),(207,-.145,1.250,-.240),(232,-.255,1.338,-.165),(255,-.318,1.440,-.075),(275,-.336,1.512,.010),(298,-.300,1.552,.100),(322,-.205,1.545,.182),(342,-.100,1.492,.228)])*np.array((1,1000,1000,1000));BC=np.array((6,1452,-12.));an=np.degrees(np.arctan2(FU[:,1]-BC[0],FU[:,3]-BC[2]))%360;r=np.hypot(FU[:,1]-BC[0],FU[:,3]-BC[2]);o=np.argsort(an);f=lambda v:np.interp(az,np.r_[an[o]-360,an[o],an[o]+360],np.tile(v[o],3))
    C=np.array([(8,1500,-18),(20,1530,-34),(70,1545,-80),(130,1545,-140),(190,1550,-200),(255,1530,-270),(300,1462,-322.)]);return np.r_[BC,148,146,-33,40,f(r),f(FU[:,2]),20,0,0,0,C.ravel(),92,70,44,32,26,15,3]
def L1(x):return loss(x)
if __name__=='__main__':
    p=hajime() if not os.path.exists('bousi_hyo.npy') or 'new' in sys.argv else np.load('bousi_hyo.npy');print('はじめ %.4f'%loss(p));n=int(sys.argv[1]);s=np.r_[[6]*3,[6]*2,[4]*2,[12]*NE,[12]*NE,[8]*4,[14]*21,[6]*7]
    es=cma.CMAEvolutionStrategy(np.zeros(len(p)),float(sys.argv[2]),dict(maxfevals=n,verbose=-9,popsize=26,CMA_diagonal=0))
    import time;t0=time.time();it=0;from multiprocessing import Pool;pool=Pool(2)
    while not es.stop() and time.time()-t0<float(sys.argv[3]):
        X=es.ask();es.tell(X,list(pool.map(L1,[p+x*s for x in X])));it=it+1
        if it%40==0:np.save('bousi_hyo.npy',p+es.result.xbest*s);print(it,round(es.result.fbest,4),int(time.time()-t0),flush=True)
    p=p+es.result.xbest*s;np.save('bousi_hyo.npy',p);print('おわり %.4f'%loss(p),es.result.evaluations,time.time()-t0)
