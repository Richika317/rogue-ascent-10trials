# 後ろ髪: 頭から腰までは ひとつながりの幕, そこから大きな束に分かれて流れる
HN='r_iqNp' if F2 else 'r_iqNh'
YH=[352,400,450,500,560,640,740,860,1000,1140]
hW=lambda y:I(y,YH,[67,70,76,88,104,120,134,146,152,150]); hC=lambda y:I(y,YH,[-30,-36,-58,-84,-112,-146,-176,-204,-224,-234]); hD=lambda y:I(y,YH,[75,76,80,82,74,66,60,54,50,46])
hS=lambda y:34*sin((y-520)/150)*sst(520,760,y)
_h0=lambda P:(lambda A,L_,R_:np.stack([ (lambda t:a*(1-abs(t))+(l if t>0 else r)*abs(t))(max(-1,min(1,(p.x-X)/130))*sst(430,620,p.y)*.7) for p,a,l,r in zip(P,A,L_,R_)]))(hb(P),hr('L')(P),hr('R')(P))
_hc=flex(B,[(80,[f'skC{i}L' for i in (1,2,3,4)]),(-80,[f'skC{i}R' for i in (1,2,3,4)]),(145,[f'skB{i}L' for i in (1,2,3,4)]),(-145,[f'skB{i}R' for i in (1,2,3,4)])],-40,(540,640,'chest'))
hbw=lambda P:(lambda W0,W1:np.stack([(lambda m:a*(1-m)+b*m)(.72*sst(470,660,p.y)) for p,a,b in zip(P,W0,W1)]))(_h0(P),_hc(P))      # 後ろ髪はマントといっしょに動く(中へ沈まない)
def mk_(u,v,k=0):
    y=287+(I(abs(u),[0,1],[930,760])+190*(1-abs(((u*8.5+99.5)%1)*2-1))**.8+34*sin(u*9+1)-287)*v; el=sqrt(max(.0,1-((352-min(y,352))/66)**2)); e=1-abs(u)**2.4; q=u*pi/2*1.06; w,d=(hW(y)+k)*el,(hD(y)+k)*el; st=2.6*sin(u*31)+1.8*sin(u*67+1.3); return V((X-1+sin(q)*w+hS(y)+(16*sin((y-640)/82+u*4)+9*sin((y-640)/47+u*9))*sst(660,860,y),y,hC(y)-cos(q)*d-st*sst(.03,.2,v)-11*sin((y-640)/82+u*7+1.2)*sst(660,860,y)))
tk_=lambda u:.07*sin(u*31+.6)+.08*sin(u*73+2)+.07*sin(u*127+.4)
def mkf(u,v): p=mk_(2*u-1,v); c=V((X-1+hS(p.y),p.y,hC(p.y)+20)); return p,(p-c).normalized()
B.sheet('head',HA,mkf,170,34,2,0,0,lambda u,v:.10+.10*sin(((2*u-1)*8.5+99.5)*2*pi+1.2)*sst(.5,.8,v)+tk_(2*u-1)*sst(0,.1,v)-.02*v,True); B.WT[len(B.P)-1]=hbw(B.P[-1][2])
rg=random.Random(11); HP_=((0,.02),(.10,.45),(.24,.85),(.5,1.),(.72,.86),(.88,.48),(1,.02))
def nag(u0,y0,u1,y1,w,k,ph,A,tn,hook=0,n=26):
    """幕の上を流れる束: 横の位置 u0→u1, 高さ y0→y1"""
    P=[]
    for i in range(10):
        t=i/9; y=y0+(y1-y0)*t; u=u0+(u1-u0)*sst(0,1,t); q=u*pi/2*1.06; k_=k; k=k-(k+9)*(1-sst(0,.22,t)); x=X-1+sin(q)*(hW(y)+k)+hS(y)+A*sin(t*5.6+ph)*sst(.08,.55,t)+hook*max(0,t-.72)*3.2; z=hC(y)-cos(q)*(hD(y)+k)-6*t-10*sin(t*5+ph)*t; k=k_; P.append((x,y-(abs(hook)*.6*max(0,t-.8)*2),z))
    lock(B,P,w,hbw,tn+.09,.11,lambda p:(p-V((X-1,p.y,hC(p.y)+30))),seg=n,prof=HP_,mat=HN)
# 後ろ髪の上を流れる細い毛(線なし。長さと曲がりを1本ずつ変える)
r2=random.Random(23)
for i in range(34):
    u=-.96+1.92*(i+r2.uniform(-.3,.3))/33; y0=r2.uniform(400,640); y1=I(abs(u),[0,1],[1120,960])+r2.uniform(-110,80); w=r2.uniform(5,10); ph=r2.uniform(0,6.2); P=[]
    for q in range(9):
        t=q/8; p=mk_(max(-1,min(1,u*(1+.10*t))),0) if 0 else None; y=y0+(y1-y0)*t; a_=u*(1+.12*t)*pi/2*1.06; k=-5+10*sst(0,.22,t)+3*sin(t*5+ph); P.append((X-1+sin(a_)*(hW(y)+k)+hS(y)+(16*sin((y-640)/82+u*4)+r2.uniform(4,10)*sin((y-640)/60+ph))*sst(620,860,y)+(30*(1 if u>0 else -1)*max(0,t-.75)*2.2),y,hC(y)-cos(a_)*(hD(y)+k)-11*sin((y-640)/82+u*7+1.2)*sst(660,860,y)))
    lock(B,P,w,hbw,.16+r2.uniform(-.05,.05),.30,lambda p:(p-V((X-1,p.y,hC(p.y)+30))),seg=20,prof=((0,.02),(.12,.6),(.4,1.),(.7,.8),(.88,.4),(1,.01)),mat=HN)
for sd,s in ((-1,'R'),(1,'L')):      # 横へ大きく巻く束
    for i,(ex,ey,hk,w) in enumerate(((196,616,48,13),(250,716,62,16),(222,816,54,13),(306,820,74,18),(276,930,64,15),(366,930,80,19),(330,1034,72,16),(404,1040,84,18),(290,1080,60,13))):
        z=-132-13*(i%4); sx,sy=64+i*4,466+i*9; wv=(18,-14,10)[i%3]; rq=random.Random(40+i)
        def path(o=0,h=1.,dy=0,fr=0,ex=ex,ey=ey,hk=hk): 
            hk=hk*h; ex=ex+o; ey=ey+dy; return [(sx+o*.1,sy,-116),(sx+(ex-sx)*.24,sy+(ey-sy)*.17,z+fr),(sx+(ex-sx)*.50+wv,sy+(ey-sy)*.36,z-8+fr),(sx+(ex-sx)*.76+wv*.4,sy+(ey-sy)*.56,z-14+fr),(ex-4,sy+(ey-sy)*.78,z-16+fr),(ex+10,ey-8,z-14+fr),(ex-hk*.12,ey+hk*.42,z-10+fr),(ex-hk*.58,ey+hk*.62,z-4+fr),(ex-hk*1.05,ey+hk*.40,z+fr)]
        L_=lambda P,w_,tn,seg,mt,th: lock(B,[(X-1+sd*a,y,q) for a,y,q in P],w_,cu(s),tn,th,lambda p:V((0,-.12,1)),seg=seg,prof=((0,.3),(.16,.7),(.40,1.),(.60,.86),(.76,.50),(.90,.18),(1,.01)),mat=mt)
        L_(path(),w,(.13,.08,.11)[i%3],30,HA if i%2 else HN,.08)
        for j,(o,h,dy,k) in enumerate(((-15,.66,-26,.26),(12,1.22,16,.24),(-6,1.48,36,.20),(21,.86,-8,.17),(-24,1.05,8,.15),(6,.52,-40,.14))): L_(path(o*rq.uniform(.8,1.2),h,dy*rq.uniform(.7,1.3),4+j*1.6),w*k,(.13,.20,.10,.17,.15,.19)[j],24,HN,.22)      # 細い毛先
