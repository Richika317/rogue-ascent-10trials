from math import tanh
# 髪(3形態共通)。前髪・横の毛・頭の形は 氷の女王の作りをそのまま使い, うしろ髪は堕天使長の絵に合わせる
rg=random.Random(5); hp_=lambda x,y,z:V((X+(x-512)*kk,HY(y),z*kk)); HC=hp_(512,172,-10); hq=k/2.135; CQ=421+(chin-75)*2.135; XQ=511
TS={1:.874,2:1.08,3:.96}[AN]; EYQ=G['ch']-{1:60,2:60,3:55}[AN]; up_=lambda y:y if y>=EYQ else EYQ-(EYQ-y)*TS; dn_=lambda y:y if y>=EYQ else EYQ-(EYQ-y)/TS
qm=lambda p:V((X+(p[0]-XQ+1)*hq,up_(G['ch']+(p[1]-CQ)*hq),(p[2]+31)*hq-31)); qi=lambda p:V(((p[0]-X)/hq+XQ-1,(dn_(p[1])-G['ch'])/hq+CQ,(p[2]+31)/hq-31))      # 女王の px ⇔ この子の px
hs_=lambda s:chw(B,[f'hs{i}{s}' for i in (1,2,3)],[HY(q) for q in (190,215,262,320)],'head'); hr_=lambda s:chw(B,[f'hr{i}{s}' for i in (1,2,3,4)],[HY(q) for q in (180,240,370,500,640)],'head'); hb_=chw(B,[f'hb{i}' for i in (1,2,3,4)],[HY(q) for q in (170,260,410,570,740)],'head')
def hbk(P): 
    A,L_,R_=hb_(P),hr_('L')(P),hr_('R')(P); o=[]
    for p,a,l,r in zip(P,A,L_,R_): t=max(-1,min(1,(p.x-X)/(190*kk)))*sst(HY(250),HY(420),p.y)*.8; o.append(a*(1-abs(t))+(l if t>0 else r)*abs(t))
    return np.stack(o)
hout=lambda p:p-V((X,min(p.y,HC.y+20*kk),HC.z)); shn=lambda tn:(lambda t:tn+.20*sst(.10,.24,t)*(1-sst(.36,.48,t)))
# --- 女王の頭の髪を この子の大きさに写す ---
class QB:      # 板を写す
    def __getattr__(s,n): return getattr(B,n)
    def sheet(s,b,mat,fn,*a,**kw): return B.sheet(b,HA_,lambda u,v:(lambda q:(qm(q[0]),q[1]))(fn(u,v)),*a,**kw)
FX=-1 if AN==3 else 1      # 第3は前髪の流れを左右ぎゃくに
def qlock(b,P,w,wt,tone=0,th=.34,ctr=None,n=None,seg=12,mat=None,prof=((0,.55),(.18,.92),(.45,1.),(.72,.72),(.9,.34),(1,.02)),bone='head',tw=0):
    def onS(p):      # 生えぎわより上は 頭の面から うかせない
        x,y,z=p; r_=1-((x-XQ)/68)**2-((y-352)/73)**2; zs=-30+74*sqrt(max(0,r_)); m=1-sst(322,350,y); return (x,y,z+(min(z,zs+2.5)-z)*m)
    if P[0][1]<330: P=[onS(p) for p in P]
    if prof[0][1]>.45 and P[0][1]<313 and w>4:      # 前髪のつけ根を てっぺんまで のばす
        x0,z0=P[0][0]-XQ+1,P[0][2]; P=[(XQ-1+x0*.30,285.6,-26),(XQ-1+x0*.70,291,z0*.45-13)]+[tuple(p) for p in P]; prof=((0,.03),(.14,.42),(.30,.86),(.52,1.),(.72,.74),(.87,.36),(1,.02)); seg+=5
    c=ctr or (lambda p:V((p.x-XQ,0,p.z+30))); f=(lambda q:V((2*(XQ-1)-q[0],q[1],q[2]))) if FX<0 else V; g=(lambda d:V((-d[0],d[1],d[2]))) if FX<0 else V
    lock(B,[tuple(qm(f(p))) for p in P],w*hq,wt,tone,th,lambda p:g(c(V(f(qi(p))))),seg=seg,mat=HN_ if (mat and mat[:5]=='r_iqN') or w<3 else HA_,prof=prof,bone=bone,tw=tw)
hc=V((XQ,352,-30))
def cap(u,v):
    a=2*pi*u; dg=abs((degrees(a)+180)%360-180); e=I(dg,[0,30,55,90,180],[-24,-14,10,18,14])*v+(1-v)*-90; e=radians(e); return hc+V((sin(a)*cos(e)*59,sin(e)*66,cos(a)*cos(e)*(70 if cos(a)>0 else 60))),V((sin(a)*cos(e),sin(e),cos(a)*cos(e)))
def onhead(x,y,k=5):
    r=1-((x-XQ)/(63+k))**2-((y-352)/(68+k))**2; z=-30+(72+k)*sqrt(max(0,r)); return V((x,y,max(z,I(y,[352,400],[-8,16]) if abs(x-XQ)<52 else -30)))
onh=lambda x,y,k=4:(lambda q:V((x,y,qm(onhead(q.x,q.y,5+k/hq)).z)))(qi((x,y,0)))
onh=lambda x,y,k=4:(lambda q:V((x,y,qm(onhead(q.x,q.y,5+k/hq)).z)))(qi((x,y,0)))
rw=random.Random(9); HCc=qm(V((XQ-1,352,-30))); HTs=SO.HT
def hug(p,m,lo=1.5,add=0.):      # 頭の丸みに そわせる: m=頭の皮からの高さ
    if p.y>G['ch']-14: return p
    d=p-HCc; L_=d.length
    if L_<1: return p
    d=d/L_; h_=HTs.ray_cast(HCc+d*260,-d)
    if h_[0] is None: return p
    R_=(h_[0]-HCc).length; wb=min(1,max(0,-d.z*2)); w=(1-sst(EYQ-46,EYQ-6,p.y))*(1-wb)+(1-sst(EYQ-88,EYQ+6,p.y))*wb; m_=(m(d) if callable(m) else m)+add; t=L_+(R_+m_-L_)*w; return HCc+d*max(t,R_+lo+add*.6)
def wlk(P,w,wt,tn=0.,ctr=None,seg=26,prof=((0,.10),(.10,.55),(.30,.92),(.52,1.),(.70,.80),(.84,.48),(.94,.20),(1,.01)),th=.16,gl=.0,st=.105,mat=None,nc=8,tp=0.,hg=None):
    '''幅の広い毛束: 平たい面の中に 毛筋(明暗)が流れる'''
    Q=cat(P,seg); vs=[];cs=[];fs=[]; m=nc+4; T_=tn if callable(tn) else (lambda t:tn); a_=[rw.uniform(-1,1) for _ in range(nc+1)]; b_=[rw.uniform(-1,1) for _ in range(nc+1)]; a_=[x*(1 if x>0 else 1.35) for x in a_]
    for i,p in enumerate(Q):
        t=i/seg; d=(Q[min(seg,i+1)]-Q[max(0,i-1)]).normalized(); o=ctr(p); o=o-d*o.dot(d); o=o.normalized() if o.length>1e-3 else V((0,0,1)); sv=d.cross(o); r_=w*I(t,[a for a,_ in prof],[b for _,b in prof])
        for j in range(nc+1):
            b=-1+2*j/nc; k_=st*(a_[j]*(1-sst(.3,.9,t)*.6)+b_[j]*sst(.2,.8,t)*.8); q_=p+sv*r_*b+o*r_*th*(1-b*b); vs.append(q_ if hg is None else hug(p+sv*r_*b,hg,2.,r_*th*(1-b*b))); cs.append((1.,.5+T_(t)+k_+gl*exp(-((t-.20)/.07)**2)*(1+.5*a_[j])-(.03 if abs(b)==1 else 0)-tp*t*t,.5))
        L0,R0=vs[-nc-1],vs[-1]; vs+=[R0-o*.12,p-o*(r_*th*.30+.5) if hg is None else hug(p-o*(r_*th*.30+.5),(lambda d:(hg(d) if callable(hg) else hg)-1.8),.2),L0-o*.12]; cs+=[(1.,.46+T_(t),.5)]*3      # ふちの点を分けて 横が黒くならないように
    m=nc+4
    for i in range(seg):
        for k_ in [*range(nc),nc+1,nc+2]: fs.append((i*m+k_,i*m+k_+1,(i+1)*m+k_+1,(i+1)*m+k_))
    fs+=[tuple(range(m))[::-1],tuple(seg*m+k_ for k_ in range(m))]; B.put('head',mat or HA_,vs,fs,cs,True,wt(vs)); B.keep=set(getattr(B,'keep',()))|{len(B.P)-1}
QB().sheet('head',HA_,cap,40,14,3,0,0,lambda u,v:.05*sin(u*90)-.02,True,cu=True,wt=lambda T:rigid(B,'head',len(T)))
q_=B.P[-1]; B.P[-1]=(q_[0],q_[1],[hug(p,1.2,.9) for p in q_[2]],q_[3],q_[4],q_[5])
EX('maegami1' if AN==1 else 'maegami')
# --- 頭のうしろ半分をおおう幕(女王と同じ形)。耳のうしろから すきまなく ---
YH=[352,400,450,500,560]; hW=lambda y:I(y,YH,[59,63,70,78,82]); hC=lambda y:I(y,YH,[-30,-34,-48,-66,-88]); hD=lambda y:I(y,YH,[56,58,54,50,42]); el_=lambda y:sqrt(max(.0,1-((352-min(y,352))/66)**2))
def mk_(u,v): y=287+(I(abs(u),[0,.35,1],[424,500,515] if AN==1 else [560,546,520])+34*abs(sin(u*14))-287)*v; e=el_(y); q=u*pi/2*1.20; st=2.4*sin(u*31)+1.7*sin(u*67+1.3); return V((XQ-1+sin(q)*hW(y)*e,y,hC(y)-cos(q)*(hD(y)-5-22*sst(.42,.85,v))*e-st*sst(.03,.2,v)*(1-sst(.42,.85,v))))
def mkf(u,v): p=mk_(2*u-1,v); return p,(p-V((XQ-1,p.y,hC(p.y)+20))).normalized()
QB().sheet('head',HA_,mkf,110,24,2,0,0,lambda u,v:.02+.07*sin((2*u-1)*31+.6)+.08*sin((2*u-1)*73+2)+.05*sin(u*250)+.0*v,True); B.WT[len(B.P)-1]=hbk(B.P[-1][2]); q_=B.P[-1]; B.P[-1]=(q_[0],HN_,[hug(p,1.6,1.) if p.y<EYQ else p for p in q_[2]],q_[3],q_[4],q_[5])
def bz(p,k=6):      # 束を この幕の外がわへ出す
    q=qi(p); o=abs(q.x-XQ+1); y=q.y; w=hW(y)*el_(y); m=1-sst(HY(330),HY(430),p.y)
    if y<289 or m<=0: return p if y>=289 else V((p.x,max(p.y,qm((0,289,0)).y),p.z))
    z=hC(y)-hD(y)*el_(y)*sqrt(max(0,1-(o/max(w,1))**2)) if o<w else hC(y); z=(z+31)*hq-31-k; return V((p.x,p.y,p.z+(min(p.z,z)-p.z)*m))
if AN==1:
    za=hz(-14,116,3)
    for P,w in (([(-12,119,0),(-27,110,3),(-36,96,2),(-31,84,0),(-20,76,-2),(-7,72,-3)],5.6),([(-15,117,1),(-24,106,5),(-25,94,4),(-16,85,3),(-1,84,2)],3.6)): lock(B,[(X+x,y,za+z) for x,y,z in P],w,R1('head'),.05,.5,lambda p:V((0,0,1)),seg=16,mat=HA_,prof=((0,.35),(.25,.9),(.45,1.),(.7,.62),(.88,.3),(1,.02)))
KB0=len(B.P)
W_h=lambda y:I(y,[110,160,220,300,400,500,620,760,900],[40,70,92,140,200,232,240,226,200]); G_h=lambda y:I(y,[110,290,360,460,560,700,900],[0,0,24,52,66,74,80] if AN==1 else [0,0,14,34,42,46,56])
Z0=lambda y:I(y,[104,130,160,200,256,290,330,400,500,620,760,900],[-60,-82,-90,-98,-112,-128,-152,-200,-258,-300,-318,-312])
PR=((0,.08),(.08,.50),(.22,.86),(.46,1.),(.66,.84),(.80,.56),(.91,.26),(1,.01)); OY=G['ch']-256
oL=lambda o,y:(lambda W_,k_:o+(W_*tanh(o/W_)-o)*k_)(I(y,[110,130,150,170,200,230,270],[34,52,64,72,84,104,140]),1-sst(230,290,y))
def whorl(Q3):      # つむじから つなげる
    q0=qi(Q3[2].lerp(Q3[1],.35)); E1=V(((q0.x-XQ+1)/64,(q0.y-352)/66,(q0.z+30)/70)).normalized(); go=ovr(W0,E1,1.); return [qm((lambda d:V((XQ-1+d.x*60*rr,352+d.y*67*rr,-31+d.z*(70 if d.z>0 else 70)*rr)))(go(t))) for t,rr in ((.25,1.04),(.52,1.055),(.80,1.06))]+Q3[2:]
# 前髪の下地: 横から見ても おでこが見えないように, 頭の丸みに そった面
def bsh(u,v):
    a=radians(-112+224*u); y1=EYQ+I(abs(degrees(a)),[0,20,34,50,70,112],[-37,-38,-24,-13,-4,6]); y0=EYQ-(EYQ-HCc.y)*0-88*TS; y=y0+(y1-y0)*v; p=V((HCc.x+sin(a)*70,y,HCc.z+cos(a)*70)); return hug(p,3.6+4.5*max(0,cos(a))*v,2.),V((sin(a),-.15,cos(a)))
B.sheet('head',HA_,bsh,60,14,1.2,0,0,lambda u,v:.05*sin(u*61)+.05*sin(u*137+1)-.05*v,True); B.WT[len(B.P)-1]=rigid(B,'head',len(B.P[-1][2]))
for sd in (-1,1):
    ctr=lambda p,sd=sd:(V((p.x-X,(p.y-HC.y)*.4 if p.y<HC.y else 0,p.z+30)) if p.y<HY(330) else V((p.x-X,0,p.z+30)).lerp(V((sd*30,-10,-90)),sst(HY(330),HY(430),p.y)))
    for i in range(8):      # 下の層(影): すきまを うめる広い束
        a=(i+.5)/8; y1=(I(a,[0,.5,1],[520,560,440]) if AN==1 else I(a,[0,.5,1],[600,680,600]))+rg.uniform(-40,40); ph=rg.uniform(0,6); P=[]
        for j in range(9): t=j/8; y=122+(y1-122)*t; o=G_h(y)+a*(W_h(y)*(.74 if AN==1 else .92)-G_h(y)); P.append(tuple(bz(hp_(512+sd*(oL(o,y)+16*sin(t*5+ph)*sst(.3,1,t)),y,(Z0(y)+52*sst(170,300,y)+6)*(1-.42*a**2.2)),2)))
        wlk(P,(27 if AN==1 else 38)*kk,hbk,-.075+rg.uniform(-.02,.02),ctr,22,PR,.14,mat=HN_,hg=3.2+i%2)
    KU1=(      # 第1: 絵のうしろ姿を 1束ずつ読んだ線(よこ, たて) 太さ 手前
        ([(9,112),(15,200),(46,310),(92,430),(136,530),(166,606),(146,672),(98,712),(92,756),(124,778),(152,762)],25,8),([(7,112),(10,215),(38,330),(66,440),(92,536),(74,620),(56,680),(70,728),(100,726)],20,13),
        ([(18,110),(42,200),(84,320),(140,440),(206,540),(232,620),(204,690),(170,722),(176,758),(208,752)],24,4),([(26,110),(62,210),(122,330),(200,440),(262,530),(318,600),(356,628),(374,606),(366,584)],25,2),
        ([(34,112),(76,200),(148,290),(226,376),(290,452),(306,524),(276,566),(290,596),(322,590)],23,2),([(40,114),(84,190),(156,268),(238,342),(296,412),(334,438),(350,414),(338,396)],20,5),([(44,116),(88,182),(140,232),(190,270),(210,316),(190,352),(160,352)],15,9),
        ([(12,111),(28,210),(58,330),(106,450),(150,560),(196,650),(236,694),(270,690),(276,664)],19,16),([(30,111),(64,200),(118,300),(182,400),(236,490),(250,560),(222,606),(192,600)],18,14),([(11,111),(24,210),(58,330),(84,450),(110,560),(118,650),(150,716),(186,716)],16,20))
    KU0=(([(12,112),(30,210),(76,340),(150,484),(196,622),(172,735),(118,792),(92,770)],40,0),([(26,110),(58,200),(116,318),(204,440),(252,545),(276,640),(338,690),(372,650)],36,4),([(34,112),(74,190),(150,280),(242,382),(318,462),(342,548),(300,602),(268,586)],36,4),([(42,116),(80,184),(150,260),(246,332),(306,398),(322,440),(296,462)],28,8),
        ([(8,112),(16,200),(34,310),(92,430),(148,545),(120,650),(62,722),(66,772),(100,764)],38,10),([(18,110),(40,190),(78,300),(158,440),(186,560),(140,660),(86,712),(92,746)],36,8),
        ([(6,112),(12,215),(26,350),(52,470),(66,545),(48,584),(26,566)],28,16),([(14,111),(28,190),(52,300),(110,420),(176,500),(214,590),(196,650),(162,652)],30,16),([(30,111),(64,190),(130,300),(200,384),(262,424),(290,480),(264,512)],27,14),([(10,111),(22,210),(48,340),(120,480),(150,580),(196,670),(252,700),(276,672)],25,20))
    for i,(P,w,ly) in enumerate(KU1 if AN==1 else KU0):
        Q3=whorl([bz(hp_(512+sd*oL(o,y),y,(Z0(y)+7-ly*1.15*sst(150,300,y))*(1-.40*min(1,o/370)**1.6)),4+ly*.25) for o,y in P])
        wlk([tuple(q) for q in Q3],w*(1.22 if AN==1 else 1)*kk,hbk,(.05,.0,.03,-.03)[i%4],ctr,44 if AN==1 else 32,PR if AN!=1 else ((0,.08),(.08,.50),(.22,.90),(.42,1.),(.60,.86),(.76,.66),(.89,.40),(.96,.18),(1,.01)),.15,gl=.0,st=.15,tp=.05,hg=5.5+(i*3%7)*.75)
        if AN==1:      # 前髪と同じ 細い筋(濃い線と 明るい線)
            m_=len(Q3)
            for u_,h_,t_ in ((-.52,.075,-.12),(.02,.06,.10),(.50,.075,-.10)):
                N=[]
                for q in range(m_):
                    a=Q3[max(0,q-1)]; b=Q3[min(m_-1,q+1)]; d=(b-a).normalized(); o=ctr(Q3[q]); o=o-d*o.dot(d); o=o.normalized(); w_=w*kk*I(q/(m_-1),[x for x,_ in PR],[y for _,y in PR]); N.append(Q3[q]+d.cross(o)*u_*w_+o*(w_*.15*(1-u_*u_)+1.0))
                lock(B,[tuple(p) for p in N[3:]],w*h_*kk,hbk,t_,.35,ctr,seg=26,prof=((0,.02),(.15,.8),(.6,1.),(.85,.5),(1,.01)),mat=HN_)
        # 束から わかれる細い毛
        e=Q3[-5:]; g=1 if i%2 else -1; wlk([tuple(q+V((sd*g*w*kk*(.55+.16*j),(4+5*j)*kk,2+j))) for j,q in enumerate(e)],w*.26*kk,hbk,.03,ctr,18,((0,.05),(.3,.8),(.6,1.),(.85,.5),(1,.01)),.2,nc=3)
    s='L' if sd>0 else 'R'
    for i,(P,w) in enumerate((([(66,206),(120,236),(184,256),(214,286),(208,318),(190,336)],9),([(84,250),(160,318),(240,356),(286,396),(288,436),(258,458)],15),([(110,310),(226,424),(306,498),(351,536),(342,574),(320,590)],19),([(110,400),(232,510),(300,584),(326,620),(302,644)],16),([(100,480),(208,600),(276,668),(336,684),(366,650)],11),([(90,500),(176,612),(216,688),(238,716)],11))):
        z0=-84-(i%3)*10; z1=-140-16*(i%4); m=len(P); Q3=[bz(hp_(512+sd*o,y,z0+(z1-z0)*sst(0,.7,j/(m-1))),8) for j,(o,y) in enumerate(P)]; wlk([tuple(q) for q in Q3],w*kk,hr_(s),(.05,.0,.03)[i%3],lambda p:V((0,-.15,1)),28,((0,.05),(.16,.5),(.42,1.),(.64,.84),(.82,.46),(1,.01)),.14,nc=6)
    # 横: こめかみから うしろへ流れる束と ほおの先細りの毛 (横の絵の よこ,たて)
    def sp_(ax_,y,k=0): 
        z=475-ax_; y=y+OY; r=I(y-G['ch'],[-150,-120,-60,0,60,150,300],[24,44,61,67,84,118,170]); u=(z+31)/86; return V((X+sd*(r*sqrt(max(.12,1-u*u)) if y<G['ch']+30 else r)+sd*k,y,z))
    for P,w,k_,tn,b,pr in (
        ([(478,104),(505,136),(532,186),(552,250),(566,330),(580,420)],21,0,-.05,'hr',0),([(462,112),(486,146),(512,190),(530,250),(540,330),(546,400)],19,2,-.02,'hr',0),
        ([(498,190),(512,232),(524,290),(536,350),(560,410)],15,5,-.03,'hr',0),([(488,186),(500,226),(508,280),(512,340),(526,392)],13,6,.03,'hr',0),
        ([(452,176),(486,196),(530,220),(580,256),(636,306),(680,358),(686,392)],11,9,.05,'hr',1),([(468,170),(506,200),(546,248),(590,318),(646,404),(708,486)],14,7,.02,'hr',1),
        ([(484,190),(487,214),(481,238),(470,252)],6,8,.05,'hs',1),([(493,192),(498,222),(491,252),(478,272)],7.5,8,.0,'hs',1),([(500,196),(507,232),(503,270),(490,302)],8,8,.04,'hs',1)):
        Q3=[sp_(a,y,k_) for a,y in P]; wlk([tuple(q) for q in Q3],w*(kk if pr==0 else kk*1.05),(hr_ if b=='hr' else hs_)(s),tn,lambda p,sd=sd:V((sd,-.05,(p.z+30)*.006)),22,((0,.05),(.16,.6),(.40,1.),(.64,.82),(.84,.42),(1,.01)),.15,gl=.05 if w>12 else 0,nc=6 if w>9 else 4,hg=4.5+k_*.7)
# 絵の横の りんかくに そろえる: 高さごとに いちばん うしろの出っぱりを はかって ちぢめる
_h=SO.head(SD['head'][0]); print('頭の骨',[(int(v),int(abs(_h[abs(_h[:,1]-G['ch']-v)<6][:,0]-X).max()),int(-_h[abs(_h[:,1]-G['ch']-v)<6][:,2].min())) for v in (-145,-130,-115,-100,-80,-60)],round(hq,3))
_a=np.concatenate([np.array([tuple(v) for v in q[2]]) for q in B.P[KB0:]]); _y=np.linspace(G['ch']-160,G['ch']+160,33); _e=[]
for v in _y: h_=_a[(abs(_a[:,1]-v)<8)]; _e.append(-np.percentile(h_[:,2],1) if len(h_)>8 else np.nan)
_e=np.array(_e); print('うしろの ふくらみ',[(int(v-OY),int(e)) for v,e in zip(_y,_e) if e==e][::3])
print('髪',len(B.P))
