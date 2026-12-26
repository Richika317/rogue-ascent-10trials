# カメラ3台 + 目印の点 + 床の軸 + 輪郭 をまとめて解く。カメラは傾き(ロール)なし
import numpy as np, json, sys
import cam
from cam import proj, P, MIR
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
nm=list(P); n=len(nm); NC=6*3+3+6+2   # yaw pitch dist tx ty tz ×3, f, PP, 原点(y,z)
# 直線: (点,向き)
def ln(a,b): a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); return a,np.array([-d[1],d[0]])
LQ=None
AX=dict(F=dict(y=ln((649,0),(649,1700)),x=ln((0,1714.2),(1331,1713.8)),O=(649,1714)),S=dict(y=ln((1004,0),(1004,1700)),x=ln((1117,2291.68-.5068*1117),(1403,2291.68-.5068*1403)),z=ln((0,1718.5),(1004,1782.9)),O=(1004,1782.9)),Q=dict(y=ln((450.5,0),(396.9,1724)),z=ln((0,1473.1),(524,1726.0)),O=(398.7,1665.6)))
def setQ(p): AX['Q']['x']=ln((620,np.polyval(p,620)),(1178,np.polyval(p,1178)))
OBS=[]   # (点番号, カメラ, 鏡, x, y)
for i,k in enumerate(nm):
    F,S,Q,Qf=P[k]
    if F: OBS.append((i,0,1,649.5+F[0],F[1]))
    if S: OBS.append((i,1,1,*S))
    if Q: OBS.append((i,2,-1,*Q))
    if Qf: OBS.append((i,2,1,*Qf))
OI=np.array([o[0] for o in OBS]); OC=np.array([o[1] for o in OBS]); OM=np.array([o[2] for o in OBS]); OXY=np.array([o[3:] for o in OBS],float)
cen=np.array([1. if (P[k][0] and P[k][0][0]==0) else 0. for k in nm])
SC=np.array([10,10,.05,1,1,1])
def split(v): c=v[:18].reshape(3,6)/SC; return c,v[18:21]*1000,v[21:27].reshape(3,2)*100,v[27:29],v[NC:].reshape(-1,3)
def res(v,cont=None,cw=0,full=False,wpp=(3.,1.)):
    c,f,PP,O,X=split(v); Y=X.copy(); Y[:,0]*=1-cen; r=np.zeros((len(OBS),2))
    for q in range(3): s=OC==q; r[s]=proj(np.r_[c[q],0.],f[q],PP[q],Y[OI[s]]*np.stack([OM[s],np.ones(s.sum()),np.ones(s.sum())],1))-OXY[s]
    if full: return r
    A=[]; o=np.array([0,O[0],O[1]]); L=8.
    for q,nme in enumerate('FSQ'):
        a=AX[nme]; g=lambda p: proj(np.r_[c[q],0.],f[q],PP[q],p); A.append((g(o)-a['O'])/2); 
        for k,d in (('x',(L,0,0)),('x',(-L,0,0)),('y',(0,L*3,0)),('y',(0,L*5,0)),('z',(0,0,L)),('z',(0,0,-L))):
            if k in a: A.append([((g(o+np.array(d))-a[k][0])@a[k][1])/2])
    R=[r.ravel()/3,np.concatenate(A)]
    if cont:
        for q,nme in enumerate('FSQ'): a,p,m=cont[nme]; R.append(((proj(np.r_[c[q],0.],f[q],PP[q],a)-p)*m).sum(1)*cw/3)
    d=(PP-np.array([[649.5,862],[702,862],[590,862]]))/100; R+=[(f/1000-WF[1])*WF[0],d[:,1]*wpp[0],d[1:,0]*wpp[1],[d[0,0]*50,c[0][0]*200,c[0][3],c[0][5]]]
    if cont: R.append((v[NC:]-V0[NC:])*.02)
    return np.concatenate(R)
def spar(m,k3):
    J=lil_matrix((m,len(V0)),dtype=int); J[:,:NC]=1
    for k,i in enumerate(OI): J[2*k:2*k+2,NC+3*i:NC+3*i+3]=1
    if k3:
        for q in range(3*n): J[m-3*n+q,NC+q]=1
    return J
V0=None;WF=(.05,3.)
def run(v,cont=None,cw=0,nf=200):
    global V0; V0=v.copy(); m=len(res(v,cont,cw)); s=least_squares(res,v,args=(cont,cw),jac_sparsity=spar(m,cont is not None),loss='soft_l1',x_scale='jac',tr_solver='lsmr',max_nfev=nf); return s.x
def init():
    v=np.zeros(NC+3*n); f=3.; c=np.array([[0,.02,1.],[1.85,.05,1.],[-.8,-.1,1.]]); 
    D=f*1000/16; cc=np.zeros((3,6)); cc[:,0]=c[:,0];cc[:,1]=c[:,1];cc[:,2]=D; v[:18]=(cc*SC).ravel(); v[18:21]=f; v[21:27]=np.array([[6.495,8.62],[7.02,8.62],[5.9,8.62]]).ravel(); v[27:29]=(-53,-5)
    for i,k in enumerate(nm):
        F=P[k][0] or (480,900); v[NC+3*i:NC+3*i+3]=(F[0]/16,(862-F[1])/16,max(0,14-(F[0]/160)**2*1.4))
    return v
def report(v):
    c,f,PP,O,X=split(v); r=res(v,full=True); print('f',f.round(),'向き',np.degrees(c[:,0]).round(1),'仰角',np.degrees(c[:,1]).round(1),'距離',c[:,2].round(0),'PP',PP.round(0).tolist(),'原点',O.round(1),'平均ずれ',round(np.abs(r).mean(),2),'最大',round(np.abs(r).max(),1)); return r
def save(v,fn='cam.json'):
    c,f,PP,O,X=split(v); Y=X.copy(); Y[:,0]*=1-cen; json.dump(dict(f=f.tolist(),PP=PP.tolist(),C=[[*map(float,q),0.] for q in c],O=O.tolist(),X={k:x.tolist() for k,x in zip(nm,Y)}),open(fn,'w'))
if __name__=='__main__':
    import cv2; a=cv2.imread('atama2.png').astype(int); B,G,R=a[...,0],a[...,1],a[...,2]; y,x=np.where((R-G>38)&(R-B>38)&(R<190)&(R>85)); k=((x>620)&(y>1400)|(x<370)&(y>1660)); setQ(np.polyfit(x[k],y[k],1))
    v=run(init()); r=report(v); np.save('v.npy',v); save(v)
    for (i,q,m,*_),e in zip(OBS,r):
        if np.abs(e).max()>7: print(nm[i],'FSQ'[q],m,e.round(1),end=' | ')
