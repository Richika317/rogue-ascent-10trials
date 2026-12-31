# 杖を持つ手の向き(柄のまわり φ)を 人の関節の範囲で えらぶ(48章)。杖は丸いので 刃の向きの決まりは ない
import sys,json,numpy as np
import kaeshi as KA,os
SD=os.environ.get('SIDE','R')
from kaeshi import *
J,ix,RI=load(sys.argv[1]);Jt=load(sys.argv[2])[0];W=[a.split(':') for a in sys.argv[3:]]
PD=PH/D;OUT={}
for k,ns in W:
    ns=ns.split(',');F=J['D'][k];Ft=Jt['D'][k]
    I=[i for i,f in enumerate(F) if f[0] in ns and (f[0]!='idle' or F[i-25][0]!='idle')]
    I=[i for n,i in enumerate(I) if n==0 or F[i][0] in('idle','circ') or F[i][6]!=F[I[n-1]][6] or F[i][0]!=F[I[n-1]][0]]
    C=[];MW=[]
    for i in I:
        c,o=frame(F[i],ix,RI,0,SD);j=c.argmin(1);mw=o['mw'][np.arange(36),j];C.append(c.min(1)+np.maximum(0,mw-52)**2/144+(PD/120)**2*(.3 if F[i][0]!='idle' else 3));MW.append(mw)
    C=np.array(C);dd=((PD[:,None]-PD[None,:]+180)%360-180);A=C[0]+(PD/16)**2*.35;bk=[]
    for a in range(1,len(I)):
        st=A[None,:]+(np.abs(dd)/16)**2*.35+np.where(np.abs(dd)>45,50,0);b=st.argmin(1);bk.append(b);A=st.min(1)+C[a]
    j=int(A.argmin());path=[j]
    for b in bk[::-1]:j=int(b[j]);path.append(j)
    path=path[::-1];un=[PD[path[0]]]
    for q in path[1:]:un.append(un[-1]+((PD[q]-un[-1]+180)%360-180))
    now=[int(round(((Ft[i][7] or 0)+180)/10))%36 for i in I]
    print(f'== {k} 今 {sum(C[a][n] for a,n in enumerate(now)):.1f} → {sum(C[a][p] for a,p in enumerate(path)):.1f}')
    for w in dict.fromkeys(F[i][0] for i in I):
        r=[(F[i][6],un[a],C[a][path[a]],MW[a][path[a]]) for a,i in enumerate(I) if F[i][0]==w];print('  ',w,' '.join(f'{t:.2f}:{u:.0f}({c:.1f})' for t,u,c,m in r));OUT.setdefault(k,{})[w]=[[round(t,3),float(u)] for t,u,c,m in r]
json.dump(OUT,open(f'/tmp/yy/tsue{SD}.json','w'))
