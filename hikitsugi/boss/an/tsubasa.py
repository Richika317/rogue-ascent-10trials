# ==== 翼 ==== 腕の線にそって 小さい羽 → 中くらい → 長い風切り羽 を重ねる
WG={1:dict(arm=[(46,372),(150,350),(236,236),(316,70),(420,96),(520,220),(560,400)],tip=[(600,-90),(772,30),(886,240),(936,520),(906,800),(812,1070),(668,1290),(500,1470)],inn=[(400,1010),(330,860),(250,760),(170,690),(96,620)],z0=-120,zk=.46),
    2:dict(arm=[(46,410),(120,330),(170,90),(214,-130),(380,-110),(520,40),(600,230)],tip=[(560,-190),(716,-40),(806,190),(836,470),(816,760),(748,980),(664,1130),(540,1180)],inn=[(440,1090),(350,1010),(260,930),(180,840),(100,740)],z0=-130,zk=.40),
    3:dict(arm=[(46,440),(130,420),(210,300),(272,150),(400,150),(520,240),(570,400)],tip=[(560,20),(690,90),(742,300),(748,560),(716,800),(660,960),(600,1090),(500,1040)],inn=[(420,960),(330,860),(250,790),(170,740),(100,680)],z0=-130,zk=.44)}[AN]
AR=[V((a,b,0)) for a,b in cat2(WG['arm'],30)]; TP_=[V((a,b,0)) for a,b in cat2(WG['tip'],30)]; IN=[V((a,b,0)) for a,b in cat2(WG['inn'],20)]
wz=lambda o,y:WG['z0']-WG['zk']*max(0,o-46)-.0*y+70*sin(min(1,max(0,o)/900)*pi)*.6
def wgw(s):
    A=[f'w{c}{s}' for c in 'ABC']; return lambda P:B.cw(['chest']+A,[.35+.65*sst(30,90,abs(p.x-X))+1.0*sst(150,330,abs(p.x-X))+1.0*sst(430,760,abs(p.x-X)) for p in P])
PF=((0,.34),(.10,.60),(.32,.92),(.52,1.),(.70,.90),(.84,.60),(.94,.24),(1,.01))
NQ=V((.62,-.06,.78))
def feather(sd,s,a,b,w,mat,k,tone,bend=.10,seg=9,cut=1,th=.13,yaw=1.):
    """羽1枚: 幅広の平たい刃。外へ少しひねって 横からも羽に見せる。cut=先のさけ目"""
    d=b-a; n=V((-d.y,d.x,0)); n=n.normalized() if n.length>1 else V((1,0,0)); n=n if n.y<0 or (abs(n.y)<.2 and n.x>0) else -n; L=d.length; P=[]
    for i in range(6): t=i/5; p=a+d*t+n*(L*bend*(sin(pi*t)-.55*t*t)); P.append((X+sd*p.x,p.y,wz(p.x,p.y)+k-26*t*t*(L/600)))
    c=V((sd*NQ.x*yaw,NQ.y,NQ.z)).normalized(); W=wgw(s); lock(B,P,w,W,tone,th,lambda p:c,seg=seg,mat=mat,prof=PF,bone='wA'+s)
    if cut and L>230:
        T=tone if callable(tone) else (lambda t:tone)
        for g,u0,ln,sp in ((1,.50,.40,.75),(-1,.62,.30,.60))[:1+(int(w*7)%2)]:
            q=[V(P[0]).lerp(V(P[0]),0)]; q=[]
            for h in range(4): t=u0+ln*h/3; m=t*5; e=min(4,int(m)); p=V(P[e]).lerp(V(P[e+1]),m-e); q.append(tuple(p+V((sd*g*w*sp*(.35+.65*h/3),-L*.012*h,3))))
            lock(B,q,w*.40,W,lambda t,u0=u0,ln=ln:T(u0+ln*t)+.04,.16,lambda p:c,seg=5,mat=mat,prof=((0,.1),(.35,.9),(.6,1.),(.85,.5),(1,.01)),bone='wA'+s)
def wing(sd,s,MP,MC,MD,tp,tc,td,MB=None):
    """MP=風切り羽 MC=中 MD=根もとの小さい羽 MB=奥をふさぐ暗い羽"""
    r=random.Random(31+AN); MB=MB or MC; up=lambda i:AR[i]
    for i in range(13):     # 奥(すき間をふさぐ)
        t=i/12; a=AR[int(4+25*t)]+V((0,30,0)); e=(IN[int(20*(1-t/.5))] if t<.5 else TP_[int(30*(1-(t-.5)/.5))]); b=a.lerp(e,.80)+V((0,30,0)); feather(sd,s,a,b,I(t,[0,.5,1],[46,58,50]),MB,-64,-.16,.05,7,0)
    N=12
    for i in range(N):      # 長い風切り羽: 1枚ずつ 先が離れる
        t=i/(N-1); a=AR[int(14+16*min(1,t*1.2))]; a=V((a.x-24*t,a.y+20,0)); b=TP_[int(round(30*t))]+V((r.uniform(-10,10),(0,-74,-18,-96)[i%4]+r.uniform(-14,14),0)); feather(sd,s,a,b,I(t,[0,.35,1],[44,60,52])*r.uniform(.92,1.10),MP,-14-i*3,tp,(.15 if t<.7 else .09)+r.uniform(-.02,.02),12)
    for i in range(8): t=i/7; a=AR[int(28-24*t)]+V((0,26,0)); b=IN[int(20*t)]+V((r.uniform(-12,12),(30 if i%2 else -24),0)); feather(sd,s,a,b,I(t,[0,1],[56,42])*r.uniform(.9,1.1),MP,-36-i*3,lambda q:(tp(q) if callable(tp) else tp)-.03,.08,10)
    for lay,(ln,nn,w) in enumerate(((.60,11,50),(.42,13,42),(.27,14,34))):      # 雨おおい 3段
        for i in range(nn):
            t=(i+.5*(lay%2))/nn; a=AR[int(3+27*t)]; e=(TP_[int(30*(t-.45)/.55)] if t>.45 else IN[int(20*(1-t/.45))]); d=e-a; L=min(d.length*ln,[460,310,200][lay])*r.uniform(.84,1.18); b=a+d.normalized()*L+V((0,L*.10,0)); feather(sd,s,a+V((0,2,0)),b,w*r.uniform(.88,1.12),MC if lay<2 else MD,-4+lay*9,(tc if lay<2 else td)+r.uniform(-.05,.05),.11,8,0)
    for lay,(ln,nn,w) in enumerate(((210,9,34),(150,9,29),(96,9,24))):      # 根もとのふわふわ
        for i in range(nn): t=i/nn; a=AR[int(13*t)]+V((r.uniform(-8,8),lay*-6+10,0)); b=a+V((26+50*t+r.uniform(-16,16),ln*r.uniform(.8,1.15),0)); feather(sd,s,a,b,w,MD,8+lay*10,td+r.uniform(-.07,.06),.08,7,0)
    for i in range(15): p,q=AR[2*i],AR[min(30,2*i+3)]; d=(q-p).normalized(); n=V((d.y,-d.x,0)); n=n if n.y<0 else -n; L=r.uniform(70,104); b=p+d*L+n*(L*.36+r.uniform(-4,14)); feather(sd,s,p+n*-8,b,25,MC,14+r.uniform(0,6),tc+r.uniform(-.05,.05),.12,7,0)      # 前のふち
def wbl(sd,s,P,W,mat=None,k=20,H=.6,n=None): blade('wA'+s,[(X+sd*o,y,wz(o,y)+k+(e[0] if (e:=q[2:]) else 0)) for q in P for o,y in (q[:2],)],W,[w*H for w in W],n or (0,0,1),mat or GD,.0,wgw(s),9)
def wcrack(sd,s,P,w,col,k=30):
    """光るひび: 太さが変わり 枝分かれする"""
    r=random.Random(int(P[0][0])); L_=[(P,w)]
    for i in range(1,len(P)-1):
        a=P[i]; g=1 if i%2 else -1; L_.append(([a,(a[0]+g*r.uniform(16,30),a[1]+r.uniform(8,34)),(a[0]+g*r.uniform(30,60),a[1]+r.uniform(40,80))],w*.6))
    for P_,w_ in L_:
        if len(P_)<2: continue
        D=[]
        for a,b in zip(P_,P_[1:]):
            for h in range(3): t=h/3; D.append((a[0]+(b[0]-a[0])*t+(r.uniform(-7,7) if h else 0),a[1]+(b[1]-a[1])*t))
        D.append(P_[-1]); Q=[V((X+sd*o,y,wz(o,y)+k)) for o,y in D]; m=len(Q)-1; B.rod('wA'+s,'glow',[tuple(q) for q in Q],[(max(.4,w_*(1-i/m)**.7*(.7+.5*r.random())),1.6) for i in range(m+1)],0,5,2); q=B.P[-1]; B.P[-1]=(q[0],q[1],q[2],q[3],[lin(col)]*len(q[2]),False); B.WT[len(B.P)-1]=wgw(s)(q[2]); B.keep.add(len(B.P)-1)
def claw(sd,s,P,w,mat=None,k=30,H=.42): wbl(sd,s,P,[w*.30,w*.8,w,w*.72,w*.36,.4],mat,k,H)
for sd,s in ((-1,'R'),(1,'L')):
    if AN==1:
        wing(sd,s,'r_anQ','r_anP','r_anP',lambda t:-.30+.52*sst(.20,.92,t),-.04,-.10); a=WG['arm']
        claw(sd,s,[(196,250),(250,170),(300,70),(312,-20),(276,-110)],34,AK,34); claw(sd,s,[(206,214),(250,150),(330,120),(420,140),(500,214)],21); claw(sd,s,[(250,196),(292,110),(318,20),(300,-60)],10,k=48); claw(sd,s,[(150,350),(196,300),(214,240),(196,160)],22); claw(sd,s,[(110,360),(146,320),(152,262),(130,214)],17); claw(sd,s,[(70,370),(130,356),(200,310)],12)
        for P,w in (([(470,60),(500,150),(470,220),(520,300),(490,380)],5.),([(520,120),(560,230),(610,300)],4.),([(150,440),(190,500),(170,560),(200,640)],4.),([(110,420),(140,450),(120,520)],3.),([(620,420),(660,520),(700,600)],3.4)): wcrack(sd,s,P,w,'#ff2a44')
    elif AN==2:
        wing(sd,s,'r_anX','r_anP',HA_,lambda t:-.30+.46*sst(.30,.98,t),.0,-.20,'r_anP')
        claw(sd,s,[(110,60),(170,10),(216,-80),(222,-160),(176,-236)],30); claw(sd,s,[(196,-60),(260,-120),(350,-110),(430,-40)],24); claw(sd,s,[(330,-120),(420,-70),(500,-60),(560,-150)],24); claw(sd,s,[(440,-60),(530,-10),(610,40),(690,10)],22); claw(sd,s,[(520,-20),(590,60),(620,150)],18)
        for P in ([(300,-110),(322,-50),(306,40)],[(400,-60),(424,10),(410,110)],[(520,0),(530,60),(506,140)]): claw(sd,s,P,13)
        for ox,oy,nn_ in ((330,-40,9),(470,20,12)):      # 鎖と星
            for h in range(nn_): B.rod('wB'+s,GD,[(X+sd*ox,oy+h*20+g,wz(ox,oy)+40) for g in (0,4,9,13)],[(1.,1.),(3.6,2.2),(3.6,2.2),(1.,1.)],0,5,1)
            e=oy+nn_*20+30; claw(sd,s,[(ox,e-46),(ox,e),(ox,e+66)],10,k=40); claw(sd,s,[(ox-24,e),(ox,e),(ox+24,e)],7,k=40)
        for a_ in range(0,360,45): q=radians(a_); L=(62 if a_%90==0 else 30); wbl(sd,s,[(222,300),(222+cos(q)*L*.4,300+sin(q)*L*.4),(222+cos(q)*L,300+sin(q)*L)],[11,7,.4],k=34)
        for i in range(9): q=radians(-150+i*38); wbl(sd,s,[(70,420),(70+cos(q)*20,420+sin(q)*30),(70+cos(q)*44,420+sin(q)*62)],[9,7,.4],k=30)
        for P,w in (([(420,120),(470,170),(440,220),(500,270)],5.),([(560,240),(610,300),(590,360)],5.),([(250,560),(320,520),(300,600),(400,560)],4.),([(360,820),(430,900),(420,960),(500,1040)],4.)): wcrack(sd,s,P,w,'#b04cff')
    elif sd<0:
        wing(sd,s,'r_anW','r_anW','r_anW',lambda t:.02-.14*sst(.4,1,t),.06,.02)
        wbl(sd,s,[(150,360),(220,250),(276,140),(270,60),(214,0)],[8,22,24,14,.4],k=30); wbl(sd,s,[(260,150),(340,130),(420,170)],[12,10,.4],k=28); wbl(sd,s,[(120,420),(150,360),(136,310)],[9,7,.4],k=28)
        for a_ in range(0,360,45): q=radians(a_); L=(62 if a_%90==0 else 30); wbl(sd,s,[(300,330),(300+cos(q)*L*.4,330+sin(q)*L*.4),(300+cos(q)*L,330+sin(q)*L*(1.5 if a_==90 else 1))],[9,6,.4],k=36)
        for t in range(0,30,3): p,q=AR[min(29,15+t//2)],TP_[t]; m=p.lerp(q,.45),p.lerp(q,.72),p.lerp(q,.96); wbl(sd,s,[(v.x,v.y) for v in m],[2.6,2.4,.4],k=6)
    else:
        wing(sd,s,'r_anP','r_anP',KU,lambda t:.02-.16*sst(.3,1,t),-.04,.02)
        wbl(sd,s,[(150,360),(220,250),(276,140),(266,40),(200,-30)],[8,24,26,15,.4],'r_anP',30); wbl(sd,s,[(270,140),(360,90),(440,60)],[14,11,.4],'r_anP',28); wbl(sd,s,[(120,420),(150,360),(134,300)],[10,8,.4],KU,28)
        for P,w in (([(120,470),(170,520),(150,570),(220,600),(200,680)],4.),([(230,420),(280,470),(260,540),(330,580),(320,660)],4.4),([(330,300),(380,340),(360,400),(430,440)],4.),([(420,240),(500,270),(560,330)],5.),([(400,560),(460,620),(450,700)],3.6),([(520,460),(580,520),(570,620),(620,700)],3.6)): wcrack(sd,s,P,w,'#ff3420')
print('翼まで',len(B.P))
