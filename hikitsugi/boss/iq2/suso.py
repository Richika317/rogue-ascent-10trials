# スカート: 大きな花びらの布を3段。すそはとがって外へはね, ふちは波うつ
RX=lambda y:I(y,[640,700,760,860,960,1080,1200,1300,1405],[78,108,136,186,244,318,402,482,560]); RZ=lambda y:I(y,[640,700,760,960,1180,1405],[70,80,90,112,150,196]); RZK=lambda y:I(y,[640,700,760,960,1180,1405],[72,86,96,130,204,320])
def SS(a,y,k=0,sd=0): q=radians(a); k=k*sst(634,760,y); f,b=max(0,cos(q)),max(0,-cos(q)); z=RZ(y)*f-RZK(y)*b; x=sin(q)*(RX(y)+k); g=I(y,[730,780,900,1100,1405],[0,24,40,46,60])*max(0,min(1,cos(q)*2)); x=sd*max(sd*x,g) if sd else x; return V((X-1+x,y,-6+z+cos(q)*k))
def und(u,v): a=64+232*u; y=724+(hem(a)-20-724)*v; return SS(a,y,-20+7*v*sin(u*44))
ruffle(B,BL,und,80,12,fx,lambda u,v:-.10+.10*sin(u*44+1)*v,BL,-.02)
for sd in (-1,1):
    P=lambda a0,a1,y0,y1,w0,w1,**k:panel(B,lambda a,y,k,sd=sd:SS(a,y,k,sd),sd*a0,sd*a1,y0,y1,w0,w1,fxL,**k)
    for q,(a0,a1,y1,w1,tn) in enumerate(((26,24,1412,74,-.02),(50,46,1424,104,-.08),(80,76,1420,126,-.02),(112,112,1416,132,-.09),(146,138,1412,112,-.03))): P(a0,a1,650,y1,30,w1,k=-4+7*(q%2),nf=.95,amp=9,drop=.26,p=1.1,edge=15,ek=2.0,tone=tn,ph=q*1.7,wm=w1*.86,nu=38,nv=26,mat=LB_ if F2 and q in (1,3) else WH)
    for q,(a0,a1,y1,w1,tn) in enumerate(((36,34,1236,78,.05),(68,66,1262,100,-.01),(104,100,1214,108,.05),(142,136,1220,104,-.01))): P(a0,a1,644,y1,28,w1,k=(20+8*(q%2)) if a0<120 else 8,nf=.85,amp=8,drop=.38,p=1.05,edge=16,ek=1.6,tone=tn,ph=q*2.1+.6,wm=w1*.9,nu=34,nv=22)
    for q,(a0,a1,y1,w1,tn) in enumerate(((30,30,992,54,.09),(58,60,1034,76,.04),(94,96,986,82,.10),(134,138,972,86,.05))): P(a0,a1,636,y1,24,w1,k=(44+8*(q%2)) if a0<120 else 16,nf=.8,amp=7,drop=.46,p=1.05,edge=13,ek=1.35,tone=tn,ph=q*1.3+2,wm=w1*.92,nu=30,nv=18)
    P(48,42,630,822,28,56,k=64,nf=.8,amp=6,drop=.46,edge=10,ek=1.2,tone=.12,ph=.8,wm=54)
    def fall_(edge,att,n,A0,A1,wt,W,mat=WH,ph=0,nu=90,sd=sd):
        def fn(u,v):
            t=u; q=2*pi*n*t+ph; A=A0+(A1-A0)*t; e=V(edge(t)); a=V(att(t)); saw=sin(q)+.28*sin(2*q); h=e+V((sd*A*saw,-A*.40*cos(q),W*(cos(q)*.55+.6)*(.45+.55*t))); return a.lerp(h,v**.85)
        ruffle(B,mat,fn,nu,5,wt,lambda u,v:.0+.15*cos(2*pi*n*u+ph+.9)*v+(.08 if v>.95 else 0),BL,-.02,2.4)
    gx=lambda y:I(y,[730,780,900,1100,1405],[14,28,46,54,72])
    for n_f,(ya,yb_,A0,A1,W_,k_,nn) in enumerate(((744,1398,11,46,40,16,4.5),(716,1180,10,34,34,40,3.3))):
        ed=lambda t,ya=ya,yb_=yb_,A0=A0,A1=A1,k_=k_,n_f=n_f: (lambda y:(X-1+sd*(gx(y)+(A0+(A1-A0)*t)*1.2+n_f*(10+26*t)),y,-6+RZ(y)*.965+k_))(ya+(yb_-ya)*t)
        at=lambda t,ya=ya,yb_=yb_,k_=k_,n_f=n_f: (lambda y:tuple(SS(I(y,[700,900,1400],[36,34,30])+n_f*9,y,k_-6,sd)))(ya-30+(yb_-ya-24)*t)
        fall_(ed,at,nn,A0,A1,fxL,W_,ph=(0,1.6)[n_f])
    yt=1392-BO_; bx=lambda t:I(t,[0,.12,.4,1],[8,40,84 if not F2 else 96,150 if not F2 else 170])
    ed=lambda t:(lambda y:(X-1+sd*bx(t),y,-34-CZb_(y)*.985-10))(yt+(1386-yt)*t); at=lambda t:(lambda y:(X-1+sd*(bx(t)+34+40*t),y,-34-CZb_(y)*.975-2))(yt-46+(1360-yt+20)*t)
    nb_=2.6 if not F2 else 4.5
    def fb__(u,v): t=u; q=2*pi*nb_*t; A=12+28*t; e=V(ed(t)); a=V(at(t)); h=e+V((sd*A*(sin(q)+.28*sin(2*q)),-A*.3*cos(q),-30*(cos(q)*.55+.6)*(.45+.55*t))); return a.lerp(h,v**.85)
    ruffle(B,WH,fb__,72,5,fc_,lambda u,v:.0+.15*cos(2*pi*nb_*u+.9)*v+(.08 if v>.95 else 0),BL,-.02,2.4)
