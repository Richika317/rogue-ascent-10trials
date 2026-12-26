# 表面とカメラを交互に直して, 目印と輪郭の両方に合わせる
import numpy as np, json, sys
import cam, kao3d as K
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
nm=cam.nm; X=np.array([K.LX[k] for k in nm]); n=len(nm)
def pack(): return np.r_[K.f/1000, np.array([[c[0]*10,c[1]*10,c[2]/20,c[3],c[4],c[5],c[6]*10] for c in K.C]).ravel(), (np.array(K.PP)/100).ravel(), X.ravel()]
def unp(v):
    f=v[0]*1000; C=[[c[0]/10,c[1]/10,c[2]*20,c[3],c[4],c[5],c[6]/10] for c in v[1:22].reshape(3,7)]; PP=(v[22:28]*100).reshape(3,2); return f,C,PP,v[28:].reshape(-1,3)
def step(contW):
    global X
    pts={}; A=np.r_[K.pos(K.r),K.pos(K.r)*K.MIR]
    for v in 'FSQ':
        pa=K.pj(v,A); c,nr=K.CT[v]; I=[];q=[];m_=[]
        for p,m in zip(c,nr):
            dd=pa-p; t=dd@np.array([-m[1],m[0]]); o=dd@m; near=np.where((abs(t)<9)&(o>-140))[0]
            if len(near): a=near[o[near].argmax()]; I.append(a);q.append(p);m_.append(m)
        pts[v]=(A[I],np.array(q),np.array(m_))
    v0=pack(); v00=v0.copy()
    def res(v):
        f,C,PP,X=unp(v); R=[]; 
        def P_(i,px,Y): return cam.proj(C[i],f,(px,PP[i][1]),Y)
        px={0:650.,1:PP[1][0],2:PP[2][0]}
        for view,i,s in (('F',0,1),('S',1,1),('Q',2,-1),('Qf',2,1)):
            j=dict(F=0,S=1,Q=2,Qf=3)[view]; sel=[q for q in range(n) if cam.P[nm[q]][j]]; Y=X[sel]*np.array([s,1,1]); 
            z=[q for q,s_ in enumerate(sel) if cam.P[nm[s_]][0] and cam.P[nm[s_]][0][0]==0]; Y[z,0]=0
            tgt=np.array([((650+cam.P[nm[q]][0][0],cam.P[nm[q]][0][1]) if j==0 else cam.P[nm[q]][j]) for q in sel],float); d=P_(i,px[i],Y)-tgt; R.append(np.clip(d,-1e4,1e4).ravel()/3)
        for view,i in (('F',0),('S',1),('Q',2)):
            a,p,m=pts[view]; R.append(((P_(i,px[i],a)-p)*m).sum(1)*contW/3)
        dv=v[:28]-v00[:28]; PPd=(PP-np.array([[664,862],[702,862],[590,862]]))/100
        return np.concatenate(R+[PPd[:,1]*2.,PPd[1:,0]*2.,[(f-4000)/1500],dv*.05,(v[28:]-v00[28:])*.02,np.array([C[0][3],C[0][5]])*1.])
    m=len(res(v0)); J=lil_matrix((m,len(v0)),dtype=int); J[:,:28]=1; k=0
    for j in range(4):
        for q in range(n):
            if cam.P[nm[q]][j]: J[k:k+2,28+3*q:31+3*q]=1; k+=2
    k=m-2-(len(v0)-28)-28-1-2-3+0
    for q in range(len(v0)-28): J[m-2-(len(v0)-28)+q,28+q]=1
    s=least_squares(res,v0,jac_sparsity=J,loss='soft_l1',max_nfev=25,x_scale='jac',tr_solver='lsmr'); f,C,PP,X=unp(s.x); K.f=f; K.C=C; K.PP=PP.tolist(); cam.PP[:]=[tuple(p) for p in PP]; K.views={'F':(0,650.),'S':(1,PP[1][0]),'Q':(2,PP[2][0])}
    K.LX={k:x for k,x in zip(nm,X)}
    R=res(s.x); nl=sum(2 for j in range(4) for q in range(n) if cam.P[nm[q]][j]); print('  目印',round(np.abs(R[:nl]).mean()*3,2),'f',round(f),'仰角',[round(np.degrees(c[1]),1) for c in C],'向き',[round(np.degrees(c[0]),1) for c in C],'傾き',[round(np.degrees(c[6]),1) for c in C],'PP',np.round(PP).tolist())
if __name__=='__main__':
    K.solve(20)
    for q in range(int(sys.argv[1])):
        step(min(1.,.3+.1*q)); K.solve(8,False); K.solve(1,False)
    K.solve(20); np.save('r.npy',K.r); json.dump(dict(f=K.f,PP=K.PP,C=[list(map(float,c)) for c in K.C],X={k:list(map(float,x)) for k,x in K.LX.items()}),open('cam.json','w'))
    import importlib,miru; importlib.reload(miru); Y,F=K.mesh(K.r); Y,F=miru.full(Y,F); miru.sheet(Y,F,'/tmp/kao3.png',s=.4)
