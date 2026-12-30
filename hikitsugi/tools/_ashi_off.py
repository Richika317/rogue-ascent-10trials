import sys;NM=sys.argv[1] if len(sys.argv)>1 else 'rise';sys.argv=['x','-n']
exec(open('/home/claude/karada_tsukuru.py').read().split("if __name__")[0])
def look(keys,B,dt=1/60,s='R'):
    K=[]
    for k in keys: K.append({**(K[-1] if K else {}),**k})
    T=np.array([k['t'] for k in K]);I=lambda f:PI_(T,np.array([np.array(f(k),float).ravel() for k in K]),axis=0);q,b=I(lambda k:k['q']),I(lambda k:k['b']);F=I(lambda k:np.concatenate([k['F'+s][0],N(k['F'+s][3])]));pr=None
    if K[0].get('TR') and s in K[0]['TR']: F=(lambda P:lambda t:P(t))(PI_([x[0] for x in K[0]['TR'][s]],np.array([np.concatenate([x[1],N(x[4])]) for x in K[0]['TR'][s]],float),axis=0))
    for t in np.arange(T[0],T[-1],dt):
        k=dict(q=q(t),b=b(t));G,Lh,Lc,Lu,ph,pc,pu=hone(k,B);f=F(t);H=ph+Lh.apply(B['REST']['leg'+s]);L,S,kn,an,ov=leg(H,f[:3],f[3:6],B,s);r=(G.inv()*L,L.inv()*S);d=[np.degrees((a.inv()*b_).magnitude()) for a,b_ in zip(pr,r)] if pr else [0,0];pr=r
        print('%.3f 股'%t,(H*100).round(),'ひざ',(kn*100).round(),'足首',(an*100).round(),'距離%.0f'%(np.linalg.norm(an-H)*100),'もも%.0f度/コマ すね%.0f'%tuple(d))
look(MA[NM],A_)
