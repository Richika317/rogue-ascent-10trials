# 手の返しの表を 作る: 人の範囲 + 手首66度まで(逆手に見えない) + 切る時は刃がまっすぐ(±30度) + ゆっくり返す
import sys,json,numpy as np
from kaeshi import *
J,ix,RI=load(sys.argv[1] if len(sys.argv)>1 else '/tmp/yy/kr.json');Jt=load(sys.argv[2] if len(sys.argv)>2 else '/tmp/yy/kt.json')[0]
W=[('連続攻撃',['k2','k3','k4']),('スキルA',['k2h','k3h']),('空中攻撃',['k2','k4h','idle']),('大技',['imC'])]
PD=PH/D
for k,ns in W:
    F=J['D'][k];Ft=Jt['D'][k];I=[i for i,f in enumerate(F) if f[0] in ns and f[6]!=-1 or (f[0] in ns and f[0]=='idle' and i<90)]
    # 同じ姿勢で止まっているコマは 1つに
    I=[i for n,i in enumerate(I) if n==0 or F[i][6]!=F[I[n-1]][6] or F[i][0]!=F[I[n-1]][0]]
    T=[tip(f,ix) for f in F];C=[];MW=[];SP=[]
    for i in I:
        c,o=frame(F[i],ix,RI);j=c.argmin(1);mw=o['mw'][np.arange(36),j] if o['mw'].ndim==2 else o['mw'];v=np.linalg.norm(T[i]-T[i-1])*60 if i else 0
        al=np.abs((PD+90)%180-90);C.append(c.min(1)+np.maximum(0,mw-58)**2/144+(np.maximum(0,al-22)/12)**2*min(1,v/45));MW.append(mw);SP.append(v)
    C=np.array(C);n=len(I);dt=np.array([1]+[max(1,I[a]-I[a-1]) for a in range(1,n)])
    dd=((PD[:,None]-PD[None,:]+180)%360-180)   # 前(列)→今(行)
    p0=Ft[I[0]][7];s0=((PD-p0+180)%360-180);A=C[0]+(s0/25)**2;bk=[]
    for a in range(1,n):
        st=A[None,:]+(np.abs(dd)/16)**2*.35/ (1 if SP[a]>25 else 1.6);b=st.argmin(1);bk.append(b);A=st.min(1)+C[a]
    j=int(A.argmin());path=[j]
    for b in bk[::-1]:j=int(b[j]);path.append(j)
    path=path[::-1];un=[PD[path[0]]]
    for q in path[1:]:un.append(un[-1]+((PD[q]-un[-1]+180)%360-180))
    print('==',k,ns);
    for a,i in enumerate(I):
        now=int(round((Ft[i][7]+180)/10))%36
        print(f"  {F[i][0]} {i} t{F[i][6]:.3f} 速{SP[a]:4.0f} 今{Ft[i][7]:5.0f}({C[a][now]:4.1f}) → {un[a]:5.0f}({C[a][path[a]]:4.1f}) 手首{MW[a][path[a]]:3.0f}")
    print('  合計 今 %.1f → %.1f'%(sum(C[a][int(round((Ft[i][7]+180)/10))%36] for a,i in enumerate(I)),sum(C[a][path[a]] for a in range(n))))
