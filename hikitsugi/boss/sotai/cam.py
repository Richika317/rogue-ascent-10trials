# 頭の資料3枚から, カメラと点の立体の位置を計算する。単位: 正面の絵の画素(3倍)。x=顔の横(左右対称), y=上, z=前
import numpy as np, json
from scipy.optimize import least_squares
N=None
P={ # 名前: 正面(中心からの距離,y), 横, ななめ(近い側), ななめ(遠い側)
'A0':((0,415),N,(1000,466),N),'A1':((120,415),N,(912,450),(1062,484)),'A2':((246,420),N,(790,432),(1105,500)),'A3':((346,430),(160,549),(655,425),N),'A4':((443,460),(235,583),(476,437),N),'A5':((500,505),(364,612),(305,461),N),
'B1':((54,525),N,(970,566),(1037,575)),'B2':((171,525),N,(872,550),(1090,585)),'B3':((289,525),(131,632),(745,540),N),'B4':((406,548),(178,662),(570,544),N),'B5':((474,580),(286,698),(396,567),N),'B6':((502,605),(428,717),(249,580),N),
'brow_o':((423,733),N,(517,746),N),'brow_i':((80,750),N,(903,780),N),'slit':((43,857),N,(893,888),N),'lash_o':((407,818),N,(492,835),N),'eye_i':((122,893),N,(793,918),(945,935)),'pupil':((227,893),N,(697,925),N),'lid_b':((225,940),N,(655,975),N),
'nose':((0,1110),(160,1103),(1010,1160),N),'nbase':((0,1147),N,(985,1183),N),'mouth_o':((132,1232),N,(757,1276),N),'chin':((0,1428),(462,1408),N,N),
'seam_e':(N,(434,865),(262,755),N),'seam_l':(N,(483,1095),(313,1025),N),'ear_t':((520,755),(543,872),(130,743),N),'ear_l':(N,(590,1122),(245,1048),N),
'neck_f':((0,1665),(808,1705),N,N)}
from ten import T as _T
for k in list(P):
    if k[0]=='A': del P[k]
for k in ('nose','chin','nbase','seam_l','lash_o','lid_b','pupil','eye_i','slit','brow_i','brow_o','ear_t','ear_l','neck_f','seam_e'): P.pop(k,None)
for k,v in _T.items(): P[k]=((650-v['F'][0],v['F'][1]) if 'F' in v else N,v.get('S'),v.get('Q'),v.get('Qf'))
PP=[(664,862),(702,862),(590,862)]
nm=list(P); n=len(nm)
def rot(yaw,pit): 
    cy,sy,cp,sp=np.cos(yaw),np.sin(yaw),np.cos(pit),np.sin(pit); f=-np.array([sy*cp,sp,cy*cp]); r=np.array([cy,0,-sy]); u=np.cross(r,f); return r,u,f
def proj(c,f,pp,X):
    """c=(yaw,pitch,dist,tx,ty) 目標点まわりの軌道カメラ"""
    yaw,pit,d,tx,ty,tz,ro=(*c,0.)[:7]; r,u,fw=rot(yaw,pit); r,u=r*np.cos(ro)+u*np.sin(ro),u*np.cos(ro)-r*np.sin(ro); T=np.array([tx,ty,tz]); q=X-T; dep=q@fw+d; return np.stack([pp[0]+f*(q@r)/dep,pp[1]-f*(q@u)/dep],-1)
def unpack(v):
    f=v[0]*1000; c0=(0.,v[1],v[2]*1000,0.,v[3]*100,0.); c1=(v[4],v[5],v[6]*1000,v[7]*100,v[8]*100,v[9]*100,v[17]); c2=(v[10],v[11],v[12]*1000,v[13]*100,v[14]*100,v[15]*100,v[18]); PP[0]=(664,862+v[19]*100); PP[1]=(702+v[20]*100,862+v[21]*100); PP[2]=(590+v[22]*100,862+v[23]*100); X=v[24:].reshape(-1,3)*100; return f,(c0,c1,c2),v[16]*100,X
MIR=np.array([-1,1,1])
def res(v,full=False):
    f,C,px,X=unpack(v); R=[]; I=[]
    for i,k in enumerate(nm):
        F,S,Q,Qf=P[k]; x=X[i]*np.array([0 if (F and F[0]==0) else 1,1,1])
        if F: a=proj(C[0],f,(px,PP[0][1]),x); R+=[a[0]-px-F[0],a[1]-F[1]]; I+=[(k,'F')]*2
        if S: a=proj(C[1],f,PP[1],x); R+=[a[0]-S[0],a[1]-S[1]]; I+=[(k,'S')]*2
        if Q: a=proj(C[2],f,PP[2],x*MIR); R+=[a[0]-Q[0],a[1]-Q[1]]; I+=[(k,'Q')]*2
        if Qf: a=proj(C[2],f,PP[2],x); R+=[a[0]-Qf[0],a[1]-Qf[1]]; I+=[(k,'Qf')]*2
    R=np.array(R); return (R,I) if full else np.r_[R,(np.array(v[7:10])*.2),v[13:16]*.2,(v[0]-3)*2.,v[16]-6.5,v[17]*3,v[18]*3,v[19:24]*8.]
def sparsity(v0):
    from scipy.sparse import lil_matrix
    R,I=res(v0,True); m=len(res(v0)); J=lil_matrix((m,len(v0)),dtype=int); J[:,:24]=1
    for k,(nme,_) in enumerate(I): i=nm.index(nme); J[k,24+3*i:27+3*i]=1
    return J
if __name__=='__main__':
    best=None
    for f0 in (3.,):
        X0=np.zeros((n,3)); 
        for i,k in enumerate(nm): F=P[k][0] or (480,900); X0[i]=(F[0]/100,(862-F[1])/100,max(0,5-(F[0]/250)**2*1.2))
        v0=np.r_[f0,0,f0,0, 1.5,0.1,f0,0,0,0, -.7,.25,f0,0,0,0, 6.5,0,0,0,0,0,0,0, X0.ravel()]
        J=sparsity(v0); s=least_squares(res,v0,loss='soft_l1',f_scale=5,max_nfev=300,jac_sparsity=J,x_scale='jac',tr_solver='lsmr'); print(f0,'cost',round(s.cost,1),'f',round(s.x[0]*1000)); 
        if best is None or s.cost<best.cost: best=s
    f,C,px,X=unpack(best.x); R,I=res(best.x,True)
    print('f',f,'PP',np.round(PP,0)); [print(np.round([np.degrees(c[0]),np.degrees(c[1]),*c[2:]],1)) for c in C]
    print('平均ずれ',np.abs(R).mean()); 
    for j in range(0,len(R),2):
        if max(abs(R[j]),abs(R[j+1]))>6: print('ずれ大',I[j],R[j:j+2].round(1))
    for k,x in zip(nm,X): print(k,x.round(0))
    # 単位をそろえる: 正面の絵で 16画素 = 1, 目の高さあたりを原点に
    k=f/16/C[0][2]; O=X[nm.index('B1')].copy(); O[0]=0; O[1]-=6/k; O[2]-=15/k
    X=(X-O)*k; C=[[c[0],c[1],c[2]*k,*((np.array(c[3:6])-O)*k),c[6] if len(c)>6 else 0.] for c in C]; C=[list(map(float,c)) for c in C]
    json.dump(dict(f=f,px=px,PP=[list(map(float,p)) for p in PP],C=C,X={k:x.tolist() for k,x in zip(nm,X)}),open('cam.json','w'))
