# はかり: モデルを 計算で何十方向からも描いて、手本の動画と重ねて 数字と絵を出す(画面を使わないので速い)
#  python3 hakari.py モデル.glb 出力.png [角度,..]   環境 U=腕の角度(初めは 0本の指を合わせた値)  数字: 影絵の重なり / 線のずれmm / 部品の色の重なり
import sys,os,numpy as np,cv2,json
ASI=float(os.environ.get("ASI","3.2"))
from numba import njit,prange
sys.path.insert(0,'/home/claude')
R_=3.0;X0,X1,Y0,Y1=-690,690,-24,1668;WW=int((X1-X0)/R_);HH=int((Y1-Y0)/R_);M=1.746
NA=('外','茶','紺','緑','白布','髪','肌','金');CO=np.array([(255,255,255),(60,70,120),(110,60,40),(60,150,70),(235,215,200),(190,190,225),(150,190,250),(60,170,230)],'u1')
@njit(cache=True)
def ras(P,F,L,W,H,D,O,T):
    for k in range(F.shape[0]):
        a,b,c=F[k];x0,y0,z0=P[a];x1,y1,z1=P[b];x2,y2,z2=P[c];d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-9:continue
        for y in range(max(0,int(np.floor(min(y0,y1,y2)))),min(H-1,int(np.ceil(max(y0,y1,y2))))+1):
            for x in range(max(0,int(np.floor(min(x0,x1,x2)))),min(W-1,int(np.ceil(max(x0,x1,x2))))+1):
                u=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d;v=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d
                if u<-1e-6 or v<-1e-6 or u+v>1.000001:continue
                z=z0+u*(z1-z0)+v*(z2-z0)
                if z>D[y,x]:D[y,x]=z;O[y,x]=L[k];T[y,x]=k
def iro(c):      # sRGB 0..255 → 部品
    r,g,b=[c[...,i].astype(int) for i in range(3)];mx=np.maximum(np.maximum(r,g),b);mn=np.minimum(np.minimum(r,g),b);s=(mx-mn)/np.maximum(mx,1);o=np.full(r.shape,5,'u1');o[b>r+1]=4;o[(r-b>26)&(mx>205)]=6;o[(mx<205)&(r>b+22)&(r>g+16)]=1;o[(mx<112)&(r>=b-4)]=1;o[(mx<128)&(b>r+3)]=2;o[(g>r+6)&(g>b+3)&(s>.2)]=3;o[(r>g+22)&(g>b+28)&(mx>140)&(s>.33)]=7;return o
class Tehon:
    def __init__(s):
        h=np.load('/home/claude/hull_elfin.npz');s.K=h['K'];s.dx=h['dx'];s.y1=h['y1'];s.F=np.load('/home/claude/mask_elfin.npz')['F'] if os.path.exists('/home/claude/mask_elfin.npz') else np.load('/tmp/yy/mask.npz')['F'];s.c={}
    def i(s,a):return int(np.argmin(np.abs((s.K-a+180)%360-180)))
    def e(s,a):      # 影絵, 部品, 色
        if a in s.c:return s.c[a]
        i=s.i(a);x=cv2.imread('/tmp/kf_elfin/%03d.png'%(i+1))[...,::-1];A=np.float32([[R_/M,0,360+s.dx[i]+X0/M],[0,-R_/M,s.y1[i]-(Y1/M) if 0 else s.y1[i]-Y1/M]]);A[1,1]=R_/M;q=cv2.warpAffine(x,A,(WW,HH),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP,borderValue=(255,255,255));m=cv2.warpAffine(s.F[i],A,(WW,HH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP);l=iro(q)*(m>0);s.c[a]=(m>0,l,q,s.K[i]);return s.c[a]
class Model:
    def __init__(s,f,ude=None,ofs=(0,0,0)):
        from nui import Nui
        n=Nui(f);Ps=[];Fs=[];Ls=[];Cs=[];o=0;ib=np.array(n.g.arr(n.g.j['skins'][0]['inverseBindMatrices'])[0]).reshape(-1,4,4).transpose(0,2,1);B={k:np.linalg.inv(ib[i])[:3,3] for i,k in enumerate(n.nm)};ude=ude if ude is not None else (62,62);s.part=[]
        for t in n.T:
            if t['mat']=='line':continue
            P=t['a']['POSITION'].astype(float)*1000;J=t['a']['JOINTS_0'];W=t['a']['WEIGHTS_0'].astype(float);W/=np.maximum(W.sum(1,keepdims=True),1e-9)
            for sd,sg,u in(('L',1,ude[0]),('R',-1,ude[1])):
                ids=[k for k,b in enumerate(n.nm) if b in('arm'+sd,'fore'+sd,'hand'+sd,'palm'+sd,'weapon'+sd) or b.startswith('fg'+sd)];w=(W*np.isin(J,ids)).sum(1);c=B['arm'+sd]*1000;r=np.radians(sg*u);d=P-c;Q=P.copy();Q[:,0]=c[0]+d[:,0]*np.cos(r)-d[:,1]*np.sin(r);Q[:,1]=c[1]+d[:,0]*np.sin(r)+d[:,1]*np.cos(r);P=P*(1-w[:,None])+Q*w[:,None]
            for sd in 'LR':
                ids=[k for k,b in enumerate(n.nm) if b in('leg'+sd,'shin'+sd,'foot'+sd)];w=(W*np.isin(J,ids)).sum(1);c=B['leg'+sd]*1000;r=np.radians(ASI);d=P-c;Q=P.copy();Q[:,1]=c[1]+d[:,1]*np.cos(r)-d[:,2]*np.sin(r);Q[:,2]=c[2]+d[:,1]*np.sin(r)+d[:,2]*np.cos(r);P=P*(1-w[:,None])+Q*w[:,None]
            k=t['keep'][t['I']].all(1);I=t['I'][k];C=t['a']['COLOR_0'][:,:3].astype(float)/255 if 'COLOR_0' in t['a'] else np.ones((len(P),3))*.8;C=(np.where(C<.0031,C*12.92,1.055*C**(1/2.4)-.055)*255).clip(0,255)
            fc=C[I].mean(1);l=np.full(len(I),5) if t['mat']=='hairw' else np.full(len(I),6) if t['mat'] in('skin','face') else iro(fc[:,None])[:,0];l=np.where((t['mat'] not in('hairw','skin','face'))&((l==5)|(l==6)),4,l);Ps.append(P);Fs.append(I+o);Ls.append(l);Cs.append(fc);s.part+=[(t['mn'],t['mat'])]*len(I);o+=len(P)
        s.P=np.concatenate(Ps)+np.array(ofs);s.F=np.concatenate(Fs).astype('i8');s.L=np.concatenate(Ls).astype('u1');s.C=np.concatenate(Cs)
    def e(s,a):
        r=np.radians(a);P=s.P;Q=np.stack([(P[:,0]*np.cos(r)-P[:,2]*np.sin(r)-X0)/R_-.5,(Y1-P[:,1])/R_-.5,P[:,0]*np.sin(r)+P[:,2]*np.cos(r)],1);D=np.full((HH,WW),-1e9);O=np.zeros((HH,WW),'u1');T=np.full((HH,WW),-1);ras(Q,s.F,s.L,WW,HH,D,O,T);return O>0,O,T,D
ASI=float(os.environ.get('ASI','3.2'))
iou=lambda a,b:(a&b).sum()/max(1,(a|b).sum())
def kuraberu(m,t,A,ys=None):
    S=[]
    for a in A:
        ma,la,q,ka=t.e(a);mb,lb,T,D=m.e(ka)
        if ys:Y=np.zeros_like(ma);Y[int((Y1-ys[1])/R_):int((Y1-ys[0])/R_)]=1;ma=ma&Y;mb=mb&Y;la=la*Y;lb=lb*Y
        ca,cb=[cv2.morphologyEx(x.astype('u1'),cv2.MORPH_GRADIENT,np.ones((3,3))) for x in(ma,mb)];er=np.r_[cv2.distanceTransform(1-ca,cv2.DIST_L2,5)[cb>0],cv2.distanceTransform(1-cb,cv2.DIST_L2,5)[ca>0]]*R_
        S.append(dict(a=a,iou=iou(ma,mb),mm=er.mean(),e95=np.percentile(er,95),lab=((la==lb)&(ma|mb)).sum()/max(1,(ma|mb).sum()),p=[iou(la==k,lb==k) for k in range(1,7)]))
    return S
def hyo(S):
    print('角度  影絵  線mm /95%  部品 | '+' '.join(NA[1:7]))
    for s in S:print('%4d  %.3f %5.1f/%5.1f  %.3f | '%(s['a'],s['iou'],s['mm'],s['e95'],s['lab'])+' '.join('%.2f'%x for x in s['p']))
    print('平均  %.3f %5.1f        %.3f | '%tuple(np.mean([s[k] for s in S]) for k in('iou','mm','lab'))+' '.join('%.2f'%x for x in np.mean([s['p'] for s in S],0)))
def e_kasane(m,t,A,out,W=300):      # 手本 / 手本の部品 / モデルの部品 / 重ね
    O=[]
    for a in A:
        ma,la,q,ka=t.e(a);mb,lb,T,D=m.e(ka);g=cv2.cvtColor(q,cv2.COLOR_RGB2GRAY)[...,None]*.35+165;so=np.repeat(g,3,2).clip(0,255);so[~(ma|mb)]=255;so[ma&~mb]=(235,120,40);so[mb&~ma]=(60,60,235);cg=lambda l:cv2.morphologyEx(l,cv2.MORPH_GRADIENT,np.ones((2,2)))>0
        so[cg(lb)&mb]=(40,40,220);so[cg(la)&ma]=(220,90,20);O.append(np.concatenate([q[...,::-1],CO[la],CO[lb],so.astype('u1')],0))
    O=np.concatenate(O,1);k=W*len(A)/O.shape[1];cv2.imwrite(out,cv2.resize(O,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
A24=[a for a in range(0,360,15) if a!=300]
if __name__=='__main__':
    t=Tehon();u=os.environ.get('U','62,62');m=Model(sys.argv[1],tuple(map(float,u.split(','))),tuple(map(float,os.environ.get('OF','0,0,0').split(','))));A=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else A24;hyo(kuraberu(m,t,A));e_kasane(m,t,A if len(A)<9 else [0,45,90,135,180,225,270,315],sys.argv[2])
