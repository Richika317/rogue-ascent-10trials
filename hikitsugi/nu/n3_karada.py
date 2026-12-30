# 体・肩・腕 (第3形態)
C=Clay(X); C.ell('chest',(0,450,14),(78,74,52),m=0,k=22); C.ell('chest',(0,400,-4),(88,28,42),m=0,k=20); C.ell('belly',(0,540,30),(50,70,48),m=0,k=24); C.ell('hips',(0,640,36),(74,72,58),m=0,k=24); C.cap('neck',(0,396,4),(0,346,14),30,22,m=0,k=12); C.cap('clav*',(46,406,0),(104,424,-16),34,38,k=16)
C.cap('arm*',(112,424,-18),(230,596,-34),36,30,k=14); C.ell('fore*',(238,606,-34),(30,32,32),k=10); C.cap('fore*',(242,616,-30),(300,728,-2),28,19,k=12); C.ell('hand*',(316,766,6),(17,28,24),k=9)
body(B,C,NK,3.8,22000,8,lambda x,y,z:-.10,.18); BD=len(B.P)-1; BT=BVHTree.FromPolygons([V(p) for p in B.P[BD][2]],[tuple(g) for g in B.P[BD][3]])
def on(x,y,k=2,sg=1): r=BT.ray_cast(V((x,y,700*sg)),V((0,0,-sg))); return V((x,y,(r[0].z if r[0] is not None else 40 if sg>0 else -40)+k*sg))
def gl(P,w,k=4,mir_=True,toge=2,mat=NB):
    for sd in ((-1,1) if mir_ else (1,)):
        Q=np.array([tuple(on(X+sd*x,y,k)) for x,y,_ in cr([(p[0],p[1],0) for p in P],max(8,len(P)*5))]); tube(B,mat,Q,w,wBd,.9,out=(sd*.2,0,1),raw=True,sharp=True,prof=[(0,.4),(.2,1),(.7,.8),(1,.08)])
        for i in range(toge): m=int((i+1)/(toge+1)*(len(Q)-1)); d=unit(Q[min(len(Q)-1,m+1)]-Q[m-1]); n=np.cross(d,A_(0,0,1.))*(1 if i%2 else -1); horn(B,[tuple(Q[m]),tuple(Q[m]+n*w*1.5+d*w),tuple(Q[m]+n*w*3+d*w*3)],w*.7,wBd,mat=mat)
for P,w in (([(0,352),(6,372),(18,384),(34,376)],3),([(0,372),(16,392),(36,398),(56,390),(70,402)],3.4),([(12,384),(26,404),(44,410),(60,424)],3),([(8,410),(26,416),(40,432),(36,446)],3),([(0,362),(20,360),(30,350)],2.4),([(4,496),(14,484),(24,486)],3),([(0,540),(14,524),(24,508),(28,496)],3.6),([(2,560),(16,556),(28,540)],3.4),([(6,520),(18,512),(20,498)],2.6),([(30,430),(36,460),(30,490)],2.6)): gl(P,w)
gl([(0,440),(0,480),(0,520),(0,560)],3,6,mir_=False,toge=0)
p=on(X,412,8); gem(B,'chest',GM,X,412,p.z+2,12,28,14); B.WT[len(B.P)-1]=wBd(B.P[-1][2]); [horn(B,[tuple(on(X+sg*6,388,8)),tuple(on(X+sg*22,392,10)),tuple(on(X+sg*46,388,6))],5,wBd,mat=GM) for sg in (-1,1)]
for sd,s in SG:
    AP=cr(fl([(96,416,-14),(160,486,-28),(238,606,-34),(276,676,-18),(306,740,2)],sd),40); w_=wA[s]; Fd=unit(np.gradient(AP,axis=0)); Uu=unit(np.cross(Fd,A_(0,0,1.))); Vv_=np.cross(Fd,Uu); Rr=lambda t:np.interp(t,[-.10,-.05,.0,.06,.13,.3,.58,.66,1],[4,20,33,42,46,48,44,32,20])
    oa=degrees(atan2(float(np.dot(Vv_[8],A_(sd*.8,-.3,.35))),float(np.dot(Uu[8],A_(sd*.8,-.3,.35))))); of=degrees(atan2(float(np.dot(Vv_[30],A_(sd*.8,-.2,.4))),float(np.dot(Uu[30],A_(sd*.8,-.2,.4)))))
    # 肩: 白い うろこの板が 6段。先は とげ
    for i,(t0,t1,da,l) in enumerate(((-.02,.13,100,14),(.05,.20,72,18),(.12,.28,72,15),(.20,.36,74,12),(.28,.45,78,10),(.37,.54,80,8))):
        hm=[(0,.7),(.08,.95),(.13,.72),(.25,.80),(.33,1.06),(.38,.8),(.5,.92),(.60,1.16),(.66,.84),(.78,.86),(.86,1.02),(.92,.72),(1,.7)]; P,e=yoroi(B,AP,Uu,Vv_,Rr,t0,t1,oa-da,oa+da,w_,NN,l,NB,2.6,.5,(-.02,-.10,-.05,-.10,-.05,-.09)[i],nu=27,nv=7,ridge=.12,hem=hm)
        for k in (9,16,22):
            a=P[-1,k]; d=unit(P[-1,k]-P[-2,k]); horn(B,[tuple(a-d*6),tuple(a+d*8+e[-1,k]*4),tuple(a+d*20+e[-1,k]*12)],5,w_,mat=NB if k==16 else NN,out=tuple(e[-1,k]))
    # 肩から そでへ はう 細い金の枝(手本の横の絵)
    rk=np.random.RandomState(31); pa=lambda t,a,h:(lambda i,q:AP[i]+(Uu[i]*cos(q)+Vv_[i]*sin(q))*(float(Rr(t))+h))(int(np.clip(t,0,1)*39),radians(oa+a))
    for t0,t1,a0,a1,w in ((.0,.20,-70,10,3.4),(.02,.26,30,-50,3.2),(.06,.30,70,-10,3.2),(.12,.34,-80,-20,3.),(.14,.38,10,64,3.2),(.22,.46,-60,30,3.),(.26,.50,60,0,3.),(.0,.12,50,90,3.),(.04,.18,-20,-84,3.),(.30,.52,-30,-76,2.8)):
        Q=np.array([pa(t0+(t1-t0)*u,a0+(a1-a0)*u+rk.uniform(-9,9),17+4*sin(pi*u)) for u in np.linspace(0,1,8)]); Q=cr(Q,22); c_=AP[int((t0+t1)/2*39)]; tube(B,NB,Q,w,w_,.9,out=lambda R,c_=c_:R-c_,raw=True,sharp=True,prof=[(0,.15),(.2,1),(.7,.85),(1,.05)])
        for i in (4,8,12,16): d=unit(Q[i+1]-Q[i-1]); e_=unit(Q[i]-c_); n=np.cross(d,e_)*(1 if (i//4)%2 else -1); horn(B,[tuple(Q[i]),tuple(Q[i]+n*7+d*4+e_*2),tuple(Q[i]+n*13+d*13+e_*4)],w*.75,w_,mat=NB,out=tuple(e_))
    # そで: 大きく ひらく 白い布と 黒い裏
    U=np.linspace(0,1,49)[None,:]; Vq=np.linspace(0,1,18)[:,None]; i0=np.clip((.34+.30*Vq[:,0])*39,0,39).astype(int); an=U[0]*2*pi; r=np.interp(Vq[:,0],[0,.5,1],[46,56,66]); ww=np.sin(an*9+Vq*3+.7*np.sin(an*2)); rr=r[:,None]*(1+.08*ww*Vq); P=AP[i0][:,None]+(np.cos(an)*rr)[...,None]*Uu[i0][:,None]+(np.sin(an)*rr)[...,None]*Vv_[i0][:,None]; ou=unit(P-AP[i0][:,None]); inn=np.clip(.5-.62*sd*ou[...,0]-.15*ou[...,2],0,1); 
    for mo,mi,ex,k,rag in ((NN,NK,150,1.,0),(NK,NK,330,.9,1)):
        nz_=(np.sin(an*23)*.5+np.sin(an*41+1)*.5)*.13*rag; Q=AP[i0][:,None]+(P-AP[i0][:,None])*k+A_(0,1,0)*(ex*Vq**1.7*inn**1.2*(1+nz_))[...,None]+A_(0,0,-1)*(ex*.10*Vq**2*inn)[...,None]; q=Q.reshape(-1,3); F=gridF(18,49); f=F[20]; F=F[:,::-1] if np.dot(np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]]),ou.reshape(-1,3)[f[0]])<0 else F; T=(.42+.12*ww*Vq**.6-.10*(ww<-.7)*Vq); wx=lambda Z,s=s:(lambda a,b,g:a*(1-g)+b*g)(wA[s](Z),wC[s](Z),np.clip((np.array([p[1] for p in Z])-600)/90,0,1)[:,None]); put(B,mo,q,F,T.reshape(-1),wx); put(B,mi,(Q-ou*3).reshape(-1,3),F[:,::-1],(T-.08).reshape(-1),wx)
        if not rag: tube(B,NB,Q[-1],3.4,wx,.6,out=lambda R,c=AP[i0[-1]]:R-c,raw=True,prof=[(0,1),(1,1)],n=5)
    # 前腕の とげ
    for k,t in enumerate((.60,.67,.74,.81,.88,.95)):
        i=int(t*39)
        for da,l,w,m in ((0,30,6,NB),(55,20,5,NK),(-55,20,5,NB if k%2 else NK),(110,14,5,NK)):
            a=radians(of+da+k*9); e=Uu[i]*cos(a)+Vv_[i]*sin(a); p=AP[i]+e*(Rr(t)+2); horn(B,[tuple(p-Fd[i]*12),tuple(p+e*l*.35),tuple(p+e*l*.8-Fd[i]*l*.8)],w,w_,mat=m,out=tuple(e),th=.8,tone=.08 if m==NK else 0)
    # 前腕: 骨のような 金の とげの鎧
    for j in range(9):
        a=j*2*pi/9; T=np.linspace(.56,1,16); i=(T*39).astype(int); r=Rr(T)*.9; aa=a+T*2.; tube(B,NK if j%3 else ND,AP[i]+Uu[i]*(np.cos(aa)*r)[:,None]+Vv_[i]*(np.sin(aa)*r)[:,None],7,w_,.9,out=lambda R,Q=AP[i]:R-Q,raw=True,n=5,tone=-.06+.22*(j%2),prof=[(0,.2),(.2,1),(.7,.9),(1,.3)])
    for t0,t1,da,l in ((.62,.72,100,3),(.69,.80,94,4),(.77,.88,88,5),(.85,.99,84,6)):
        P,e=yoroi(B,AP,Uu,Vv_,Rr,t0,t1,of-da,of+da,w_,NK,l,NB,3,.6,.02,nu=13,nv=6,hem=[(0,.6),(.2,.9),(.3,.7),(.5,1.15),(.7,.7),(.8,.95),(1,.6)])
        for k in (3,6,10): a=P[-1,k]; d=unit(P[-1,k]-P[-2,k]); horn(B,[tuple(a-d*5),tuple(a+d*8+e[-1,k]*6),tuple(a+d*18+e[-1,k]*16)],5,w_,mat=NB,out=tuple(e[-1,k]))
    h=A_(*B.N['hand'+s][1])
    for i in (1,2,3,4):      # 細い ふしのある指と 長い爪(先は 内へ まがる)
        a,b=A_(*B.N[f'f{i}a{s}'][1]),A_(*B.N[f'f{i}b{s}'][1]); u=b-a; c=b+u*.75+A_(-sd*5,8,4); t1=c+u*.55+A_(-sd*12,14,6); t2=t1+A_(-sd*14,24,4); O_=(sd,0,.3)
        tube(B,NK,[h+(a-h)*.2,h+(a-h)*.65,a],8.5,'hand'+s,.9,out=O_,n=7,seg=7,prof=[(0,.8),(.6,.75),(1,1.05)],tone=.06)
        tube(B,ND,[a-u*.12,(a+b)/2,b],6.6,f'f{i}a{s}',.95,out=O_,n=7,seg=8,prof=[(0,1.2),(.45,.7),(.9,1.1),(1,1.)],tone=.10); tube(B,NK,[b-u*.12,(b+c)/2,c],6.0,f'f{i}b{s}',.95,out=O_,n=7,seg=8,prof=[(0,1.2),(.45,.7),(.9,1.05),(1,.9)],tone=.12); tube(B,'r_nuV',[c-u*.1,c+(t1-c)*.5,t1,t2],5.4,f'f{i}b{s}',1.,out=O_,n=6,seg=10,prof=[(0,1.1),(.35,.95),(.75,.5),(1,.02)],tone=-.02)
    a,b=A_(*B.N['tha'+s][1]),A_(*B.N['thb'+s][1]); tube(B,ND,[a-(b-a)*.8,a,b],7.5,'tha'+s,.95,out=(0,0,1),n=7,seg=7,prof=[(0,.9),(.5,1),(1,.9)],tone=.08); horn(B,[tuple(b-(b-a)*.15),tuple(b+(b-a)*.6),tuple(b+(b-a)*1.2),tuple(b+(b-a)*1.6+A_(-sd*4,14,0))],7,'thb'+s,mat=NK,out=(0,0,1),th=1.,tone=.10)

rgv=np.random.RandomState(4)
for P,w in (([(6,420),(24,432),(44,430),(60,444),(78,440)],2.6),([(10,446),(28,460),(48,470),(60,492),(56,520)],2.6),([(14,470),(26,492),(46,506),(52,530)],2.4),([(4,520),(18,536),(34,534),(46,548)],2.6),([(8,560),(22,578),(40,580),(54,600)],2.8),([(12,590),(28,606),(30,626),(46,644)],2.6),([(30,400),(50,414),(74,410),(92,424)],2.6),([(40,520),(30,545),(34,570),(22,590)],2.2)): gl(P,w,k=5,toge=3)

