# 胸の飾り: ひし形の宝石と金わく / 葉のある彫金 / 破れたふち (絵から読んだ まん中からのよこ, 高さ)
def _sz(x,y,k=0.):
    q=[r[0].z for dx,dy in ((0,0),(2,0),(-2,0),(0,2),(0,-2)) for r in (BT.ray_cast(V((X+x+dx,y+dy,500)),V((0,0,-1))),) if r[0] is not None]; q.sort(); return (q[len(q)//2] if q else 20)+k
def hisi_(b,y0,yc,y1,w,gw,gh,k=3.,h=5.,gd=8.,mt=None,cur=.0,tail=.5):
    """大きな ひし形: 上から下まで まっすぐな面に 立てる(下を向かない)"""
    za,zb=_sz(0,y0),_sz(0,y1); ch=lambda y:za+(zb-za)*(y-y0)/(y1-y0); up=max(0,max(_sz(0,y0+(y1-y0)*i/8)-ch(y0+(y1-y0)*i/8) for i in range(9))); zz=lambda x,y:max(ch(y)+up,_sz(x,y)-1.)+k; H0,H1=yc-y0,y1-yc
    half=[(0,y0),(w*.13,yc-H0*.72),(w*.30,yc-H0*.44),(w*.52,yc-H0*.20),(w*.72,yc-H0*.09),(w,yc),(w*.70,yc+H1*.08),(w*.50,yc+H1*.17),(w*.30,yc+H1*.36),(w*.12,yc+H1*.66),(0,y1)]
    O=[(X+a,c) for a,c in half]+[(X-a,c) for a,c in half[-2:0:-1]]; hl=[(X,yc-gh*.93),(X+gw*.93,yc),(X,yc+gh*.93),(X-gw*.93,yc)]
    plate_(b,[(O,[hl])],lambda x,y,z=0:V((x,y,zz(x-X,y)+z)),h=h,th=4,mat=GD,st=max(3.,w/6),dbl=1)
    c=ch(yc)+up+k; s=(zb-za)/(y1-y0); P=lambda x,y,z:(X+x,yc+y,c+s*y+z); G4=[(0,-gh),(gw,0),(0,gh),(-gw,0)]
    hull_(b,mt or GR,[P(a,e,-1) for a,e in G4]+[P(a,e,h*.55) for a,e in G4]+[P(0,-gh*.22,h*.55+gd),P(0,gh*.22,h*.55+gd)])
    for q_ in ((0,1),(1,0)): c_=V(P(0,0,h*.55+gd+.5)); u_=V((q_[0]*gw*.62,q_[1]*gh*.62,q_[1]*gh*.62*s)); blade(b,[c_-u_,c_,c_+u_],[.12,gw*.075,.12],[.1,.5,.1],(0,0,1),'r_anW' if AN<3 else 'r_anWg',.3)
    for sd in (1,-1):      # わくの内がわの ふちどり と 小さなつめ
        for (a,e),(f,g) in zip(G4,G4[1:]+G4[:1]): 
            if sd>0: B.rod(b,GD,[P(a*1.02,e*1.02,h*.6),P((a+f)*.51,(e+g)*.51,h*.75),P(f*1.02,g*1.02,h*.6)],[(max(.7,w*.045),)*2]*3,.05,6,1); fix_(len(B.P)-1,b)
        for a,e,dx,dy in ((w*.62,-H0*.12,w*.24,-H0*.20),(w*.60,H1*.10,w*.22,H1*.16)): blade(b,[V(P(sd*a,e,1)),V(P(sd*(a+dx*.7),e+dy*.4,2)),V(P(sd*(a+dx*.75),e+dy,0))],[w*.07,w*.055,.2],[2,1.6,.2],(0,0,1))
def hak_(LS,k=3.1,wm=1.,lv=1.,mir=True,tone=0.,sd_=(1,-1)):
    """彫金の葉: 太さの変わる茎に 反った葉を左右へ 重ねていく"""
    for P,w in LS:
        w*=wm
        for sd in sd_:
            L=sum(hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(len(P)-1)); n=max(6,int(L/2.2)); a=cat2(P,n); Q=[V((X+sd*x,y,_sz(sd*x,y,k))) for x,y in a]; m=len(Q)
            for _ in range(2): Q=[Q[0]]+[V((Q[i].x,Q[i].y,(Q[i-1].z+Q[i].z*2+Q[i+1].z)/4)) for i in range(1,m-1)]+[Q[-1]]
            B.rod('chest',GD,[tuple(q) for q in Q],[(max(.35,w*I(i/(m-1),[0,.2,.6,1],[.5,1.,.8,.2])),)*2 for i in range(m)],tone,7,1); k_=len(B.P)-1; B.WT[k_]=bw(B.P[k_][2]); B.keep.add(k_)
            st=max(2,int(w*2.7/ (L/(m-1)))); g=1
            for i in range(1,m-1,st):
                g=-g; (x0,y0),(x1,y1)=a[i-1],a[i+1]; l=max(.01,hypot(x1-x0,y1-y0)); tx,ty=(x1-x0)/l,(y1-y0)/l; x,y=a[i]; e=w*lv*(3.6+1.5*((i*7)%3))*I(i/(m-1),[0,.25,.7,1],[.65,1.,.85,.6]); T3=[]
                for f,s in ((-.12,.0),(.40,.42),(.86,.92),(.92,1.62)): xx,yy=x+(tx*f-ty*g*s*.62)*e,y+(ty*f+tx*g*s*.62)*e; T3.append(V((X+sd*xx,yy,_sz(sd*xx,yy,k+w*(.5+1.0*sin(pi*min(1,f*1.05))))))) 
                blade('chest',T3,[w*.80,w*.92,w*.55,.10],[w*.8,w*.7,w*.42,.1],(sd*x/110,-.1,1),tone=.03*g,wt=bw,seg=6)
def uzu_(cx,cy,r,w,k=1.4,q=1.55,d=1):
    """うずまき: 外から まん中の玉へ"""
    return ([(cx+d*cos(t)*r*(1-.62*t/(2*pi*q)),cy+sin(t)*r*(1-.62*t/(2*pi*q))) for t in [2*pi*q*i/18 for i in range(19)]],w)
def yabu_(P,dn,l0,l1,mat,seed,inn=5.,k=1.5,st=3.,tone=0.,edge=None):
    """やぶれたふち: P=布のふち, dn=+1 下へ / -1 上へ 裂けてのびる"""
    r=random.Random(seed)
    for sd in (1,-1):
        L=sum(hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(len(P)-1)); n=int(L/st); a=cat2(P,n); O=[(x,y-dn*inn) for x,y in a[::3]]+([(a[-1][0],a[-1][1]-dn*inn)] if (len(a)-1)%3 else []); J=[]
        for i,(x,y) in enumerate(a):
            e=min(1,i/3,(len(a)-1-i)/3+.25); c=i%4; v=((l0+(l1-l0)*r.random()**2.2*1.4) if c==2 else r.uniform(.2,.75)*l0 if c==0 else r.uniform(-1.2,l0*.6))*e; J.append((x+r.uniform(-.55,.6)*st+(.5*v*.5 if c==2 else 0),y+dn*v))
        cloth_([([(X+sd*x,y) for x,y in O+J[::-1]],[])],lambda x,y:V((x,y,_sz(x-X,y,k))),mat,mat,wt=bw,step=3.6,tone=lambda x,y:tone,th=.7)
        if edge:
            Q=[V((X+sd*x,y,_sz(sd*x,y,k+.5))) for x,y in J]; B.rod('chest',GD,[tuple(q) for q in Q],[(edge*(1. if i%4 else .6),)*2 for i in range(len(Q))],-.08,5,1); k_=len(B.P)-1; B.WT[k_]=bw(B.P[k_][2]); B.keep.add(k_)
