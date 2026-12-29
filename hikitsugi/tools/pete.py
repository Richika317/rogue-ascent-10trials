# 手本の輪かくを なぞった 布の面(Coons): FR_=(中心, 右の向き, 上の向き, 手前の向き, 重み)。線は mm (上が+)
def peteF(FR_,up_,out,low,puff,z0,col,fold=((.0,.25,.12,.5),),ura=.80,R=15,K=21,lip=.12,mir=1,zf=None):
    c,rg,up,nr,W1=FR_;cv=lambda L,m:(lambda L,s:np.stack([PchipInterpolator(s,L[:,i])(np.linspace(0,s[-1],m)) for i in(0,1)],-1))(np.array(L,float),np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(L,float),axis=0),axis=1))])
    a,b,o_=cv(up_,K),cv(low,K),cv(out,R);s0=np.linspace(a[0],b[0],R);u=np.linspace(0,1,K)[None,:,None];v=np.linspace(0,1,R)[:,None,None]
    Q=(1-v)*a[None]+v*b[None]+(1-u)*s0[:,None]+u*o_[:,None]-((1-v)*(1-u)*a[0]+(1-v)*u*a[-1]+v*(1-u)*b[0]+v*u*b[-1]);u=u[...,0];v=v[...,0];f=sum(d*np.exp(-((v-.5-q0-q1*u)/w0)**2)*(1-ss(.35,.80,u)) for q0,q1,w0,d in fold) if fold else 0*u*v
    z=puff*np.sqrt(np.clip(1-(2*v-1)**4,0,1))*np.sqrt(np.clip(np.sin(np.pi*np.clip(u**1.2*.97+.02,0,1)),0,1));z=z*(1-.30*f);X=Q[...,0]*mir*1e-3;Y=Q[...,1]*1e-3;zb=0 if zf is None else zf(X,Y);P=np.array(c)+X[...,None]*rg+Y[...,None]*up+(z0+z+zb)[...,None]*nr;Pb=np.array(c)+X[...,None]*rg+Y[...,None]*up+(z0-.45*z-.0014*np.clip(z/(puff*.25+1e-6),0,1)+zb-(0 if puff>1e-5 else .0016))[...,None]*nr
    sh=np.clip(1.06-.60*f-lip*ss(.86,.94,u)*np.ones_like(v)-.18*ss(.75,1.,v),.35,1.15);W=np.tile(W1,(R*K,1)).reshape(R,K,-1);n.sheet(P,col,None,W,nr,0.,sh=sh);n.sheet(Pb,np.array(col)*ura,None,W,-np.asarray(nr),0.);return P,W
