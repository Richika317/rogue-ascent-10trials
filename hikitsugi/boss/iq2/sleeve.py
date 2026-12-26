# そでの上の重なる布と, 青い長いすそ
for sd,s in ((-1,'R'),(1,'L')):
    aw=lambda P,s=s:np.stack([np.eye(len(B.order))[B.order.index('arm'+s)]*(1-sst(600,690,p.y))+np.eye(len(B.order))[B.order.index('fore'+s)]*sst(600,690,p.y) for p in P])
    for y0,L_,k0_ in ((530,130,17),(580,140,22),(640,130,26)):
        for i in range(6):
            a=radians(-20+i*52); t=(y0-468)/284; c=V((X+sd*(84+144*t),y0,-14)); e=V((sd*sin(a)*.9,0,cos(a))); d=V((sd*(.46+.30*max(0,sin(a))),.86,cos(a)*.22)).normalized()
            lock(B,[tuple(c+e*k0_),tuple(c+e*(k0_+16)+d*L_*.4),tuple(c+e*(k0_+22)+d*L_*(.92+.12*(i%2)))],24,aw,.06-.07*(i%2),.16,lambda p,e=e:e,seg=8,mat=WH if (i+y0//50)%4 else LB_,prof=((0,.55),(.3,1.),(.6,.86),(.85,.4),(1,.02)),bone='arm'+s)
    for q,(o1,y1,z1) in enumerate(((372,1120,-60),(392,1216,-110),(330,1010,-20))): lock(B,[(X+sd*200,690,-40-q*10),(X+sd*234,770,z1*.6),(X+sd*(o1-34),y1-190,z1),(X+sd*o1,y1-60,z1),(X+sd*(o1+4),y1,z1)],34,slw_[s],.05*q,.10,lambda p:V((0,-.1,1)),seg=20,mat=(LB_,LB_,WH)[q],prof=((0,.5),(.3,.8),(.6,1.),(.85,.55),(1,.02)),bone='fore'+s)
