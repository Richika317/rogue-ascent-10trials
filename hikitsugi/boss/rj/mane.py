# ==== たてがみ ====
rm=random.Random(8); LF=1.
def ringw(f):
    '''ひと束の毛は, 輪切りごとに同じ重み → ゆれても幅が広がらない'''
    def g(P):
        n=len(P)//6
        if n*6!=len(P): return f(P)
        M=[sum((V(p) for p in P[6*i:6*i+6]),V((0,0,0)))/6 for i in range(n)]; return np.repeat(np.asarray(f(M)),6,0)
    return g
mw0,bw0=mw,bw; mw=ringw(mw0); bwl=ringw(bw0)
def ring_m(c,rx,ru,rd,L,w,n,a0,a1,back,sag,pal,seg=14,j=.12,rise=0,wt=mw,flick=.30,topw=0):
    """c まん中 / rx ru rd 横・上・下の半径 / L 長さ / back 後ろへ流れる強さ / sag いちど下がる / flick 先が上へはねる / pal 色の並び"""
    for i in range(n):
        a=a0+(a1-a0)*(i+.5+rm.uniform(-.32,.32))/n; q=radians(a); s_,co=sin(q),cos(q); d=V((s_,-co,0)); r=V((s_*rx,-co*(ru if co>0 else rd),0)); b=V((X,c[0]+HY*.6,c[1]))+r+V((0,0,rm.uniform(-10,10))); l=L*LF*rm.uniform(1-j*1.6,1+j*1.8)*(1+.25*(i%3==0))*(1-(.32 if not F2 else .12)*sst(.05,.6,-co)*sst(.2,.6,abs(s_))); top=max(0,co); side=abs(s_); dn=max(0,-co)
        g=V((0,1,0)); bk=V((0,0,-1)); cu=rm.uniform(-.14,.14); t_=V((co,s_,0)); flk=flick*(.75*sst(-.3,.5,co)-.75*sst(.1,-.7,co) if 0 else .75*sst(-.3,.5,co)-.70*sst(-.1,.7,-co)); bb=back*(1+.35*top)
        P=[b-d*20,b+d*l*.20+bk*l*bb*.08,b+d*l*.44+bk*l*bb*.30+g*l*sag*.20*side+t_*l*cu*.4,b+d*l*.64+bk*l*bb*.62+g*l*sag*.34*side-g*l*rise*top*.10+t_*l*cu*.8,b+d*l*(.86-.16*top)+bk*l*bb*.92+g*l*(sag*.30*side-flk*.35*side-rise*top*.32+dn*.05)+t_*l*cu,b+d*l*(1.0-.22*top)+bk*l*bb*1.12+g*l*(sag*.12*side-flk*side-rise*top*.5+dn*.12)+t_*l*cu*.6]
        m,t=pal[i%len(pal)]
        if topw and co>topw: m,t=FR,rm.uniform(-.05,.1)
        lock(B,[tuple(p) for p in P],w*rm.uniform(.8,1.2),wt,t+rm.uniform(-.05,.05),.26,lambda p,d=d,zz=I(c[1],[-70,0,60,120],[-.55,-.2,.35,.75]):d*.85+V((0,0,zz)),seg=seg,mat=m,prof=((0,.5),(.14,.86),(.34,1.),(.56,.86),(.78,.52),(.92,.2),(1,.02)),bone='neck2')
W0,W1,W2_=(FR,.12),(FR,.0),(FR,-.10); P0,P1=(PU,.04),(PU,-.12)
if not F2:
    ring_m((352,196),104,86,92,118,22,26,22,338,.30,.5,[W0,W1,W0,W2_])                          # 顔のすぐまわり
    ring_m((366,158),132,112,120,150,26,28,14,346,.42,.55,[W0,W1,W0,W1,W2_,P1])
    ring_m((384,112),154,132,152,190,32,28,0,360,.50,.5,[W0,P0,W2_,W1],topw=.8)
    ring_m((408,58),170,140,170,215,36,26,0,360,.58,.45,[P0,P1,W1,P0],topw=.75,rise=-.3)
    ring_m((436,-6),166,100,146,225,36,22,-125,125,.85,.45,[P0,W1,P1],rise=-.8,topw=.8)
    ring_m((452,-70),138,66,100,225,36,18,-92,92,1.15,.4,[P0,P1,W0],rise=-1.2,topw=.55)
else:
    ring_m((352,196),104,86,92,130,23,26,22,338,.32,.5,[W0,W1,W0,W2_])
    ring_m((366,158),132,112,120,165,28,28,14,346,.45,.55,[W0,W1,W0,W2_])
    ring_m((384,112),154,130,152,205,34,28,0,360,.58,.5,[W0,W2_,W1,P0])
    ring_m((408,58),168,132,168,245,38,26,0,360,.75,.45,[W1,P0,W0,W2_],topw=.75,rise=-.3)
    ring_m((436,-6),162,100,144,265,40,20,-125,125,1.0,.42,[W0,W1,P0],rise=-.8,topw=.8)
    ring_m((452,-70),136,66,96,290,40,16,-94,94,1.35,.36,[W0,P0,W1],rise=-1.2,topw=.6)
    for sd in (-1,1):       # 横へ長くたれて流れる毛
        for i in range(9):
            u=(i+.5)/9; b=V((X+sd*(120+rm.uniform(0,40)),400+u*150,60-u*130+rm.uniform(-20,20))); L=rm.uniform(.8,1.15); ox=(330-u*110)*L; dy=(260+u*150)*L; zz=-(10+70*rm.random()); m,t=((PU,-.02),(FR,.06),(FR,-.06))[i%3]
            lock(B,[tuple(b),tuple(b+V((sd*ox*.35,dy*.10,zz*.2))),tuple(b+V((sd*ox*.66,dy*.42,zz*.5))),tuple(b+V((sd*ox*.72,dy*.78,zz*.8))),tuple(b+V((sd*ox*.92,dy*1.02,zz))),tuple(b+V((sd*ox*1.16,dy*.98,zz*1.1)))],rm.uniform(26,38),mw,t,.24,lambda p,sd=sd:V((sd*.8,-.1,.4)),seg=16,mat=m,prof=((0,.4),(.2,.8),(.42,1.),(.62,.84),(.82,.46),(1,.02)))
ring_m((380,232),92,60,58,120,21,15,112,248,.12,.3,[W1,W0,W2_])      # あごの下
ring_m((420,236),104,60,58,130,24,15,116,244,.12,.3,[W2_,W0,W1])
# 首のうしろから背中へかぶさる毛
for i in range(42):
    u=((i*11)%42+.5)/42*2-1; r=i%3; y0=352+abs(u)**1.6*95+r*6; z0=30-r*52; l=(1.25 if F2 else 1.)*rm.uniform(.8,1.2); P=[(X+u*96,y0+26,z0+30),(X+u*128,y0-26+abs(u)*10,z0-46*l),(X+u*158,y0-22+abs(u)*46,z0-140*l),(X+u*172,y0+10+abs(u)*84,z0-228*l),(X+u*186+rm.uniform(-16,16),y0+18+abs(u)*96,z0-312*l)]
    m=FR if abs(u)<.55 or F2 and i%4 else PU; lock(B,P,rm.uniform(38,52),mw,rm.uniform(-.06,.12),.28,lambda p,u=u:V((u*.7,-1,-.25)),seg=14,mat=m,prof=((0,.5),(.15,.9),(.38,1.),(.62,.82),(.84,.42),(1,.02)))
# ひたいの毛(上へ立つ)
for sd in (-1,1):
    for q in range(15 if not F2 else 17):
        u=q/14; a0=4+u*62+rm.uniform(-4,4); z0=316-u*30-(q%3)*26; l=rm.uniform(.75,1.2)*(150 if q%3 else 200)*(.74 if F2 else 1); fl=rm.uniform(-.25,.35); P=[(X+sd*a0,262+u*6+HY,z0),(X+sd*(a0+10+u*26),262-l*.36+HY,z0-l*.10),(X+sd*(a0+6+u*46+fl*20),262-l*.74+HY,z0-l*.36),(X+sd*(a0-8+u*40+fl*60),262-l*1.02+HY,z0-l*.74),(X+sd*(a0-14+u*30+fl*110),262-l*1.16+HY,z0-l*1.08)]
        lock(B,P,rm.uniform(17,25),HW if z0>290 else mw,rm.uniform(-.06,.12),.3,lambda p:V((p.x-X,-40,70)),seg=13,mat=FR if q%5!=3 else PU)
# 胸の毛(たれる)
for k_,(y0,z0,rx,L,n,tn) in enumerate(((470,270,118,170,15,.06),(520,284,122,200,15,.0),(580,280,116,200,14,.08),(640,262,96,190,12,-.04))):
    for i in range(n):
        u=(i+.5+rm.uniform(-.25,.25))/n*2-1; b=V((X+u*rx,y0+HY*.4-abs(u)*24,z0-abs(u)**2*78)); l=L*rm.uniform(.7,1.3); out=V((u*.7,0,.8)); P=[b-V((0,24,0))-out*14,b+out*12+V((0,l*.25,0)),b+out*24+V((u*16,l*.62,0)),b+out*8+V((u*22+rm.uniform(-34,34),l,-14))]; lock(B,[tuple(p) for p in P],rm.uniform(22,32),lambda Q:mw(Q)*.5+bwl(Q)*.5,tn+rm.uniform(-.07,.07),.3,lambda p,out=out:out,seg=10,mat=FR if (i+k_)%5 or F2 else NV)
# おなかの長い毛
for i in range(16):
    u=(i%4)/3*2-1; z=150-(i//4)*70+rm.uniform(-20,20); b=V((X+u*86,655,z)); l=rm.uniform(110,190); lock(B,[tuple(b),tuple(b+V((u*8,l*.5,-14))),tuple(b+V((u*2,l,-40)))],rm.uniform(24,34),bwl,rm.uniform(-.1,.02),.3,lambda p,u=u:V((u*.8+.01,0,.7)),seg=8,mat=PU if not F2 else FR)
# ひじ・かかと・もものけば
for sd,s in ((-1,'R'),(1,'L')):
    for b,d,l,w,n in (((250,700,60),(.35,.45,-1),90,22,4),((262,760,60),(.3,.35,-1),80,20,3),((252,800,-452),(.2,-.7,-.8),66,18,2),((258,850,-440),(.2,-.5,-.8),56,17,1),((262,650,-330),(.4,.8,-.6),80,24,4),((258,600,-250),(.5,.8,-.2),80,24,4)):
        for i in range(n): l=l*rm.uniform(.7,1.25); p=V((X+sd*(b[0]-6*i+rm.uniform(-14,14)),b[1]+i*13-10,b[2]+i*8)); r=KT.query(tuple(p))[1]; p=V(tuple(BV[r])); D=V((sd*d[0],d[1],d[2])).normalized(); lock(B,[tuple(p-D*14),tuple(p+D*l*.45+V((sd*6,0,0))),tuple(p+D*l+V((0,8,0)))],w*rm.uniform(.55,.85),bwl,rm.uniform(-.04,.1),.32,lambda q,sd=sd:V((sd,0,.15)),seg=7,mat=FR)
# しっぽの毛
def tw(P): return BW[[j for j in KTt.query(np.array([tuple(p) for p in P]))[1]]] if 0 else tailw(P)
TC=[V((X+a,b,c)) for a,b,c in cat(TL,40)]; TCA=cKDTree(np.array([tuple(p) for p in TC]))
def tailw(P): return B.cw(['hips']+[f'tail{i}' for i in range(1,8)],[min(7,max(0,.2+TCA.query(tuple(p))[1]/40*8*.94)) for p in P])
NT=74 if not F2 else 84
for i in range(NT):
    t=min(.999,max(0,(i+.5)/NT+rm.uniform(-.03,.03))); k=min(39,int((.02+.90*t)*40)); p=TC[k]; k2=min(40,k+5); k3=min(40,k+10); d=(TC[k+1]-TC[k]).normalized(); d2=(TC[k2]-TC[max(0,k2-3)]).normalized(); u=d.cross(V((0,0,1))); u=u.normalized() if u.length>.1 else V((1,0,0)); v_=d.cross(u); a=i*2.4+rm.uniform(-.5,.5); e=u*cos(a)+v_*sin(a); r=I(t,[0,.3,.7,1],[50,36,26,8]); l=I(t,[0,.25,.6,.85,1],[130,190,240,230,190])*rm.uniform(.8,1.2)*(1.15 if F2 else 1); fl=I(t,[0,.3,.65,1],[.10,.22,.26,.10]); pale=(e.y<.25 or i%7==0) and t<.72 if not F2 else i%4!=0
    c2=TC[k2] if k+5<=40 else TC[40]+d2*(k+5-40)*16
    P=[p+e*r*.4,p.lerp(c2,.45)+e*(r+l*fl*.5),c2+e*(r*.9+l*fl*.8),c2+d2*l*.30+e*(r*.6+l*fl*.75),c2+d2*l*.62+e*(l*fl*.35)]
    lock(B,[tuple(q) for q in P],rm.uniform(24,36)*I(t,[0,.2,1],[.8,1,.95]),ringw(tailw),rm.uniform(-.06,.10),.3,lambda q,e=e:e,seg=10,mat=FR if pale else PU,bone='tail1',prof=((0,.4),(.2,.86),(.45,1.),(.7,.8),(.88,.4),(1,.02)))
print('毛まで',len(B.P))
