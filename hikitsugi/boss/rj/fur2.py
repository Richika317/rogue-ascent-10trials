# ==== 毛: 毛先が細く分かれる「束」を, 流れの線にそって重ねる ====
rm=random.Random(11); W_FR,W_PU=FR,PU
def clump(P,w,wt,tone,ctr,mat,n=3,seg=11,th=.22,spread=.5,bone='neck2',split=.5,hook=0.,tipmat=None):
    """幅の広い一枚の毛束 + 途中で そっと分かれて外へ反る毛先。hook: 毛先が横へ反る向きと強さ"""
    P=[V(p) for p in P]; L=sum((P[i+1]-P[i]).length for i in range(len(P)-1)); d=(P[-1]-P[0]).normalized(); o=ctr((P[0]+P[-1])/2); o=o-d*o.dot(d); o=o.normalized() if o.length>1e-3 else V((0,0,1)); s=d.cross(o); C_=cat([tuple(p) for p in P],16); C_=[p+s*L*hook*(max(0,i/16-.35)/.65)**2 for i,p in enumerate(C_)]
    tf=lambda t:tone-.13*(1-min(1,t*2.6))+.06*sst(.35,.8,t)
    lock(B,[tuple(p) for p in C_[::2]],w,wt,tf,th,ctr,seg=seg,mat=mat,prof=((0,.04),(.08,.48),(.22,.92),(.38,1.),(.56,.86),(.74,.54),(.88,.22),(1,.01)),bone=bone)
    for k in range(1,n):
        g=(1 if (k%2)==(hook>=0) else -1); st=int(16*split*rm.uniform(.62,.95)); l=rm.uniform(.84,.99); m=16-st; e_=max(2,int(m*l)); N=[]
        for i in range(max(0,st-3),st+e_+1): u=max(0,(i-st)/m); N.append(C_[min(16,i)]+s*w*g*(.16+spread*1.9*u**1.35)-o*w*(.24-.20*u)+s*L*g*.05*u*u)
        lock(B,[tuple(p) for p in N[::max(1,len(N)//5)]],w*rm.uniform(.42,.56),wt,lambda t:tone+rm.uniform(-.02,.02)-.07+.09*t,th*1.2,ctr,seg=max(6,seg-4),mat=tipmat or mat,prof=((0,.01),(.20,.34),(.42,.86),(.56,1.),(.74,.70),(.89,.28),(1,.01)),bone=bone)
def ringw(f):
    def g(P):
        n=len(P)//6
        if n*6!=len(P): return f(P)
        M=[sum((V(p) for p in P[6*i:6*i+6]),V((0,0,0)))/6 for i in range(n)]; return np.repeat(np.asarray(f(M)),6,0)
    return g
MB=[[np.array(tuple(B.N[f'mn{k}{c}'][1])) for c in 'abc'] for k in range(8)]
def mw_(P):
    """たてがみの重み: 首のまわりの向き × 根もとからの遠さ"""
    W=np.zeros((len(P),len(B.order)))
    for i,p in enumerate(P):
        d=V((p.x-X,p.y-395,0)); r=d.length; a=(degrees(atan2(d.x,-d.y)))%360; k=int(a//45)%8; u=sst(0,1,(a-45*k)/45); t=min(2.99,max(0,(sqrt(max(0,r-96)**2+max(0,190-p.z)**2)-34)/92)); j=int(t); f_=t-j
        for kk,uu in ((k,1-u),((k+1)%8,u)):
            for jj,ff in ((j,1-f_),(min(3,j+1),f_)): W[i,IXB[('neck3' if p.z>215 else 'neck2' if p.z>120 else 'neck1' if p.z>40 else 'chest') if jj==0 else f'mn{kk}{"abc"[jj-1]}']]+=uu*ff
    return W
mw=ringw(mw_); bwl=ringw(bw); HW=ringw(lambda P:rigid(B,'head',len(P))); JW=ringw(lambda P:rigid(B,'jaw',len(P)))
FRt=lambda a=0:(FR,a+rm.uniform(-.04,.04)); PUt=lambda a=0:(PU,a+rm.uniform(-.06,.06))
Z_=lambda *p:V((X+p[0],p[1],p[2]))
# --- 顔のまわりの短い毛(ほお・まゆの外・あご) ---
for sd in (-1,1):
    o=lambda a,y,z:(X+sd*a,y+HY,z); ho=lambda p,sd=sd:V((sd*.6,-.1,.8))
    for P,w,t,n in (([(54,298,372),(84,276,338),(112,240,300)],15,.10,2),([(66,308,352),(104,290,316),(146,262,276)],17,.05,3),([(72,322,346),(116,314,308),(166,296,262)],19,.10,3),([(76,340,338),(124,342,300),(180,338,250)],20,.04,3),([(72,358,334),(120,372,300),(172,386,250)],20,.09,3),([(64,376,330),(104,404,302),(142,442,262)],19,.03,3),([(54,394,326),(82,432,306),(100,478,276)],18,.08,3),([(38,284,370),(54,254,344),(66,218,304)],14,.09,2)): clump([o(*p) for p in P],w,HW,t,ho,FR,n,9,.34,.42,'head',.42)
    for P,w,t in (([(10,440,400),(14,462,404),(5,500,404)],8,.10),([(24,434,384),(32,458,380),(24,492,376)],9,.03),([(34,424,358),(46,452,350),(52,486,340)],10,.0)): clump([(a,b+JD,c) for a,b,c in (o(*p) for p in P)],w,JW,t,ho,FR,3,8,.22,.9,'jaw',.5)
    # 耳: こい色の三角
    for P,w,t,mt in (([(64,268,308),(92,226,286),(104,180,262)],27,.02,NV if not F2 else PU),([(66,272,316),(88,236,298),(97,198,278)],14,-.10,NV)): lock(B,[o(*p) for p in P],w,HW,t,.22,lambda p,sd=sd:V((sd*.3,0,1)),seg=8,mat=mt,prof=((0,.8),(.3,1.),(.6,.66),(.85,.28),(1,.02)))
# --- たてがみ: 顔をふちどる輪から後ろへ流れる。上=うしろへ, 横=うしろ下へ, 下=胸へたれる ---
def mane(zc,rx,ry,cy,L,w,n,pal,a0=0,a1=360,bk=1.,out=.5,fall=.5,flick=.3,ex=1.5,j=.16,ns=3,seg=12,wt=mw,skip=None):
    """上の毛: いったん立って後ろへ弓なりに落ちる / 横: 外へふくらみ 先がはね上がる / 下: 胸へ流れる"""
    for i in range(n):
        a=a0+(a1-a0)*(i+.5+rm.uniform(-.25,.25))/n; q=radians(a); s_,co=sin(q),cos(q); up,dn,sd=max(0,co),max(0,-co),abs(s_)
        if skip and skip(co,sd): continue
        d=V((s_,-co,0)); b=Z_(s_*rx,cy+HY*.6-co*ry,zc+rm.uniform(-10,10)); l=L*rm.uniform(1-j,1+j); g=V((0,1,0)); back=V((0,0,-1)); kb=bk*(1.-.66*sst(.30,.95,dn)-.30*sst(.6,1,sd)*(1-dn)); P=[b-d*16+back*4]
        for t in (.14,.30,.48,.66,.83,1.0):
            ou=out*(1-(1-t)**ex)*(1+.45*sd*(1-dn)+.30*up); fa=fall*(up*.86*t**2.6+sd*(.55*t**1.6-flick*1.5*max(0,t-.52)**1.5)+dn*1.15*t**1.15); P.append(b+d*l*ou+back*l*kb*t**1.18+g*l*fa)
        mt,tn=pal(co,sd,i); hk=(1 if s_>0 else -1)*rm.choice((.10,.16,-.05))*(1 if up<.8 else rm.choice((1,-1))); clump(P,w*rm.uniform(.82,1.2),wt,tn,lambda p,d=d:d*.9+V((0,-.15,.30)),mt,ns,seg,.20,.42,hook=hk)
pl1=lambda co,sd,i:FRt(.10 if i%3 else .02)
pl2=lambda co,sd,i:FRt(.06 if i%2 else -.03)
pl3=(lambda co,sd,i:PUt(.04) if (i%3==0 and co<.75 and co>-.6) else FRt(.05 if i%2 else -.04)) if not F2 else (lambda co,sd,i:PUt(.02) if i%5==0 else FRt(.05 if i%2 else -.05))
pl4=(lambda co,sd,i:PUt(.05) if co<.80 else FRt(.06)) if not F2 else (lambda co,sd,i:PUt(.0) if i%3==0 else FRt(.02 if i%2 else -.06))
pl5=(lambda co,sd,i:PUt(-.02) if i%4 else FRt(-.02)) if not F2 else (lambda co,sd,i:PUt(-.06) if i%2==0 else FRt(-.02))
K_=1.16 if F2 else 1.
mane(292,86,80,352,158*K_,30,15,pl1,28,332,.46,.80,.50,1.0,1.15)
mane(268,102,96,360,208*K_,37,16,pl2,16,344,.60,.74,.58,1.0,1.2)
mane(238,116,106,366,258*K_,44,16,pl3,0,360,.74,.68,.64,1.0,1.3,skip=lambda co,sd:co<-.93)
mane(200,126,112,376,312*K_,51,16,pl4,0,360,.88,.60,.68,.9,1.4,skip=lambda co,sd:co<-.88)
mane(154,134,104,390,360*K_,57,15,pl4,-128,128,1.0,.52,.72,.8,1.6)
mane(98,132,84,404,370*K_,58,13,pl5,-110,110,1.06,.44,.86,.7,1.8)
mane(40,118,60,414,350*K_,54,11,pl5 if not F2 else pl3,-94,94,1.06,.36,.92,.6,2.)
for sd in (-1,1):      # 角の横: 外へ はね上がる大きな毛
    for i,(y,z,l,dy,mt_) in enumerate(((268,236,225,-.20,1),(300,250,262,-.10,1),(256,196,240,-.16,1),(330,232,270,.04,0),(292,176,290,-.12,1),(262,150,250,-.12,0),(350,190,290,.12,1))):
        b=Z_(sd*(92+i*2),y+HY,z); P=[b-V((sd*22,-4,-8)),b+V((sd*l*.22,l*dy*.06+6,-l*.05)),b+V((sd*l*.46,l*dy*.24+10,-l*.16)),b+V((sd*l*.70,l*dy*.46+8,-l*.28)),b+V((sd*l*.90,l*dy*.80-4,-l*.36)),b+V((sd*l*1.06,l*dy*1.2-22,-l*.40))]
        clump(P,rm.uniform(40,50),mw,(.02 if mt_ else .08)+rm.uniform(-.05,.04),lambda p,sd=sd:V((sd*.15,-.5,.8)),(PU if mt_ and not F2 else FR),3,13,.18,.42,hook=sd*rm.choice((-.05,.06)))
for i in range(9):      # 首のうしろから背へ かぶさる白い長い毛
    u=(i+.5)/9*2-1+rm.uniform(-.06,.06); r_=i%2; b=Z_(u*92,292+HY+abs(u)**1.7*62+r_*16,170-r_*50); l=(390+r_*30)*K_*rm.uniform(.88,1.10); P=[b+V((0,10,20)),b+V((u*l*.06,-l*.09,-l*.16)),b+V((u*l*.14,-l*.07,-l*.40)),b+V((u*l*.21,l*.05,-l*.64)),b+V((u*l*.27,l*.24,-l*.84)),b+V((u*l*.31+rm.uniform(-12,12),l*.46,-l*.95))]
    clump(P,rm.uniform(48,60),mw,rm.uniform(.02,.12),lambda p,u=u:V((u*.7,-1,-.35)),FR,3,13,.20,.40,hook=rm.choice((-.08,.08)))
if F2:      # 横へ長く波打って流れる毛
    for sd in (-1,1):
        for i in range(7):
            u=(i+.5)/7; b=Z_(sd*(126+rm.uniform(-10,24)),380+u*120,120-u*130); L=rm.uniform(.85,1.12); ox,dy,zz=(300-u*70)*L,(230+u*130)*L,-(60+rm.uniform(0,90)); mt,tn=PUt(-.02) if i%3==0 else FRt(.03-.08*(i%2))
            clump([b-V((sd*20,0,0)),b+V((sd*ox*.30,-dy*.02,zz*.2)),b+V((sd*ox*.58,dy*.20,zz*.45)),b+V((sd*ox*.64,dy*.52,zz*.7)),b+V((sd*ox*.70,dy*.82,zz*.9)),b+V((sd*ox*.92,dy*1.0,zz)),b+V((sd*ox*1.22,dy*.98,zz*1.05))],rm.uniform(34,46),mw,tn,lambda p,sd=sd:V((sd*.7,-.25,.45)),mt,3,15,.20,.36,hook=-sd*.05)
# --- ひたいから立ち上がって後ろへ流れる毛 ---
for i in range(17):
    u=((i*5)%17)/16*2-1; r=i%3; l=(250 if not F2 else 240)*rm.uniform(.84,1.10)*(1-.20*abs(u)); b=Z_(u*66,258+HY+abs(u)*16+r*4,352-r*32-abs(u)*22); fl=(1 if u>0 else -1)*rm.uniform(-.3,1); q=1.0-.16*r
    P=[b+V((0,14,8)),b+V((u*10,-l*.22*q,8)),b+V((u*22-fl*10,-l*.50*q,-l*.08)),b+V((u*48-fl*4,-l*.74*q,-l*.34)),b+V((u*66+fl*14,-l*.88*q,-l*.66)),b+V((u*78+fl*40,-l*.86*q,-l*1.0))]
    mt,tn=PUt(.10) if (r==2 and not F2 and abs(u)>.4) else FRt(.09 if r==0 else .02); clump(P,rm.uniform(27,36),HW if r<2 else mw,tn,lambda p,u=u:V((u*.6,-.35,.8)),mt,3,13,.24,.5,'head',.5,hook=fl*.10)
# ひたいの炎のような毛(先は上を向く)
for i,(u,l,c_) in enumerate(((0,232,.30),(-.45,206,-.42),(.48,214,.40),(-.95,168,-.5),(1.,172,.5),(-.2,176,.5),(.25,160,-.4),(-.7,150,.3),(.72,146,-.3))):
    r_=i>4; b=Z_(u*50,262+HY+abs(u)*12,356-abs(u)*20+(8 if r_ else 0)); P=[b+V((0,16,2)),b+V((u*8-c_*14,-l*.20,4)),b+V((u*16-c_*26,-l*.44,-2)),b+V((u*22-c_*8,-l*.66,-16)),b+V((u*26+c_*26,-l*.84,-34)),b+V((u*28+c_*44,-l*1.0,-44))]
    clump(P,24 if not r_ else 18,HW,.10-.05*r_,lambda p,u=u:V((u*.4,-.1,1)),FR,3,13,.26,.5,'head',.5,hook=c_*.10)
# --- 胸: 前へふくらんでから真下へたれる ---
for y0,z0,rx,L,n,tn in ((440,332,70,170,6,.09),(480,328,100,205,7,.04),(528,320,112,225,7,-.01),(580,308,112,225,6,-.05)):
    for i in range(n):
        u=(i+.5+rm.uniform(-.12,.12)+(.25 if y0==486 else 0))/n*2-1; b=Z_(u*rx,y0+HY*.4-abs(u)*30,z0-abs(u)**2*92); l=L*rm.uniform(.80,1.16)*(1-.12*abs(u)); o_=V((u*.75,0,.8)); sg=(1 if u>0 else -1); wv=15*sin(u*2.4+y0*.031); P=[b-V((0,26,0))-o_*16,b+o_*10+V((sg*8,l*.18,0)),b+o_*28+V((sg*16+wv,l*.40,2)),b+o_*26+V((sg*10+wv*.6,l*.62,0)),b+o_*12+V((-sg*6-wv,l*.84,-8)),b+o_*14+V((-sg*22-wv*2.2,l*1.0,-6))]
        clump(P,rm.uniform(36,46),ringw(lambda Q_:mw_(Q_)*.45+bw(Q_)*.55),tn+rm.uniform(-.07,.07),lambda p,o_=o_:o_,FR,3,12,.13,.40,'chest',.50,hook=-sg*.05)
for i in range(15):     # 胸の奥〜腹の下の長い毛(第1はこい紫で まん中が一番長い)
    u=((i*4)%5)/4*2-1+rm.uniform(-.15,.15); r=i//5; z=236-r*66+rm.uniform(-14,14); b=Z_(u*(84-r*6),632-r*4,z); l=(236-r*40)*(1-.42*abs(u))*rm.uniform(.88,1.12); sg=rm.choice((-1,1)); P=[b-V((0,24,0)),b+V((sg*8,l*.30,10)),b+V((sg*12,l*.56,6)),b+V((sg*2,l*.80,0)),b+V((-sg*18,l,-10))]
    clump(P,rm.uniform(36,48),bwl,rm.uniform(-.10,.03),lambda p,u=u:V((u*.6,0,.8)),PU if not F2 or i%4==0 else FR,3,10,.22,.42,'chest',.45,hook=-sg*.06)
for i in range(12):     # 腹の下のふち
    u=((i%3)+.5)/3*2-1; z=20-(i//3)*66+rm.uniform(-16,16); y=BT.ray_cast(V((X+u*70,900,z)),V((0,-1,0)))[0]; b=V((X+u*70,(y.y if y is not None else 640)-8,z)); l=rm.uniform(60,96)*(1-.12*(i//3)); clump([b,b+V((u*6,l*.4,-l*.16)),b+V((u*6,l*.72,-l*.44)),b+V((u*3,l*.84,-l*.80))],rm.uniform(24,32),bwl,rm.uniform(-.14,-.02),lambda p,u=u:V((u*.9+.01,.2,.3)),FR,2,8,.24,.5,'belly',.4)
# --- 体の毛並み: 肩・もも・ひじ・かかと・背の線 ---
def tuftat(p0,d,l,w,n,tn,mat=FR,bone='hips',lift=.18):
    i=KT.query(tuple(p0))[1]; p=V(tuple(BV[i])); r=BT.find_nearest(p); nn=r[1] if r[1].dot(p-Z_(0,p.y,p.z))>0 or abs(p.x-X)<20 else -r[1]; D=V(d).normalized(); D=(D-nn*D.dot(nn)).normalized()
    clump([p-D*l*.16-nn*4,p+D*l*.34+nn*l*lift*.7,p+D*l*.70+nn*l*lift*.9,p+D*l+nn*l*lift*.55],w,bwl,tn,lambda q,nn=nn:nn,mat,n,7,.24,.5,bone,.4)
for sd in (-1,1):
    for i in range(9):      # 肩〜上腕の毛並み
        u,v_=(i%3)/2,(i//3)/2; tuftat((X+sd*(160+u*30),520+v_*120,-10+u*120),(sd*.12,1,-.55),rm.uniform(100,140),rm.uniform(26,34),3,rm.uniform(-.02,.08),lift=.07)
    for i in range(6):      # もも
        u,v_=(i%2),(i//2)/2; tuftat((X+sd*200,490+v_*130,-470+u*100),(sd*.05,1,-.50),rm.uniform(100,130),rm.uniform(26,32),3,rm.uniform(-.02,.07),lift=.06)
    for y,z,l,t in ((640,10,92,.02),(668,2,96,-.03),(700,6,88,.04),(734,24,70,.0)): tuftat((X+sd*(FW-6),y,z-20),(sd*.18,.55,-1),l,30,2,t,lift=.16)       # ひじ
    for y,z,l in ((735,-535,66),(765,-532,60),(800,-505,50),(840,-478,42)): tuftat((X+sd*(HW_-20),y,z),(sd*.10,.35,-1),l,24,2,rm.uniform(-.03,.05),lift=.25)      # かかと
    for y,z in ((610,-560),(560,-560),(650,-530),(690,-500)): tuftat((X+sd*(130+(y-560)*.4),y,z),(sd*.15,.6,-1),rm.uniform(70,96),30,2,rm.uniform(-.05,.05),lift=.12)      # ももの後ろ
    for y,z in ((850,150),(870,150),(885,162)): tuftat((X+sd*(FW+20),y,z),(sd*.5,.5,-1),34,10,2,.0,lift=.2)
    for tb,cx,cz in ((LG['paw'],0,0),(LG['pab'],0,0)):      # 指の間の毛
        for dx in (-50,0,50): p=Z_(sd*(tb[0]+dx),918,tb[2]+40-abs(dx)*.3); lock(B,[tuple(p-V((0,4,14))),tuple(p+V((0,3,14))),tuple(p+V((0,20,26)))],9,bwl,.04,.3,lambda q:V((0,-.5,.8)),seg=5,mat=FR)
for i in range(13):      # 背すじ
    z=-70-i*34; tuftat((X+rm.uniform(-16,16),400,z),(rm.uniform(-.2,.2),-.05,-1),rm.uniform(90,130),rm.uniform(28,38),3,rm.uniform(-.03,.08),lift=.08)
# --- しっぽ: 根もとは細く, 先へいくほどふさふさ。毛は軸にそって寝る ---
TC=[Z_(a,b,c) for a,b,c in cat(TL,48)]; TCA=cKDTree(np.array([tuple(p) for p in TC]))
def tailw(P): return B.cw(['hips']+[f'tail{i}' for i in range(1,8)],[min(7,max(0,.2+TCA.query(tuple(p))[1]/48*8*.94)) for p in P])
NT=44 if not F2 else 44
for i in range(NT):
    t=min(.985,(i+.5)/NT); k=min(46,int((.02+.88*t)*48)); a=i*2.4+rm.uniform(-.4,.4); d0=(TC[k+1]-TC[max(0,k-1)]).normalized(); u=d0.cross(V((0,0,1))); u=u.normalized() if u.length>.05 else V((1,0,0)); v_=d0.cross(u); e_=u*cos(a)+v_*sin(a); r0=I(t,[0,.3,.7,1],[44,34,24,8]); fat=I(t,[0,.2,.5,.8,1],[16,62,122,108,34]) if not F2 else I(t,[0,.25,.55,.85,1],[10,32,62,66,30]); ln=I(t,[0,.3,.7,1],[14,21,24,20])*(1.05 if F2 else 1)
    pt=lambda q:(TC[min(48,int(k+q))] if k+q<=48 else TC[48]+(TC[48]-TC[46]).normalized()*(k+q-48)*17)
    P=[pt(0)+e_*r0*.4,pt(ln*.18)+e_*(r0+fat*.42),pt(ln*.40)+e_*(r0*.9+fat*.84),pt(ln*.62)+e_*(r0*.7+fat*1.0),pt(ln*.82)+e_*(r0*.4+fat*.92),pt(ln*1.02)+e_*(r0*.2+fat*.98)]
    if not F2: pale=(e_.y<.30 or i%6==0) and t<.78; mt,tn=FRt(.06) if pale else PUt(.04-.22*sst(.6,1,t))
    else: mt,tn=(PUt(.02) if i%5==0 else FRt(.04))
    clump(P,rm.uniform(34,46)*I(t,[0,.2,.8,1],[.8,1,1.0,.7]),ringw(tailw),tn,lambda q,e_=e_:e_,mt,3,12,.13,.46,'tail1',.45,hook=rm.choice((-.08,.08)))
print('毛まで',len(B.P))
