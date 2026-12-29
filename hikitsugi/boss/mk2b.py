# 腕・肩・脚・冠・光輪
rr=random.Random(4)
def tube(bone,mat,ax,r,yt,yb,off,wt,nu=30,nv=9,tone=None,trim=(1,1),tw_=2.4,bump=None,rz_=1.):
    """体をつつむ筒: ax(y)=(x,z) r(y) yt/yb(角度: 0=前 90=外 180=うしろ 270=内)"""
    def f(u,v):
        a=2*pi*u; d=degrees(a)%360; y0,y1=yt(d),yb(d); y=y0+(y1-y0)*v; x,z=ax(y); R=r(y)+off+(bump(d,v) if bump else 0); sg=1 if x>=X else -1; n=V((sg*sin(a),0,cos(a))); return V((x+sg*sin(a)*R,y,z+cos(a)*R*rz_)),n
    B.sheet(bone,mat,f,nu,nv,3,0,0,tone or (lambda u,v:0),True,cu=True); B.WT[len(B.P)-1]=wt(B.P[-1][2])
    for k,v in zip(trim,(0,1)):
        if not k: continue
        Q=[f(i/44,v) for i in range(45)]; B.rod(bone,GD,[tuple(p+n*1.2) for p,n in Q],[(tw_*k,tw_*k*1.25)]*45,.04,5,1); B.WT[len(B.P)-1]=wt(B.P[-1][2])
    return f
I4=lambda *a:(lambda d:I(d,[0,90,180,270,360],[*a,a[0]]))
def sm4(a,b,c,d_):      # なめらかな 4方向
    return lambda d:(lambda t,p,q:p+(q-p)*(1-cos(pi*t))/2)((d%90)/90,(a,b,c,d_)[int(d//90)%4],(a,b,c,d_)[(int(d//90)+1)%4])
# ==== 脚 ====
lxf=lambda y:I(y,[772,900,1030,1150,1250,1340,1400,1500],[54,71,85,95,101,111,114,126]); lz=lambda y:I(y,[772,900,1000,1030,1080,1150,1250,1350,1480],[4,10,14,14,2,-10,-16,-22,-10]); lr=lambda y:I(y,[772,900,960,1000,1030,1080,1130,1180,1250,1330,1400],[57,49,43,41,39,38,41,37,27,24,28])
for sd,s in ((-1,'R'),(1,'L')):
    ax=lambda y,sd=sd:(X+sd*lxf(y),lz(y)); lw=lambda P,s=s:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[985,1060,1330,1385,1455,1472],[0,1,1,2,2,2.6])) if p.z>-4 or p.y<1400 else 2. for p in P])
    st=lambda u,v:.05*sin(u*13)-.04+(.13 if abs(u-.02)<.02 else 0)
    tube('leg'+s,WH,ax,lr,sm4(888,838,900,942),lambda d:1002,4.5,lw,tone=st,trim=(1.3,0),tw_=2.6)
    F_=lambda d,off,yy,sd=sd:V((X+sd*(lxf(yy)+sin(radians(d))*(lr(yy)+off)),yy,lz(yy)+cos(radians(d))*(lr(yy)+off)))
    Q=[F_(d,3,I(d,[-110,-60,0,60,110],[862,850,812,782,766])) for d in np.linspace(-110,110,30)]; B.rod('leg'+s,GD,[tuple(p) for p in Q],[(3.4,2.4)]*30,.04,5,1); B.WT[len(B.P)-1]=lw(B.P[-1][2])
    tube('shin'+s,WH,ax,lr,lambda d:I(min(d,360-d),[0,26,60,110,180],[1156,1128,1096,1082,1086]),lambda d:1326,4.5,lw,nv=14,tone=st,trim=(1.,0),tw_=2.6,bump=lambda d,v:3*max(0,1-abs(min(d,360-d))/26)*(1-v))
    fl=lambda x,y,k=0,sd=sd:V((x,y,lz(y)+(lr(y)+5+k)*max(0,1-min(1,abs(((x-X)*sd-lxf(y))/(lr(y)+7)))**2.2)**.5)); lx_=lambda P:P; Kl=dict(wt=lw,sd=sd)
    # ひざ: 金の星の板
    kf=lambda x,y,sd=sd:V((x,y,I(y,[940,1000,1040,1100,1130],[56,66,72,56,46])-(((x-X)*sd-86)/44)**2*34))
    for P,m_,h_,b_,d_ in (([(400,1018),(415,992),(430,985),(462,994),(468,1018),(429,1060)],WH,8,18,2),
        ([(393,945),(404,962),(415,988),(410,1004),(402,1016),(396,1030),(408,1040),(428,1061),(449,1040),(463,1028),(452,1052),(442,1085),(419,1126),(410,1088),(398,1050),(390,1015),(396,985)],GD,10,8,6),
        ([(443,950),(450,975),(462,996),(470,1000),(480,985),(493,958),(486,985),(478,1008),(491,1032),(475,1044),(461,1064),(462,1040),(466,1020),(457,1003),(444,1003),(432,1028),(430,1040),(427,1012),(414,992),(430,980)],GD,12,8,8)): plt8(B,'shin'+s,m_,P,kf,h_,b_,d_,14,**Kl)
    k=len(B.P); star('shin'+s,(X+sd*(86+50),1046,8),(58,50,72,34),(sd,0,.0),d=17); star('shin'+s,(X+sd*(88),1086,-46),(44,44,58,44),(0,0,-1),d=16); star('shin'+s,(X+sd*(86-42),1046,6),(36,34,46,34),(-sd,0,0),d=10); fix(B,'shin'+s,k)
    k=len(B.P)
    for zz,y0,y1 in ((40,1000,962),(-24,1004,966)): spk('leg'+s,(X+sd*132,y0+30,zz*.6),(X+sd*134,y1-6,zz),11,8,n=(sd,0,0),mid=.35)
    fix(B,'shin'+s,k)
    for P,w in (([(388,1112),(402,1150),(396,1185),(410,1215)],2.),([(450,1106),(436,1150),(444,1180),(430,1216)],2.)): glr('shin'+s,P,fl,w,lw,sd=sd,k=1.5)
    for a0,P in ((95,[(1110,0),(1150,12),(1200,4),(1250,10)]),(150,[(1100,0),(1140,-10),(1190,2)]),(200,[(1100,0),(1150,8),(1200,-2)])): Q=[F_(a0+e_.y,6,e_.x) for e_ in cat([(y,d,0) for y,d in P],14)]; B.rod('shin'+s,GD,[tuple(p) for p in Q],[(2*(1-i/16),)*2 for i in range(len(Q))],.04,5,1); fix(B,'shin'+s,len(B.P)-1)
    # 足首: 金の星
    cxk=X+sd*112; af=lambda x,y,sd=sd:V((x,y,20-(((x-X)*sd-112)/50)**2*32)); Ka=dict(wt=lambda P,s=s:rigid(B,'shin'+s,len(P)),sd=sd)
    plt8(B,'shin'+s,GD,[(404,1273),(410,1294),(416,1311),(432,1291),(450,1280),(441,1305),(426,1326),(436,1350),(455,1375),(430,1363),(411,1343),(400,1331),(386,1346),(366,1368),(342,1370),(364,1352),(379,1328),(373,1300),(364,1274),(379,1290),(391,1311),(398,1291)],af,13,9,2,14,**Ka)
    ab=lambda x,y,sd=sd:V((x,y,-50+(((x-X)*sd-112)/50)**2*28)); plt8(B,'shin'+s,GD,[(404,1273),(410,1294),(416,1311),(432,1291),(450,1280),(441,1305),(426,1326),(436,1350),(455,1375),(430,1363),(411,1343),(400,1331),(386,1346),(366,1368),(342,1370),(364,1352),(379,1328),(373,1300),(364,1274),(379,1290),(391,1311),(398,1291)],ab,13,9,2,14,out=(0,0,-1),**Ka)
    k=len(B.P)
    for g in (1,-1): star('shin'+s,(X+sd*112+g*34,1326,-16),(38,32,38,32),(g,0,0),d=14)
    fix(B,'shin'+s,k)
    # くつ: 前は 稜線の通った ひし形の先, うしろは かかと
    dirx=lambda z:112+(z+20)*.17; st_=[(-26,1384,1442,1482,25),(4,1394,1454,1498,33),(34,1410,1462,1502,38),(62,1434,1472,1503,36),(88,1463,1483,1503,22),(112,1493,1498,1503,2)]      # 甲と つま先を 厚く(12/29 輪かくの重ね: 横2面とも 甲が低い。長さは絵と同じだった)
    sec=lambda z,yt,ys,yb,w:[(X+sd*dirx(z),yt,z),(X+sd*(dirx(z)+w),ys,z-6),(X+sd*(dirx(z)-w),ys,z-6),(X+sd*(dirx(z)+w*.80),yb,z-4),(X+sd*(dirx(z)-w*.80),yb,z-4)]
    vs=[];fs=[];cs=[]; Rg=[[V(p) for p in (lambda q:(q[0],q[1],q[3],q[4],q[2]))(sec(*a_))] for a_ in st_]; T=[(Rg[i][j],Rg[i][(j+1)%5],Rg[i+1][(j+1)%5],Rg[i+1][j]) for i in range(len(Rg)-1) for j in range(5)]+[tuple(Rg[0])]
    for t in T:
        m_=sum(t,V((0,0,0)))/len(t); n_q=(t[2]-t[0]).cross(t[-1]-t[1]) if len(t)==4 else V((0,0,-1)); c2=(lambda q:V((X+sd*dirx(m_.z),q,m_.z)))(I(m_.z,[-26,4,34,62,88,112],[1438,1450,1462,1474,1487,1499.5])); 
        if len(t)==5: n_q=(t[1]-t[0]).cross(t[2]-t[0]); c2=m_+V((0,0,9))
        t=t if n_q.dot(m_-c2)>0 else t[::-1]; k=len(vs); vs+=t; fs.append(tuple(range(k,k+len(t)))); cs+=[(1.,.52,.5)]*len(t)
    B.put('foot'+s,WH,vs,fs,cs,False,lw(vs)); B.keep.add(len(B.P)-1)
    for z,yt,ys,yb,w in ((14,1397,1455,1498,35.5),(47,1421,1466,1502,39)):
        q0,q1,q2=[V(p) for p in ((X+sd*dirx(z),yt,z),(X+sd*(dirx(z)+w),ys,z-6),(X+sd*(dirx(z)-w),ys,z-6))]; o_=V((0,-1.5,1.5)); B.rod('foot'+s,GD,[tuple(q1+o_*.4),tuple(q1.lerp(q0,.5)+o_),tuple(q0+o_),tuple(q2.lerp(q0,.5)+o_),tuple(q2+o_*.4)],[(2.6,3.6)]*5,.04,5,1); B.WT[len(B.P)-1]=lw(B.P[-1][2])
    tri_flat('foot'+s,WH,[(X+sd*(108+a),y,z) for a,y,z in ((-17,1392,-30),(17,1392,-30),(-19,1420,-62),(19,1420,-62),(-12,1502,-60),(12,1502,-60),(-12,1502,-34),(12,1502,-34),(-20,1440,-24),(20,1440,-24))],-.03); 
    for g in (1,-1): spk('foot'+s,(X+sd*112+g*24,1420,-34),(X+sd*112+g*38,1384,-44),9,7,mat=WH,n=(g,0,0),mid=.4)
print('脚まで',len(B.P))
# ==== 腕 ====
A0,A1,A2=[V(p) for p in (SHO,ELB,WRI)]
for sd,s in ((-1,'R'),(1,'L')):
    M_=lambda p,sd=sd:V((X+sd*p.x,p.y,p.z)); ja=lambda P,s=s:B.cw(['arm'+s,'fore'+s,'hand'+s],[float(np.interp(p.y,[575,635,742,770],[0,1,1,2])) for p in P])
    def lim(P0,P1,R,t0,t1,rag,sd=sd):       # 腕の筒。t0,t1 は角度(0=外)ごとの はし
        axv=(P1-P0).normalized(); ou=V((1,0,0)); ou=(ou-axv*ou.dot(axv)).normalized(); zz=V((0,0,1)); zz=(zz-axv*zz.dot(axv)).normalized()
        def f(u,v): a=2*pi*u; d=degrees(a); q0,q1=t0(d),t1(d); t=q0+(q1-q0)*v; r=R(t)+rag(a,t); n=ou*cos(a)+zz*sin(a); return M_(P0.lerp(P1,t)+n*r),V((sd*n.x,n.y,n.z))
        return f
    def put(f,bone,mat,nu,nv,tone,tr=(0,0),w=2.4):
        B.sheet(bone,mat,f,nu,nv,2.4,0,0,tone,True,cu=True); B.WT[len(B.P)-1]=ja(B.P[-1][2])
        for k,v in zip(tr,(0,1)):
            if k: Q=[f(i/40,v) for i in range(41)]; B.rod(bone,GD,[tuple(p+n*1.) for p,n in Q],[(w*k,w*k*1.3)]*41,.04,5,1); B.WT[len(B.P)-1]=ja(B.P[-1][2])
    wr=lambda a,t:2.6*sin(t*46+2.4*sin(a*2))+1.4*sin(t*83+a*3)
    put(lim(A0,A1,lambda t:I(t,[0,.3,.6,1.05],[29,29,28,26]),lambda d:.30,lambda d:1.06,wr),'arm'+s,BK,34,40,lambda u,v:.10*sin(v*36+2.4*sin(u*12.6))-.02)
    put(lim(A1,A2,lambda t:I(t,[0,.5,1],[25,22,17]),lambda d:-.08,lambda d:1.02,wr),'fore'+s,BK,30,26,lambda u,v:.08*sin(v*30+2*sin(u*12.6))-.03)
    put(lim(A0,A1,lambda t:I(t,[0,.3,.62],[35,36,35]),lambda d:.02,lambda d:.50+.10*cos(radians(d-150))**2,lambda a,t:0),'arm'+s,WH,28,8,lambda u,v:.03*sin(u*19),(0,1.5))
    # こて(白): 外がわは ひじの上まで
    ge=lambda d:(lambda c:-.34+.32*(1-c))(max(0,cos(radians(d)))**3)+.02*(1-cos(radians(d*2)))
    GA=122; tE=lambda d:.93-.10*max(0,abs(d)-80)/42
    def lim2(R,rag):
        axv=(A2-A1).normalized(); ou=V((1,0,0)); ou=(ou-axv*ou.dot(axv)).normalized(); zz=V((0,0,1)); zz=(zz-axv*zz.dot(axv)).normalized()
        def f(u,v): d=-GA+2*GA*u; a=radians(d); q0,q1=ge(d),tE(d); t=q0+(q1-q0)*v; r=R(t)+rag(a,t); n=ou*cos(a)+zz*sin(a); return M_(A1.lerp(A2,t)+n*r+ou*I(t,[-.34,0,.3,.7,1.],[4,9,12,10,7])),V((sd*n.x,n.y,n.z))
        return f
    fG=lim2(lambda t:I(t,[-.34,-.05,.2,.5,.8,1.],[27,31,32,29,24,22]),lambda a,t:2.5*max(0,cos(a))**6)
    B.sheet('fore'+s,WH,fG,34,14,2.4,0,0,lambda u,v:.05*sin(u*25)+.03,True); B.WT[len(B.P)-1]=ja(B.P[-1][2])
    for Q in ([fG(0,v)[0] for v in np.linspace(1,0,12)]+[fG(u,0)[0] for u in np.linspace(0,1,30)][1:]+[fG(1,v)[0] for v in np.linspace(0,1,12)][1:],): B.rod('fore'+s,GD,[tuple(p) for p in Q],[(3.4,4.2)]*len(Q),.04,5,1); B.WT[len(B.P)-1]=ja(B.P[-1][2])
    G=lambda d,t,k=2:(lambda d:(lambda q:q[0]+q[1]*k)(fG((d+GA)/(2*GA),min(1,max(0,(t-ge(d))/(tE(d)-ge(d)))))))(max(-GA,min(GA,(d+180)%360-180)))
    for P,w in (([(0,-.28),(30,-.10),(62,.0),(80,.12),(58,.24),(74,.40),(60,.52)],4.),([(0,-.28),(-30,-.10),(-62,.0),(-80,.12),(-58,.24),(-74,.40),(-60,.52)],4.),([(80,.12),(40,.20),(14,.36),(0,.56)],3.4),([(-80,.12),(-40,.20),(-14,.36),(0,.56)],3.4),([(100,.02),(120,.2),(104,.4),(130,.55),(110,.7)],3.2),([(-100,.02),(-120,.2),(-104,.4),(-130,.55),(-110,.7)],3.2)):
        Q=[G(p.x,p.y,1.5) for p in cat([(a,b,0) for a,b in P],22)]; B.rod('fore'+s,GD,[tuple(q) for q in Q],[(w*I(i/22,[0,.2,.7,1],[.5,1,.8,.12]),)*2 for i in range(len(Q))],.05,5,1); fix(B,'fore'+s,len(B.P)-1)
    k=len(B.P); e=G(0,-.30,0); spk('fore'+s,e+V((-sd*4,44,0)),e+V((sd*2,-34,-8)),13,8,n=(sd,0,0),mid=.4); 
    for d_ in (55,-55): e=G(d_,-.02,0); spk('fore'+s,e+V((0,20,0)),e+V((sd*3,-24,0)),9,7,n=(sd*.6,0,sin(radians(d_))),mid=.4)
    for d_ in (0,60,120,180,240,300): e=G(d_,.86,0); c=M_(A1.lerp(A2,.86))+V((sd*5,0,0)); o=(e-c); o.y=0; o=o.normalized(); spk('fore'+s,c+o*19+V((0,16,0)),c+o*(43 if d_ in (0,60,300) else 32)+V((0,-14 if d_ in (0,60,300) else -4,0)),11,8,n=o.cross(V((0,1,0))),mid=.35)
    fix(B,'fore'+s,k)
    cu=lim(A1,A2,lambda t:I(t,[.80,.9,1.0],[24,27,23]),lambda d:.82,lambda d:.98+.05*max(0,cos(radians(d))),lambda a,t:1.5*cos(a*6)); put(cu,'fore'+s,GD,30,5,lambda u,v:.03*sin(u*38))
    # 手: 黒紫の爪
    k=len(B.P); fingers(B,s,sd,HN,(246,816,-40),.86,7.); 
    for i,(z,l) in enumerate(((27,1.),(9,1.1),(-9,1.04),(-26,.88)),1):
        for yy,b in ((818,'a'),(850,'b')): spk(f'f{i}{b}{s}',(X+sd*(250 if b=='a' else 248),yy+16*l,z-40),(X+sd*(261 if b=='a' else 259),yy-8,z-40),7,6,mat=HN,n=(0,0,1),mid=.35,tone=.08)
    for i in range(3): tri_flat('hand'+s,HN if i else HN,[(X+sd*x,y+i*17,z) for x,y,z in ((250,776,-6-3*i),(250,776,-72+3*i),(262,790,-39),(248,806,-10),(248,806,-68),(238,782,-8),(238,782,-70))],.03*i)
    bk=lambda z,y,sd=sd:V((X+sd*(I(y,[752,780,816],[243,252,254])-((z+39)/40)**2*12),y,z)); mpz=lambda x,y:(x-485-39+0,y)
    plt8(B,'hand'+s,WH,[(500,756),(548,756),(552,790),(541,812),(524,836),(508,812),(500,790)],bk,8,10,2,8,out=(sd,0,0),mp=mpz,wt=lambda P,s=s:rigid(B,'hand'+s,len(P))); Q=[bk(z-485-39,y) for z,y in ((499,756),(499,790),(508,813),(524,838),(541,813),(553,790),(549,756))]; B.rod('hand'+s,GD,[tuple(q+V((sd*2,0,0))) for q in Q],[(2.8,2.8)]*7,.04,5,1); fix(B,'hand'+s,len(B.P)-1)
print('腕まで',len(B.P))
# ==== 肩 ====
for sd,s in ((-1,'R'),(1,'L')):
    ws_=lambda P,s=s:np.stack([EY[ix['clav'+s]]*(1-t)+EY[ix['arm'+s]]*t for t in [.62*sst(400,500,p.y) for p in P]]); zc_=-40
    def shell(mat,y0,r0,yin,yout,r1,cx=100,rag=0,pw=2.,tone=lambda u,v:0,tr=3.2,sd=sd):
        def f(u,v):
            a=radians(-118+236*u); c=max(0,cos(a)); y1=yin+(yout-yin)*c**pw; y=y0+(y1-y0)*v; k=v**.62; rx_=r0+(r1*(1+.16*c**6)-r0)*k; rz1=r0+(r1*.80-r0)*k; n=V((sd*cos(a),-.6*(1-v),-sin(a))); return V((X+sd*(cx+cos(a)*rx_),y,zc_-sin(a)*rz1)),n
        B.sheet('clav'+s,mat,f,34,8,3,0,0,tone,True); B.WT[len(B.P)-1]=ws_(B.P[-1][2])
        for v,w in ((1,tr),): Q=[f(i/44,v) for i in range(45)]; B.rod('clav'+s,GD,[tuple(p) for p,_ in Q],[(w,w*1.5)]*45,.04,5,1); B.WT[len(B.P)-1]=ws_(B.P[-1][2])
        return f
    shell(BK,452,40,474,522,88,tone=lambda u,v:.06*sin(u*30)-.02,tr=2.4); f2=shell(WH,430,36,452,480,80,tone=lambda u,v:.05*sin(u*20)+.02,tr=3.6); f1=shell(WH,396,8,436,440,64,tone=lambda u,v:.05*sin(u*24)+.03,tr=3.)
    k=len(B.P)
    for u0,L,yy in ((.5,46,0),(.32,34,2),(.68,34,2),(.16,30,3),(.84,30,3)): p,n=f1(u0,.92); n=V((n.x,0,n.z)).normalized(); spk('clav'+s,p-n*14+V((0,2+yy,0)),p+n*L+V((0,-8 if u0==.5 else -3,0)),14,9,n=(0,-1,0),mid=.35)
    for u0 in (.22,.38,.5,.62,.78):
        Q=[(lambda q:q[0]+q[1].normalized()*2)(f1(u0+.05*sin(v*7+u0*20),v)) for v in np.linspace(.25,1,12)]; B.rod('clav'+s,GD,[tuple(q) for q in Q],[(2.8,2.8)]*12,.05,5,1)
        Q=[(lambda q:q[0]+q[1].normalized()*2)(f2(u0+.06+.04*sin(v*8+u0*9),v)) for v in np.linspace(.45,1,10)]; B.rod('clav'+s,GD,[tuple(q) for q in Q],[(1.9,1.9)]*10,.05,5,1)
    for u0,v0,R_ in ((.5,.55,(26,30,34,30)),(.24,.62,(20,22,28,22)),(.76,.62,(20,22,28,22))): p,n=f1(u0,v0); star('clav'+s,p+n.normalized()*3,R_,n,d=10)
    p=f2(.5,1.)[0]; spk('clav'+s,p+V((-sd*16,-12,0)),p+V((sd*26,6,0)),13,8,n=(0,-1,0)); p=f2(.5,1.)[0]
    # 立ち上がる 金の ひれ
    o=lambda a,y,z,sd=sd:V((X+sd*a,y,z))
    fz=lambda x,y,sd=sd:V((x,y,I(y,[305,350,400,440],[-34,-4,34,54])-(((x-X)*sd-88)/40)**2*10)); 
    plt8(B,'clav'+s,GD,[(393,307),(412,330),(431,357),(440,384),(446,410),(449,432),(436,447),(424,436),(420,418),(408,404),(397,396),(404,380),(408,362),(404,336)],fz,9,9,0,8,sd=sd,wt=ws_)
    tri_flat('clav'+s,GD,[o(116,318,-46),o(100,340,-22),o(76,378,2),o(70,428,24),o(104,398,16),o(98,408,-84),o(108,366,-66),o(72,408,-70)],.08)
    fix(B,'clav'+s,k)
    # 肩の前の 金の飾り(絵の線)
    sf=lambda x,y,sd=sd:V((x,y,40-(((x-X)*sd-104)/84)**2*52-((y-430)/60)**2*6)); plt8(B,'clav'+s,GD,[(331,425),(352,426),(378,418),(386,404),(402,398),(426,402),(436,414),(441,426),(456,426),(440,433),(426,441),(414,460),(402,446),(397,433),(380,432),(356,438),(341,433)],sf,12,9,4,12,sd=sd,wt=ws_)
# ==== かんむり ====
k=len(B.P)
spk('head',(X,250,46),(X,200,28),7.5,6,mid=.35)
for sd in (-1,1):
    o=lambda x,y,z,sd=sd:V((X+sd*(512-x),y,z)); hz_=-26
    tri_flat('head',GD,[o(484,176,hz_-1),o(474,215,hz_+4),o(476,222,hz_-4),o(456,264,hz_+6),o(469,262,hz_+6),o(457,266,hz_-7),o(470,262,hz_-6),o(464,222,hz_)])
    for a,b,w in (((458,258,hz_+4),(430,292,hz_+20),8),((464,258,hz_+4),(470,292,hz_+26),7),((458,258,hz_-4),(436,288,hz_-34),8),((466,258,hz_),(484,250,hz_+30),5)): spk('head',o(*a),o(*b),w,6,n=(sd,-.3,0),mid=.35)
    for y,g in ((200,1),(214,-1),(228,1),(240,-1),(250,1)): x=484-(y-176)*.33; spk('head',o(x,y+3,hz_),o(x+g*9,y-5,hz_),2.6,2.2)
    for y,g in ((202,1),(222,-1)): spk('head',V((X,y,30)),V((X+sd*8,y-5,28)),2.6,2.2)
    Q=[o(I(t,[0,.35,.7,1],[511,494,476,462]),I(t,[0,.35,.7,1],[236,238,248,262]),I(t,[0,.35,.7,1],[44,36,14,-16])) for t in np.linspace(0,1,14)]; B.rod('head',GD,[tuple(q) for q in Q],[(2.6,3.4)]*14,.04,5,1)
    spk('head',o(498,238,40),o(500,226,42),3.4,3); spk('head',o(486,242,30),o(486,228,28),3.4,3)
    Q=[V((X+sd*sin(a)*56,262+8*sin(a*3),-28+cos(a)*56)) for a in np.linspace(1.6,2.9,14)]; B.rod('head',GD,[tuple(q) for q in Q],[(2.4,3.)]*14,.04,5,1)
spk('head',(X,262,-92),(X,206,-78),6.5,5,mid=.35); 
for q_ in range(k,len(B.P)):      # 頭に合わせて冠も大きく(目の高さを中心に)
    a_=B.P[q_]; B.P[q_]=(a_[0],a_[1],[V((X+(v.x-X)*1.12,316+(v.y-316)*1.12,-20+(v.z+20)*1.12)) for v in a_[2]],a_[3],a_[4],a_[5])
fix(B,'head',k)
# ==== 光輪 ====
HZ_=lambda x,y=0:-40-((x-X)/250)**2*92
def dbl(P,h,bev,sd=-1,mir=False):
    for g in (1,-1): plt8(B,'halo',GD,mirh(P) if mir else P,lambda x,y:V((x,y,HZ_(x))),h,bev,3,3,out=(0,0,g),sd=sd,ed=.12)
dbl([(512,8),(505,34),(500,60),(498,84),(486,97),(497,108),(502,122),(505,140),(505,156),(512,177)],13,11,mir=True)
R0=lambda a:(X+sin(a)*189,307-cos(a)*189); R1_=lambda a:(X+sin(a)*140,287-cos(a)*140); aa=np.linspace(-.90,.90,31); T=[]
for g in (1,-1):
    vs=[];fs=[];cs=[]
    for a in aa:
        p,q=R0(a),R1_(a*.94/1.0); m1=(p[0]*.86+q[0]*.14,p[1]*.86+q[1]*.14); m2=(p[0]*.30+q[0]*.70,p[1]*.30+q[1]*.70)
        for (x,y),d in ((p,0),(m1,9),(m2,9),(q,1)): vs.append(V((x,y,HZ_(x)+g*(d+1))))
        cs+=[(1.,.62,.5),(1.,.56,.5),(1.,.50,.5),(1.,.40,.5)]
    for i in range(len(aa)-1):
        for j in range(3): t=(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4); n_q=(vs[t[1]]-vs[t[0]]).cross(vs[t[2]]-vs[t[0]]); fs.append(t if n_q.z*g>0 else t[::-1])
    V2=[];F2=[];C2=[]
    for t in fs: k=len(V2); V2+=[vs[i] for i in t]; C2+=[cs[i] for i in t]; F2.append((k,k+1,k+2,k+3))
    B.put('halo',GD,V2,F2,C2,False,rigid(B,'halo',len(V2))); B.keep.add(len(B.P)-1)
for sd in (-1,1):
    dbl([(262,150),(308,165),(350,177),(368,184),(398,206),(425,226),(424,237),(410,228),(393,226),(382,238),(379,247),(387,253),(379,262),(384,280),(381,301),(370,288),(361,264),(352,253),(357,240),(352,225),(334,204),(300,184),(280,170)],14,12,sd=sd)
    for x,y,a,b in ((300,163,-6,-10),(330,172,4,-11),(352,177,-3,-10),(290,178,-2,16),(312,194,4,18),(330,205,-6,14),(405,228,-2,12),(388,240,9,-3),(384,270,9,-2),(362,272,-10,2),(466,122,-2,-12),(492,114,-2,-10),(424,140,-6,-9)): p=V((X+sd*(512-x),y,HZ_(x))); (lambda d:spk('halo',p-d*.75,p+d,5,4.2,mid=.32))(V((sd*-a,b,0)))
    for y,l in ((44,7),(56,8),(70,11),(82,12)): w_=I(y,[8,34,60,84],[0,7,12,14]); spk('halo',(X+sd*(w_-3),y+3,-40),(X+sd*(w_+l),y-3,-40),3.4,3,mid=.25)
    spk('halo',(X+sd*6,152,-40),(X+sd*16,155,-40),4,3)
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
