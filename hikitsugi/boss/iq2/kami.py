# 後ろ髪: 頭から腰までは ひとつながりの幕, そこから大きな束に分かれて流れる
HN='r_iqNp' if F2 else 'r_iqNh'
YH=[352,400,450,500,560,640,740,860,1000,1140]
hW=lambda y:I(y,YH,[67,70,76,88,104,120,134,146,152,150]); hC=lambda y:I(y,YH,[-30,-36,-58,-84,-112,-146,-176,-204,-224,-234]); hD=lambda y:I(y,YH,[75,76,80,82,74,66,60,54,50,46])
hS=lambda y:34*sin((y-520)/150)*sst(520,760,y)
_h0=lambda P:(lambda A,L_,R_:np.stack([ (lambda t:a*(1-abs(t))+(l if t>0 else r)*abs(t))(max(-1,min(1,(p.x-X)/130))*sst(430,620,p.y)*.7) for p,a,l,r in zip(P,A,L_,R_)]))(hb(P),hr('L')(P),hr('R')(P))
_hc=flex(B,[(80,[f'skC{i}L' for i in (1,2,3,4)]),(-80,[f'skC{i}R' for i in (1,2,3,4)]),(145,[f'skB{i}L' for i in (1,2,3,4)]),(-145,[f'skB{i}R' for i in (1,2,3,4)])],-40,(540,640,'chest'))
hbw=lambda P:(lambda W0,W1:np.stack([(lambda m:a*(1-m)+b*m)(.72*sst(470,660,p.y)) for p,a,b in zip(P,W0,W1)]))(_h0(P),_hc(P))      # 後ろ髪はマントといっしょに動く(中へ沈まない)
def mk_(u,v,k=0):
    y=287+(I(abs(u),[0,1],[930,760])+190*(1-abs(((u*5.5+99.5)%1)*2-1))**.8+34*sin(u*9+1)-287)*v; el=sqrt(max(.0,1-((352-min(y,352))/66)**2)); e=1-abs(u)**2.4; q=u*pi/2*1.06; w,d=(hW(y)+k)*el,(hD(y)+k)*el; st=2.6*sin(u*31)+1.8*sin(u*67+1.3); return V((X-1+sin(q)*w+hS(y)+(16*sin((y-640)/82+u*4)+9*sin((y-640)/47+u*9))*sst(660,860,y),y,hC(y)-cos(q)*d-st*sst(.03,.2,v)-11*sin((y-640)/82+u*7+1.2)*sst(660,860,y)))
tk_=lambda u:.09*sin(u*31+.6)+.07*sin(u*67+2)+.05*sin(u*131)
def mkf(u,v): p=mk_(2*u-1,v); c=V((X-1+hS(p.y),p.y,hC(p.y)+20)); return p,(p-c).normalized()
B.sheet('head',HA,mkf,150,34,2,0,0,lambda u,v:.10+.10*sin(((2*u-1)*5.5+99.5)*2*pi+1.2)*sst(.5,.8,v)+tk_(2*u-1)*sst(0,.1,v)-.02*v,True); B.WT[len(B.P)-1]=hbw(B.P[-1][2])
rg=random.Random(11); HP_=((0,.02),(.10,.45),(.24,.85),(.5,1.),(.72,.86),(.88,.48),(1,.02))
def nag(u0,y0,u1,y1,w,k,ph,A,tn,hook=0,n=26):
    """幕の上を流れる束: 横の位置 u0→u1, 高さ y0→y1"""
    P=[]
    for i in range(10):
        t=i/9; y=y0+(y1-y0)*t; u=u0+(u1-u0)*sst(0,1,t); q=u*pi/2*1.06; k_=k; k=k-(k+9)*(1-sst(0,.22,t)); x=X-1+sin(q)*(hW(y)+k)+hS(y)+A*sin(t*5.6+ph)*sst(.08,.55,t)+hook*max(0,t-.72)*3.2; z=hC(y)-cos(q)*(hD(y)+k)-6*t-10*sin(t*5+ph)*t; k=k_; P.append((x,y-(abs(hook)*.6*max(0,t-.8)*2),z))
    lock(B,P,w,hbw,tn+.09,.11,lambda p:(p-V((X-1,p.y,hC(p.y)+30))),seg=n,prof=HP_,mat=HN)
for sd,s in ((-1,'R'),(1,'L')):      # 横へ大きく巻く束
    for i,(ex,ey,hk,w) in enumerate(((218,610,58,20),(282,716,74,26),(246,820,64,20),(352,820,90,30),(318,930,76,24),(424,930,100,33),(386,1034,86,26),(478,1044,104,30),(330,1070,70,20))):
        z=-128-11*(i%4); sx,sy=66+i*4,466+i*9; wv=(18,-14,10)[i%3]
        P=[(sx,sy,-116),(sx+(ex-sx)*.24,sy+(ey-sy)*.17,z),(sx+(ex-sx)*.50+wv,sy+(ey-sy)*.36,z-8),(sx+(ex-sx)*.76+wv*.4,sy+(ey-sy)*.56,z-14),(ex-4,sy+(ey-sy)*.78,z-16),(ex+10,ey-8,z-14),(ex-hk*.12,ey+hk*.42,z-10),(ex-hk*.58,ey+hk*.62,z-4),(ex-hk*1.05,ey+hk*.40,z)]
        lock(B,[(X-1+sd*a,y,q) for a,y,q in P],w,cu(s),(.14,.08,.11)[i%3],.07,lambda p:V((0,-.12,1)),seg=32,prof=((0,.3),(.16,.7),(.40,1.),(.62,.95),(.80,.62),(.92,.28),(1,.02)),mat=HA if i%2 else HN)
