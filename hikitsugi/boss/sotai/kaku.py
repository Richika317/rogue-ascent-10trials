# 素体を, ボスに着せるための部品にして書き出す (単位=資料の画素, x右 y下 z前)
import numpy as np, shiage_core as S, pickle
import kao_b as H, kao3d as K
_p=H.poly; H.poly=lambda p,s=2.,o=.3:_p(p,s*3.,o)
r=H.r.reshape(K.NT,K.NP); X=K.pos(H.r).reshape(K.NT,K.NP,3)
ti=sorted(set(list(range(0,K.NT,2))+[K.NT-1])); pi_=sorted(set(list(range(0,60))[::1][:40]+list(range(40,K.NP,3))+[K.NP-1])); pi_=[p for p in pi_ if p>=40 or p%2==0]
G=X[np.ix_(ti,pi_)]; a,b=len(ti),len(pi_); F=np.array([(i*b+j,(i+1)*b+j,(i+1)*b+j+1,i*b+j+1) for i in range(a-1) for j in range(b-1)])
O=dict(head=(S.tb(G.reshape(-1,3)),F[:,::-1])); E=H.ear(); O['ear']=(S.tb(E[0]),E[1][:,::-1]); O['parts']=[(n,S.tb(v),t[:,::-1],H.F2(np.zeros((1,2)))) for n,v,t,c in H.parts()]
O['body']=(S.B['V'],S.B['F']); pickle.dump(O,open('sotai.pkl','wb')); print(O['head'][0].shape,[(n,len(v)) for n,v,t,_ in O['parts']])
