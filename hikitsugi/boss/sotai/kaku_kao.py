# 資料の画像がない時の書き出し: 顔は r.npy から本物どおり, 体は だいたいの形(体を使わないボス用) → sotai.pkl
import numpy as np, pickle, os, json
for v in 'FSQ':
    if not os.path.exists(f'rin_{v}.npy'): t=np.linspace(0,2*np.pi,900,endpoint=False); np.save(f'rin_{v}.npy',np.c_[650+420*np.cos(t),860+620*np.sin(t)].astype(int))
import kao_b as H, kao3d as K, kumi as U
_p=H.poly; H.poly=lambda p,s=2.,o=.3:_p(p,s*3.,o)
HV=U.toB(U.HX); dz=(31.-18.)/2-(HV[:,2].max()+HV[:,2].min())/2+1.; tb=lambda P:U.toB(P)+[0,0,dz]
X=K.pos(H.r).reshape(K.NT,K.NP,3); ti=sorted(set(list(range(0,K.NT,2))+[K.NT-1])); pi_=sorted(set([p for p in range(0,40) if p%2==0]+list(range(40,K.NP,3))+[K.NP-1]))
G=X[np.ix_(ti,pi_)]; a,b=len(ti),len(pi_); F=np.array([(i*b+j,(i+1)*b+j,(i+1)*b+j+1,i*b+j+1) for i in range(a-1) for j in range(b-1)])
O=dict(head=(tb(G.reshape(-1,3)),F[:,::-1])); E=H.ear(); O['ear']=(tb(E[0]),E[1][:,::-1]); O['parts']=[(n,tb(v),t[:,::-1],H.F2(np.zeros((1,2)))) for n,v,t,c in H.parts()]
# だいたいの体(半分x>0と鏡)
import skimage.measure as M
g=2.; xs=np.arange(-170,171,g); ys=np.arange(60,470,g); zs=np.arange(-40,40,g); Xg,Yg,Zg=np.meshgrid(xs,ys,zs,indexing='ij'); d=np.full(Xg.shape,1e3)
def cap(p,q,r0,r1,sz=1.):
    global d
    p,q=np.array(p,float),np.array(q,float); P=np.stack([Xg-p[0],Yg-p[1],(Zg-p[2])/sz],-1); u=q-p; t=np.clip((P@u)/(u@u),0,1); L=np.linalg.norm(P-t[...,None]*u,axis=-1)-(r0+(r1-r0)*t); k=6; h=np.clip(.5+.5*(d-L)/k,0,1); d=d*(1-h)+L*h-k*h*(1-h)
cap((0,60,-8),(0,100,-8),11,11)
for s in (1,-1):
    cap((s*15,110,-6),(s*14,165,-4),21,17,.9); cap((s*13,165,-4),(s*17,225,-4),17,22,.9); cap((s*12,103,-7),(s*43,103.5,-7),10,11); cap((s*43,103.5,-7),(s*106,102.5,-6),10,7.5); cap((s*106,102.5,-6),(s*165,102.8,-4),7.5,5); cap((s*18,235,-3),(s*18,345,-4),19,11.5); cap((s*18,345,-6),(s*18,442,-10),12,7); cap((s*18,448,-12),(s*19,454,14),7,6)
v,f,_,_=M.marching_cubes(-d,0,spacing=(g,g,g)); v+=[xs[0],ys[0],zs[0]]; O['body']=(v,f[:,::-1]); 
q=v[f]; vol=np.einsum('ij,ij->i',q[:,0],np.cross(q[:,1],q[:,2])).sum(); print('体',len(v),vol)
pickle.dump(O,open('sotai.pkl','wb')); print(O['head'][0].shape,O['head'][0].min(0),O['head'][0].max(0),[(n,len(v)) for n,v,t,_ in O['parts']])
