rt=random.Random(9)
for sd,s in ((-1,'R'),(1,'L')):   # 毛皮の尾
    flake(B,'clav'+s,X+sd*92,562,48,24,(sd*.4,0,1),GO); dia(B,'clav'+s,X+sd*92,562,56,7,10,5); dia(B,'clav'+s,X+sd*92,602,50,8,20,7,frm=GO,fr=.3)
    Q=cat([(X+sd*170,690,-70),(X+sd*250,840,-90),(X+sd*318,1000,-110),(X+sd*372,1160,-130),(X+sd*420,1290,-170),(X+sd*440,1372,-250),(X+sd*380,1384,-340)],40)
    B.rod('chest',FU,[tuple(p) for p in Q],[(I(i,[0,8,28,40],[8,26,34,8]),I(i,[0,8,28,40],[8,24,24,8])) for i in range(41)],-.10,10,1); B.WT[len(B.P)-1]=fc(B.P[-1][2])
    for i in range(0,40):
        d=(Q[min(40,i+1)]-Q[max(0,i-1)]).normalized(); r=I(i,[0,8,28,40],[6,24,30,8])
        for j in range(6):
            a=2*pi*(j+rt.random())/6; u=d.cross(V((0,0,1))).normalized(); w_=d.cross(u); e=u*cos(a)+w_*sin(a); p=Q[i]+e*r*.8
            if p.y>1392: continue
            tuft(B,'chest',FU,tuple(p),tuple(d*.9+e*.32),tuple(e),rt.uniform(34,54)*(.6+r/60),rt.uniform(9,15),.10+rt.uniform(-.10,.10),fc([p])[0],rt.uniform(-.2,.2),.02)
# ==== 氷のつばさ ====
wr=random.Random(12)
for sd,s in ((-1,'R'),(1,'L')):
    SP=cat([(X+sd*26,650,-104),(X+sd*52,560,-128),(X+sd*98,470,-160),(X+sd*146,384,-192),(X+sd*186,310,-212)],30); wr=random.Random(12)
    for row,(N,zk,Lk,wk) in enumerate(((17,-.75,1.0,1.),(15,-.38,.78,.85),(18,-.05,.42,.62))):
        for i in range(N):
            t=(i+.3)/N; p=SP[int(t*30)]; an=radians(I(t,[0,.3,.6,1],[128,102,74,36])+wr.uniform(-7,7)-row*4); L_=I(t,[0,.25,.5,.75,.92,1],[150,200,250,310,430,340])*Lk*wr.uniform(.85,1.12); d=V((sd*sin(an),-cos(an),zk*I(t,[0,1],[.9,.45]))); b=('wA' if t<.34 else 'wB' if t<.68 else 'wC')+s
            shard(B,b,p+V((0,0,-6*row)),d,(sd*-.25,0,1),L_,L_*.105*wk+7,.80,wr.uniform(-.24,.20)-.03*row)
    for i in range(9): t=wr.random(); an=radians(100-70*t); p=SP[int(t*30)]+V((sd*sin(an),-cos(an),-.4))*I(t,[0,1],[230,430]); shard(B,'wC'+s if t>.5 else 'wB'+s,p,(sd*sin(an),-cos(an),-.3),(0,0,1),wr.uniform(36,64),8,.7,.06,root=.02)
# 下の扇
for row,(n_,L0_,w0_) in enumerate(((13,250,21),(12,180,17),(9,120,14))):
    for i in range(n_): an=radians(-100+200*(i+.5)/n_); shard(B,'chest',(X+sin(an)*18,640-10*row,-112-8*row),(sin(an),.62-1.0*abs(sin(an))**1.5,-.55-.1*row),(0,-.3,-.9),L0_*wr.uniform(.8,1.15),w0_,.8,wr.uniform(-.22,.18))
# 風の輪と雪の結晶
for sd,s in ((-1,'R'),(1,'L')):
    for cx_,cy_,rx_,ry_,a0,a1,b_ in ((150,470,190,64,-150,70,'wB'),(120,600,170,70,-140,80,'wA')):
        for off,wd in ((0,3.2),(12,1.8)): Q_=[V((X+sd*(cx_+(rx_+off)*cos(radians(a_))),cy_+(ry_+off*.5)*sin(radians(a_))-sd*0-60*cos(radians(a_)),-170-70*sin(radians(a_)))) for a_ in np.linspace(a0,a1,26)]; B.rod(b_+s,LB_,[tuple(q) for q in Q_],[(max(.3,wd*sin(pi*k/25)),max(.3,wd*sin(pi*k/25))) for k in range(26)],.25,5,1)
    for x_,y_,r_ in ((270,300,30),(330,420,22),(230,520,20)): flake(B,('wC' if y_<400 else 'wB')+s,X+sd*x_,y_,-128,r_,(-sd*.2,0,1),LB_,0); flake(B,('wC' if y_<400 else 'wB')+s,X+sd*x_,y_,-300,r_,(0,0,-1),LB_,0)
for i in range(9): an=radians(-64+16*i); shard(B,'chest',(X,664,-100),(sin(an),-.15+.55*abs(sin(an)),-.55),(0,-.6,.8),wr.uniform(90,150),14,.7,wr.uniform(-.1,.12))
