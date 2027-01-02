# ---------------- 11. 手(ミレイの手の形 × .93) と 指の出る 黒い手ぶくろ
M_=open('/home/claude/mirei/karada2.py').read();i_=M_.index("from skimage.measure import marching_cubes");j_=M_.index("# ---- 11. スカート")
T_=M_[i_:j_];a_=T_.index("def te_make");b_=T_.index("V,FC,NN=te_make()");c_=T_.index("def te_w(s)");d_=T_.index("for sg,s in((1,'L'),(-1,'R')):")
_ex=[T_[:a_],T_[a_:b_]]
ARM=lambda s:Wrow([(0,{'fore'+s:1}),(262,{'fore'+s:1}),(286,{'hand'+s:1}),(400,{'hand'+s:1})],lambda P:np.abs(P[:,0]))
for q in _ex:exec(q)
CA='/home/claude/zev/_te.npz'
if os.path.exists(CA):_d=np.load(CA);V,FC,NN=_d['V'],_d['F'],_d['N']
else:V,FC,NN=te_make();np.savez(CA,V=np.asarray(V,float),F=FC,N=NN)
V=np.asarray(V,float);exec(T_[c_:d_])
_K=K;K=Kit();exec(T_[d_:]);KT=K;K=_K;TEB=(56,54,61)
KIRI=338.;OKI=322.
for p in KT.L:
    x=np.abs(p['P'][:,0]);z=p['P'][:,2];oy=z>13.5;s=x-np.where(oy,OKI,KIRI);Q=p['P'].copy();sg=np.sign(Q[:,0].mean());Q[:,0]=sg*((x-275)*HK+WX);Q[:,1]=(Q[:,1]-682.3)*HK+WY;Q[:,2]=(Q[:,2]+6.5)*HK+WZ;p['P']=Q
    if p['name']!='te':
        if x.min()>OKI-2:K.L.append(p)
        continue
    p['s']=s;x0=dict(p);h=clip(p,np.minimum(x-262,1e3));x_=(np.abs(h['P'][:,0])-WX)/HK+275;z_=(h['P'][:,2]-WZ)/HK-6.5;s=x_-np.where(z_>13.5,OKI,KIRI);K.L.append(clip(h,s));g=clip(h,-s-.0);g=dict(g);g['mat']='kuro';g['name']='tebukuro';g['C']=np.tile(np.array(TEB,float),(len(g['P']),1));x_=(np.abs(g['P'][:,0])-WX)/HK+275;z_=(g['P'][:,2]-WZ)/HK-6.5;g['P']=g['P']+g['N']*(.75*ss(260,285,x_))[:,None];K.L.append(g)
# 指の ところの ふち
for sg,s in((1,'L'),(-1,'R')):
    for i in(1,2,3,4,0):
        L=np.array(YUBI[i] if i else OYA,float);L=L[:,:3];xk=KIRI if i else OKI;c=np.array([np.interp(xk,L[:,0],L[:,k]) for k in range(3)]);d=nz(np.array([np.interp(xk+3,L[:,0],L[:,k]) for k in range(3)])-c);r=(float(np.interp(xk,[l[0] for l in L],YR[i])) if i else 4.1)*HK+.75;u_=nz(np.cross(d,A_(0,0,1)));v_=np.cross(d,u_);q=np.linspace(0,2*np.pi,20,endpoint=False);c=A_(*te_(c));R_=np.array([1,1,1.]);P=(c+u_*(np.cos(q)*r)[:,None]+v_*(np.sin(q)*r)[:,None])*A_(sg,1,1);himo(K,'kuro',P,(P-c*A_(sg,1,1)),.9,.5,(58,58,66),W1(**{f'fg{s}{i}2' if i else f'fg{s}02':.6,f'fg{s}{i}1' if i else f'fg{s}01':.4}),6,True,name='yubi_fuchi')
    # 手首: 広がった 口 + 赤い組みひも
    a=np.linspace(0,2*np.pi,56,endpoint=False);W=Wrow([(0,{'fore'+s:1}),(206,{'fore'+s:1}),(226,{'hand'+s:1}),(400,{'hand'+s:1})],lambda P:np.abs(P[:,0]));rows=[]
    for x,r in((236,10.2),(228,9.3),(222,9.0),(214,10.6),(206,13.0),(199,15.2),(198.4,15.0),(200,13.2),(210,9.4)):rows.append(np.stack([np.full(56,sg*float(x))+sg*(1.6*np.sin(a*2+1) if 196<x<207 else 0),618.8+np.cos(a)*r*1.0,-5+np.sin(a)*r*.98],1))
    P=np.stack(rows);surf(K,'kuro',P,TEB,W,(P-np.stack([P[...,0],0*P[...,0]+618.8,0*P[...,0]-5],-1))*np.array([1]*7+[-1]*2)[:,None,None],True,'kuchi')
    Q=rows[5]+nz((rows[5]-A_(sg*199,618.8,-5))*A_(0,1,1))*.3;himo(K,'linem',Q,nz((Q-A_(sg*199,618.8,-5))*A_(0,1,1)),.7,.4,(96,96,108),W,4,True,name='kuchi_sen')
    t=np.linspace(0,2*np.pi,120,endpoint=False)
    for k in(0,np.pi):
        r=10.6+.7*np.sin(t*14+k);himo(K,'body',np.stack([sg*(224+1.1*np.cos(t*14+k)),618.8+np.cos(t)*r,-5+np.sin(t)*r],1),np.stack([0*t,np.cos(t),np.sin(t)],1),1.35,1.2,HIMO,W,6,True,name='tekubi_himo')
    for k,(dx,dy,dz) in enumerate(((3,6,3),(-3.5,5,4))):c=A_(sg*224,618.8+9,2);himo(K,'body',cr([c,c+A_(sg*dx*.6,dy*.5,dz),c+A_(sg*dx*1.6,dy*.1,dz*1.6)],10),(0,.5,1),1.0,.8,HIMO,W,6,taper=np.array([1,1,.3]),name='tekubi_saki')
# ---------------- 12. 右の うで: 黒い帯 + あみタイツ
def ude(x,a,o,sg):x=np.asarray(x,float);r=np.interp(x,[47,74,118,150,218],[15.5,13.5,11.25,11.4,8.3])+o;yc=np.interp(x,[40,74,118,150,218],[628,624,621.5,620.5,619]);return np.stack([sg*x,yc+np.cos(a)*r,-5.6+np.sin(a)*r],-1)
a=np.linspace(0,2*np.pi,60,endpoint=False);rows=[ude(np.full(60,x)+2.2*np.cos(a),a,o,-1) for x,o in((65,.3),(65.6,1.5),(70,1.9),(76.4,1.5),(77,.3))];P=np.stack(rows);surf(K,'kuro',P,(58,56,63),W_ue,(P-np.stack([P[...,0],0*P[...,0]+624.5,0*P[...,0]-5.6],-1)),True,'ude_obi')
for k in range(9):
    for d in(1,-1):t=np.linspace(0,1,26);P=ude(77+t*42,k/9*2*np.pi+d*t*2.6,.45,-1);himo(K,'linem',P,nz((P-np.stack([P[:,0],0*t+624,0*t-5.6],1))),.32,.2,(40,36,40),W_ue,4,name='ami')
