# 体・腕・手 (第2形態)
C=Clay(X)
C.ell('chest',(0,440,20),(112,72,64),m=0,k=24); C.ell('chest',(56,428,52),(56,38,34),k=16); C.ell('chest',(0,392,0),(130,34,48),m=0,k=24); C.ell('belly',(0,540,34),(52,76,48),m=0,k=26); C.ell('hips',(0,640,34),(70,70,56),m=0,k=26)
C.cap('neck',(0,390,4),(0,340,16),34,27,m=0,k=12); C.cap('clav*',(60,400,0),(170,424,-14),42,46,k=18)
C.cap('arm*',(182,430,-14),(230,552,2),38,32,k=16); C.ell('fore*',(236,566,6),(35,37,37),k=12); C.cap('fore*',(240,580,16),(304,662,86),36,26,k=14); C.ell('hand*',(338,690,124),(30,26,34),k=12)
body(B,C,NK,3.8,26000,8,lambda x,y,z:-.08,.18); BD=len(B.P)-1
BT=BVHTree.FromPolygons([V(p) for p in B.P[BD][2]],[tuple(g) for g in B.P[BD][3]])
def on(x,y,k=2,sg=1): r=BT.ray_cast(V((x,y,700*sg)),V((0,0,-sg))); return V((x,y,(r[0].z if r[0] is not None else 40 if sg>0 else -40)+k*sg))
FB=lambda k,sg=1:(lambda x,y:on(x,y,k,sg))
def gl(P,w,k=4,sg=1,mat=GD,wt=None,mir_=True,prof=((0,.25),(.15,.95),(.6,1),(1,.06)),toge=0):
    for sd in ((-1,1) if mir_ else (1,)):
        Q=np.array([tuple(on(X+sd*x,y,k,sg)) for x,y,_ in cr([(p[0],p[1],0) for p in P],max(8,len(P)*5))]); tube(B,mat,Q,w,wt or wBd,.85,out=(sd*.2,0,sg),raw=True,sharp=True,prof=list(prof))
        for i in range(toge): m=int((i+1)/(toge+1)*(len(Q)-1)); d=unit(Q[min(len(Q)-1,m+1)]-Q[m-1]); n=np.cross(d,A_(0,0,1.*sg))*(1 if i%2 else -1); horn(B,[tuple(Q[m]+n*w*.4),tuple(Q[m]+n*w*1.3+d*w),tuple(Q[m]+n*w*2+d*w*2.6)],w*.6,wt or wBd,mat=mat)
def pl(P,h,bv,k,mat=GD,sg=1,sd=-1,wt=None,tone=0,ed=.12): plt8(B,'chest',mat,[(X-p[0],p[1]) for p in P],FB(k,sg),h,bv,0,6,out=(0,0,sg),wt=wt or wBd,sd=sd,ed=ed,tone=tone,step=8)
for sd in (-1,1):
    pl([(24,412),(60,400),(104,404),(122,420),(110,440),(76,450),(44,442)],7,18,3,mat=NK,sd=sd,tone=.10); pl([(14,470),(30,460),(36,500),(28,540),(12,560)],5,10,2,mat=NK,sd=sd,tone=.08); pl([(40,470),(64,470),(56,510),(44,540),(38,520)],5,10,2,mat=NK,sd=sd,tone=.06)
gl([(20,398),(50,388),(90,392),(126,400),(150,420)],11,8,toge=2); gl([(16,440),(40,446),(70,456),(92,446),(104,430)],8,8,toge=1); gl([(10,376),(30,364),(50,356),(60,340)],8,6); gl([(24,384),(44,376),(66,378)],6,8)
gl([(28,520),(36,556),(56,576),(80,582),(108,584)],10,14,toge=2); gl([(30,530),(38,500),(34,478)],6,8); gl([(20,600),(26,570),(34,548)],6,10); gl([(66,574),(76,600),(70,624)],6,14)
gl([(0,456),(0,500),(0,560),(0,612)],5,10,mir_=False,toge=0); [gl([(0,y),(10,y-12),(22,y-26)],4,9) for y in (490,516,544,574)]; [gl([(30,y),(44,y-8),(56,y-22)],3.4,6) for y in (500,526,552)]; gl([(4,560),(14,584),(10,610)],6,12)
p=on(X,410,18); star('chest',(X,410,p.z-4),(64,40,86,40),(0,0,1),d=14,wt=wBd,w=.30); gem(B,'chest',GM,X,412,p.z+2,24,42,12); B.WT[len(B.P)-1]=wBd(B.P[-1][2])
# 胸の 白い かぎ爪のような かざり
for sd in (-1,1):
    for P,w in (([(30,442,96),(56,444,100),(80,460,96),(70,484,90),(58,498,84)],10),([(92,440,80),(112,456,80),(104,480,76),(90,496,70)],9),([(26,460,90),(36,490,84),(34,530,86),(40,566,90)],9),([(30,340,40),(44,336,40),(56,348,36),(46,366,40)],10)): tube(B,NH,fl(P,sd),w,wBd,.6,out=(sd*.3,0,1),n=8,seg=16,suj=.16,tone=-.04,prof=[(0,.4),(.3,1),(.7,.6),(1,.02)])
# 胴の わきの 白い筋(むね → 腰)
for sd in (-1,1):
    for P,w,t in (([(74,476),(66,510),(52,545),(44,580),(50,612),(62,640)],8,-.02),([(58,470),(50,505),(38,540),(28,575),(24,610)],6.5,.03),([(90,486),(84,520),(74,552),(70,580),(84,604)],7,-.06),([(40,560),(56,590),(78,604),(98,600),(108,584)],8,.0),([(34,590),(52,622),(80,640),(104,634),(116,612),(112,592)],7,-.04)):
        Q=np.array([tuple(on(X+sd*x,y,5)) for x,y,_ in cr([(a,b,0) for a,b in P],18)]); tube(B,NH,Q,w,wBd,.7,out=(sd*.35,0,1),raw=True,n=8,suj=.16,tone=t,prof=[(0,.1),(.2,.9),(.6,1),(.85,.5),(1,.02)])
# 腕
for sd,s in SG:
    AP=cr(fl([(182,430,-14),(214,506,-6),(236,566,6),(276,622,48),(312,672,96)],sd),40); w_=wA[s]; Fd=unit(np.gradient(AP,axis=0)); Uu=unit(np.cross(Fd,A_(0,0,1.))); Vv_=np.cross(Fd,Uu); Rr=lambda t:np.interp(t,[0,.4,.5,.6,1],[41,35,38,37,25])
    for j in range(10):
        a=j*2*pi/10; T=np.linspace(.08 if j%2 else .5,1,18); i=(T*39).astype(int); r=Rr(T); aa=a+T*1.6; P=AP[i]+Uu[i]*(np.cos(aa)*r)[:,None]+Vv_[i]*(np.sin(aa)*r)[:,None]; tube(B,NK,P,9,w_,.8,out=lambda R,Q=AP[i]:R-Q,raw=True,n=5,tone=-.05+.22*(j%2),prof=[(0,.2),(.2,1),(.7,.9),(1,.3)])
    def wa(t,r,wd,k=4,til=0,mat=GD,to=0):
        i=int(t*39); an=np.linspace(0,2*pi,21); R=AP[i]+np.outer(np.cos(an),Uu[i])*r+np.outer(np.sin(an),Vv_[i])*r+Fd[i]*(til*np.sin(an))[:,None]; tube(B,mat,R,wd,w_,.55,out=lambda P,c=AP[i]:P-c,raw=True,prof=[(0,1),(1,1)],n=4,sharp=True)
        for k_ in range(to): m=int(k_*20/max(1,to)); e=unit(R[m]-AP[i]); horn(B,[tuple(R[m]),tuple(R[m]+e*9-Fd[i]*8),tuple(R[m]+e*15-Fd[i]*24)],wd,w_,out=tuple(e),mat=mat)
    wa(.42,44,8,til=10,mat=NH,to=5); wa(.50,45,6,til=-8); wa(.57,44,6,til=8); wa(.93,31,7,til=4); wa(.985,30,5,til=-3)
    for a0,t0,t1,wd,m in ((-.4,.28,.55,8,GD),(.6,.60,.88,8,GD),(2.4,.58,.82,7,NH),(3.6,.10,.40,8,GD)): T=np.linspace(t0,t1,12); i=(T*39).astype(int); r=Rr(T)+5; aa=a0+(T-t0)*2.5; tube(B,m,AP[i]+Uu[i]*(np.cos(aa)*r)[:,None]+Vv_[i]*(np.sin(aa)*r)[:,None],wd,w_,.8,out=lambda R,Q=AP[i]:R-Q,raw=True,sharp=True)
    aA=180 if sd<0 else 0      # 外むきの角
    if s=='R': pass
    oa=degrees(atan2(float(np.dot(Vv_[8],A_(sd*.9,0,.45))),float(np.dot(Uu[8],A_(sd*.9,0,.45))))); of=degrees(atan2(float(np.dot(Vv_[28],A_(sd*.6,-.3,.6))),float(np.dot(Uu[28],A_(sd*.6,-.3,.6)))))
    for t0,t1,da,l,m,tn in ((0,.17,70,9,NK,.06),(.08,.26,62,7,NK,.10),(.17,.35,56,5,NK,.06)): yoroi(B,AP,Uu,Vv_,Rr,t0,t1,oa-da,oa+da,w_,m,l,GD,4,.5,tn)
    yoroi(B,AP,Uu,Vv_,Rr,.36,.52,of-86,of+86,w_,NH,10,None,3,.7,-.10); yoroi(B,AP,Uu,Vv_,Rr,.56,.78,of-60,of+60,w_,NK,8,GD,3.4,.7,.08); yoroi(B,AP,Uu,Vv_,Rr,.68,.92,of-46,of+46,w_,NK,7,GD,3.4,.7,.12)
    # 腕の外の とげの板: 白と金が 交ごに
    for k,t in enumerate((.10,.20,.30,.44,.53,.62,.71,.80,.88)):
        i=int(t*39); 
        for da,l,w,m in ((0,30,9,GD if k%2 else NH),(48,22,8,NH if k%2 else NK),(-48,22,8,NK if k%2 else GD)):
            a=radians((oa if t<.42 else of)+da); e=Uu[i]*cos(a)+Vv_[i]*sin(a); p=AP[i]+e*(Rr(t)+3); horn(B,[tuple(p-Fd[i]*14),tuple(p+e*l*.35-Fd[i]*2),tuple(p+e*l*.8-Fd[i]*l*.75)],w,w_,mat=m,out=tuple(e),th=.7,tone=.08 if m==NK else 0)
    # 腕の外の 宝石
    for t,a,w,h in ((.55,-.2,11,20),(.68,.0,11,22),(.80,.1,9,18)):
        i=int(t*39); e=unit(A_(sd*.8,-.3,-.45)); c=AP[i]+e*(Rr(t)+8); star('chest',tuple(c-e*3),(h*1.6,w*1.6,h*1.6,w*1.6),tuple(e),tuple(-Fd[i]),d=6,wt=w_,w=.4); gem(B,'chest',GM,*c,w,h,8,tuple(e),tuple(-Fd[i])); B.WT[len(B.P)-1]=w_(B.P[-1][2])
    # 肩: ひし形の宝石と 金のとげ
    sc=A_(X+sd*230,398,14); e=unit(A_(sd*.50,-.05,.75)); star('clav'+s,tuple(sc-e*8),(62,34,78,40),tuple(e),d=18,wt=w_,w=.44); gem(B,'chest',GM,*sc,20,38,17,tuple(e)); B.WT[len(B.P)-1]=w_(B.P[-1][2])
    star('clav'+s,(X+sd*228,404,-46),(46,34,60,34),(sd*.7,0,-.7),d=10,wt=w_,w=.4)
    for P,w in (([(196,376,-10),(222,366,-20),(246,344,-34),(262,318,-50)],11),([(210,430,10),(236,452,4),(262,466,-14),(286,462,-30)],14),([(196,372,16),(206,340,6),(222,316,-10)],9),([(190,410,24),(172,440,28),(176,472,24)],10),([(150,404,20),(176,392,10),(204,396,-10)],9),([(150,420,24),(178,424,14),(206,428,-4)],9),([(170,440,20),(196,452,6),(214,474,-10)],9),([(130,440,40),(150,460,34),(160,490,30)],9),([(200,430,-60),(216,456,-74),(218,486,-86)],9)): horn(B,fl(P,sd),w,w_,out=(sd*.5,0,.8))
    for P,w in (([(120,400,34),(150,388,30),(184,392,10)],13),([(140,424,34),(172,420,24),(204,430,4)],13),([(160,446,20),(180,460,14),(200,486,6)],12),([(150,410,-50),(186,420,-60),(214,440,-60)],13)): horn(B,fl(P,sd),w,w_,mat=NK,out=(sd*.4,-.2,.8),tone=.12,th=.6)
    # 手
    h=A_(*B.N['hand'+s][1])
    for i in (1,2,3,4):
        a,b=A_(*B.N[f'f{i}a{s}'][1]),A_(*B.N[f'f{i}b{s}'][1]); e=b+(b-a)*.85+A_(0,10,-2); t=e+(b-a)*.35+A_(0,30,-14); k=h+(a-h)*.4; O_=(0,-.6,.6)
        tube(B,NK,[k,a],12,'hand'+s,.9,out=O_,n=7,seg=6,prof=[(0,.8),(.6,.9),(1,1.05)],tone=.02); tube(B,NK,[a-(b-a)*.2,(a+b)/2,b],10.5,f'f{i}a{s}',.95,out=O_,n=7,seg=7,prof=[(0,1.1),(.5,.82),(1,1.05)],tone=.06); horn(B,[tuple(b-(b-a)*.2),tuple((b+e)/2),tuple(e),tuple(t)],10.5,f'f{i}b{s}',mat=NK,out=O_,th=1.,tone=.12)
    a,b=A_(*B.N['tha'+s][1]),A_(*B.N['thb'+s][1]); tube(B,NK,[a-(b-a)*.8,a,b],12,'tha'+s,.95,out=(0,0,1),n=7,seg=7,prof=[(0,.9),(.5,1),(1,.9)],tone=.06); horn(B,[tuple(b-(b-a)*.15),tuple(b+(b-a)*.5),tuple(b+(b-a)*1.0+A_(sd*10,12,0)),tuple(b+(b-a)*1.1+A_(sd*22,30,0))],10,'thb'+s,mat=NK,out=(0,0,1),th=1.,tone=.12)
