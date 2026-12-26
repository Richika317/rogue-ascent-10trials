# 頭の表面: まん中から外へ向かう長さ r(向き) を, 3方向の輪郭と目印の点に合うように解く
import numpy as np, json, cv2, sys
from scipy.sparse import lil_matrix, csr_matrix, vstack
from scipy.sparse.linalg import lsqr, spsolve
from cam import proj, PP, P, MIR
D=json.load(open('cam.json')); f=D['f']; C=D['C']; PP=D['PP']; LX={k:np.array(v) for k,v in D['X'].items()}
CEN=np.array([0,3.2,.0]); NT,NP=150,121            # 上下の刻み, 左右の刻み(0=前 → pi=後ろ)
th=np.linspace(0.0,np.pi,NT); ph=np.pi*(np.linspace(0,1,NP)**1.25)
TH,PH=np.meshgrid(th,ph,indexing='ij'); DIR=np.stack([np.sin(TH)*np.sin(PH),np.cos(TH),np.sin(TH)*np.cos(PH)],-1).reshape(-1,3); n=len(DIR); ix=np.arange(n).reshape(NT,NP)
views={'F':(0,PP[0][0]),'S':(1,PP[1][0]),'Q':(2,PP[2][0])}
def pj(v,X): i,px=views[v]; return proj(C[i],f[i],(px,PP[i][1]),X)
# 輪郭: 耳と首は別に作るので外す
R={v:np.load(f'rin_{v}.npy').astype(float) for v in 'FSQ'}
def keep(v,p):
    x,y=p[:,0],p[:,1]
    if v=='F': o=abs(x-650); return ((y<735)|((y>1035)&(o>185)&(y<1420)))&~((y<30)&(o<45))
    if v=='S': return ((x<640)&(y<1330)&~((y>870)&(y<950)&(x>215)))|((x<645)&(y>1330)&(y<1420))|((y<1100)&(x>640))
    return ((y<735)&(x<1110)|((x>1000)&(y<800)|((y>1120)&(x>770)&(y<1440)))|((x>640)&(y>1385)&(y<1450)))&~((x>1020)&(y>780)&(y<1000))
CT={}
for v in 'FSQ':
    c=R[v]; c=c[keep(v,c)]; K=np.load(f'rin_{v}.npy').astype(float); from scipy.ndimage import gaussian_filter1d as G
    s=np.stack([G(K[:,i],8,mode='wrap') for i in (0,1)],1); t=np.gradient(s,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; area=0.5*np.sum(K[:,0]*np.roll(K[:,1],-1)-np.roll(K[:,0],-1)*K[:,1]); nr=np.stack([t[:,1],-t[:,0]],1)*(1 if area>0 else -1); kk=keep(v,K); CT[v]=(s[kk][::4],nr[kk][::4])
def pos(r): return CEN+DIR*r[:,None]
def loc(p):      # 点 → 向きの格子の4点と重み, 長さ
    d=np.array(p)-CEN; d[0]=abs(d[0]); L=np.linalg.norm(d); d/=L; t=np.arccos(d[1]); q=np.arctan2(d[0],d[2]); i=min(NT-2,int(np.searchsorted(th,t)-1)); j=min(NP-2,max(0,int(np.searchsorted(ph,q)-1))); a=(t-th[i])/(th[i+1]-th[i]); b=(q-ph[j])/(ph[j+1]-ph[j]); return [(ix[i,j],(1-a)*(1-b)),(ix[i+1,j],a*(1-b)),(ix[i,j+1],(1-a)*b),(ix[i+1,j+1],a*b)],L
# なめらかさ
def smooth(w):
    rows=[];cols=[];val=[];k=0
    for i in range(NT):
        for j in range(NP):
            if 0<i<NT-1: 
                s=w[i,j]
                for a,b in ((ix[i-1,j],1),(ix[i,j],-2),(ix[i+1,j],1)): rows.append(k);cols.append(a);val.append(b*s*6)
                k+=1
            jl=1 if j==0 else j-1; jr=NP-2 if j==NP-1 else j+1; s=w[i,j]*(1+3*(np.sin(th[i])<.25))
            a1,a2=(ph[jr]-ph[j] if j<NP-1 else ph[j]-ph[jr]),(ph[j]-ph[jl] if j>0 else ph[jl]-ph[j]); W1,W2=2/(a1*(a1+a2)),2/(a2*(a1+a2)); h=(np.pi/NP)**2
            for a,b in ((ix[i,jl],W2*h),(ix[i,j],-(W1+W2)*h),(ix[i,jr],W1*h)): rows.append(k);cols.append(a);val.append(b*s*4)
            k+=1
    for i in (0,NT-1):
        for j in range(NP-1): rows+=[k,k];cols+=[ix[i,j],ix[i,j+1]];val+=[5,-5];k+=1
    return csr_matrix((val,(rows,cols)),(k,n))
_n=LX['cnL6']-CEN; _t=np.arccos(_n[1]/np.linalg.norm(_n)); w=np.ones((NT,NP))*1.7
_fc=np.exp(-((TH-_t+.05)/.75)**4-(PH/1.05)**4); w*=1-.45*_fc; w*=1-.72*np.exp(-((TH-_t+.12)/.24)**4-(PH/.20)**4)
_c=np.array(json.load(open('ten3d.json'))['chin'])-CEN; _tc=np.arccos(_c[1]/np.linalg.norm(_c)); w*=1-.6*np.exp(-((TH-_tc)/.14)**4-(PH/.5)**4)
LS=smooth(w); r=np.full(n,13.)
LM=[k for k in P if k!='e8E']
T3=json.load(open('ten3d.json')); EX=[(T3[k],2.) for k in T3 if k[:3]=='jaw' or k in ('e9E','e9b','e9c','k1','k2','k3','k4','k5','k6','k7','o1','o2','o3','o4','o5','o6','o7','o8','d2','d3','pupil','irL','irR','whL','botM','chin')]
def solve(it=30,verbose=True,extra=None):
    extra=EX if extra is None else extra
    global r
    for q in range(it):
        rows=[];cols=[];val=[];rhs=[];k=0; X=pos(r); XM=X*MIR
        for nme in LM:
            W=2.; L,Ln=loc(LX[nme]*np.array([0 if (P[nme][0] and P[nme][0][0]==0) else 1,1,1])); 
            for a,b in L: rows.append(k);cols.append(a);val.append(b*W)
            rhs.append(Ln*W);k+=1
        for p,W in extra:
            L,Ln=loc(p)
            for a,b in L: rows.append(k);cols.append(a);val.append(b*W)
            rhs.append(Ln*W);k+=1
        err={}
        for v in 'FSQ':
            A=np.r_[X,XM]; pa=pj(v,A); eps=.02; pb=pj(v,np.r_[pos(r+eps),pos(r+eps)*MIR]); J=(pb-pa)/eps; c,nr=CT[v]; e=[]
            for p,m in zip(c,nr):
                dd=pa-p; t=dd@np.array([-m[1],m[0]]); o=dd@m; near=np.where((abs(t)<12)&(o>-140))[0]
                if not len(near): continue
                a=near[o[near].argmax()]; g=J[a]@m; e.append(o[a])
                if abs(g)<4: continue
                W=1.1; rows.append(k);cols.append(a%n);val.append(W); rhs.append(W*(r[a%n]+np.clip(-o[a]/g,-1.2,1.2))); k+=1
            err[v]=np.array(e)
        M=vstack([LS*1.0,csr_matrix((val,(rows,cols)),(k,n))]).tocsr(); b=np.r_[np.zeros(LS.shape[0]),rhs]; r=.35*r+.65*spsolve((M.T@M).tocsc(),M.T@b)
        if verbose and q%10==9: print(q+1,{v:(round(abs(e).mean(),1),round(abs(e).max(),1)) for v,e in err.items()},'目印',round(np.mean([abs(sum(b*r[a] for a,b in loc(LX[k])[0])-loc(LX[k])[1]) for k in LM]),2))
def mesh(r):
    X=pos(r); F=[]
    for i in range(NT-1):
        for j in range(NP-1): a,b,c,d=ix[i,j],ix[i+1,j],ix[i+1,j+1],ix[i,j+1]; F.append((a,b,c,d))
    F=np.array(F); return X,F
if __name__=='__main__':
    solve(60); np.save('r.npy',r); from miru import *; X,F=mesh(r); X,F=full(X,F); sheet(X,F,'/tmp/kao3.png',s=.4)
