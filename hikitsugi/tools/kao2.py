# アストラルの顔の絵(目・まゆ・口・ほお)を 手本の元の大きさの絵から 測って 左右そろえて 描く。kao_kaku.py から使う
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageChops
from scipy.interpolate import PchipInterpolator,CubicSpline
W,H=2048,1664;S=2;SW,SH=W*S,H*S;SKIN=(255,238,230)
def lay():return Image.new('L',(SW,SH),0)
def sp(L,m=80,closed=False):
    L=np.array(L,float);L=np.r_[L,L[:1]] if closed else L;s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1)**.5)];t=np.linspace(0,s[-1],m)
    return CubicSpline(s,L,bc_type='periodic')(t) if closed else CubicSpline(s,L)(t)
def bl(m,b):return m.filter(ImageFilter.GaussianBlur(b*S)) if b else m
def put(im,m,c,a=1.,b=0):
    m=bl(m,b);m=m.point(lambda v:int(v*a)) if a<1 else m;im.paste(Image.new('RGB',im.size,c),(0,0),m)
def mul(im,m,c,a=1.,b=0):
    k=np.asarray(bl(m,b),'f4')[...,None]/255*a;x=np.asarray(im,'f4');im.paste(Image.fromarray((x*(1-k+k*np.array(c,'f4')/255)).clip(0,255).astype('u1')))
CU,CV=.238,.433
def eye(im,s,kind,rng):
    sq=lambda x:x if x<165 else 165+(x-165)*.97
    X=lambda p:[((.5+s*CU+s*sq(x)*.09*.006)*SW,(CV+y*.09*.00755)*SH) for x,y in p]
    def poly(L,m=120,closed=True):l=lay();ImageDraw.Draw(l).polygon(X(sp(L,m,closed)),fill=255);return l
    def raw(A):l=lay();ImageDraw.Draw(l).polygon(X(A),fill=255);return l
    def line(L,w,tp=(1,1),m=70):      # 太さの変わる線 (w=20倍の絵の px)
        q=sp(L,m);t=np.gradient(q,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;o=np.stack([-t[:,1],t[:,0]],-1);u=np.linspace(0,1,m);k=w/2*np.clip(u/max(tp[0],1e-3),0,1)**.7*np.clip((1-u)/max(tp[1],1e-3),0,1)**.7;return raw(np.r_[q+o*k[:,None],(q-o*k[:,None])[::-1]])
    LA=(64,20,33)
    # まゆ
    put(im,line({'calm':[(-250,-372),(-104,-404),(76,-382)],'blink':[(-262,-380),(-110,-412),(66,-392)]}.get(kind,[(-262,-318),(-110,-392),(80,-402)]),19,(.5,.7)),(128,88,78),.95,.7)
    if kind=='blink':
        put(im,line([(-196,34),(-90,84),(60,96),(190,60),(262,10)],30,(.35,.30)),LA,1,.8)
        for a,b in(((196,62),(250,96)),((226,40),(290,62))):put(im,line([a,b],15,(.01,1)),LA,1,.7)
        put(im,line([(-150,-40),(0,-22),(150,-40)],8,(.4,.4)),(214,164,160),.8,1);return
    if kind=='hurt':
        put(im,line([(236,-96),(20,-34),(-186,24)],34,(.02,.5)),LA,1,.8);put(im,line([(-186,24),(20,60),(226,104)],28,(.4,.4)),LA,1,.8);return
    # 目のくぼみの 赤み
    put(im,poly([(-230,-60),(-60,-215),(120,-225),(300,-110),(290,-30),(60,-120)]),(248,204,198),.55,16)
    wh=poly([(-146,-20),(-120,-92),(-40,-135),(80,-138),(176,-108),(240,-50),(256,4),(232,62),(184,112),(98,143),(-50,144),(-106,108),(-138,46)])
    put(im,wh,(255,249,250),1,.8);cl=lambda l:ImageChops.multiply(l,bl(wh,.6))
    put(im,cl(raw([(-260,-300),(300,-300),(300,-52),(-260,-62)])),(206,184,206),.85,7)
    # ひとみ
    def el(cx,cy,rx,ry,p=2.):a=np.linspace(0,2*np.pi,120);c,q=np.cos(a),np.sin(a);return raw(np.c_[cx+np.sign(c)*np.abs(c)**(2/p)*rx,cy+np.sign(q)*np.abs(q)**(2/p)*ry])
    ir=cl(el(0,2,132,143,2.5));yy=np.linspace(0,1,SH);dy=(yy-CV)/(.09*.00755);G=np.stack([np.interp(dy,[-140,-80,-35,10,55,95,140],[(74,18,46)[i],(116,24,66)[i],(178,36,88)[i],(220,62,114)[i],(243,112,154)[i],(251,160,188)[i],(255,206,218)[i]]) for i in range(3)],-1);g=Image.fromarray(np.repeat(G[:,None].clip(0,255).astype('u1'),SW,1))if 0 else Image.fromarray(np.broadcast_to(G[:,None],(SH,SW,3)).clip(0,255).astype('u1'));im.paste(g,(0,0),bl(ir,.7))
    I=lambda l:ImageChops.multiply(l,bl(ir,.7))
    for col,num,a0,r in(((120,16,64),30,.26,(.34,.92)),((255,206,224),22,.36,(.48,.86))):      # 放射の 細い線
        l=lay();d=ImageDraw.Draw(l)
        for i in range(num):
            t=2*np.pi*(i+rng.uniform(-.3,.3))/num
            if col[0]>200 and np.sin(t)<.05:continue
            a,b=rng.uniform(r[0],r[0]+.14),rng.uniform(r[1]-.16,r[1]);o=np.array((-np.sin(t),np.cos(t)))*2.6;A=np.array((np.cos(t)*118*a,2+np.sin(t)*140*a));B_=np.array((np.cos(t)*118*b,2+np.sin(t)*140*b));d.polygon(X([A-o*.3,A+o*.3,B_+o,B_-o]),fill=255)
        put(im,I(l),col,a0,1.3)
    ring=ImageChops.subtract(el(0,2,135,146,2.5),el(-3,6,117,131,2.5));put(im,I(ring),(104,18,56),.80,2.2)
    put(im,I(ImageChops.subtract(el(0,58,84,78),el(0,34,88,78))),(255,232,236),.75,3)
    put(im,I(el(0,-8,52,64)),(120,10,54),.55,7);put(im,I(el(0,-2,31,43)),(66,2,24),1,1.6)
    put(im,I(raw([(-200,-260),(200,-260),(200,-78),(-200,-88)])),(58,14,40),.72,9)
    put(im,I(el(4,-66,40,48)),(255,170,205),.55,7);put(im,el(4,-68,22,29),(255,255,255),1,.9);put(im,I(el(-56,66,12,15)),(255,255,255),.92,.9);put(im,I(el(58,34,7,9)),(255,255,255),.8,.8)
    # 上のまつ毛: 目の上の 太い帯, 外のはしは 下へ
    up=sp([(-206,4),(-170,-72),(-96,-138),(10,-168),(120,-160),(206,-128),(262,-94),(312,-66),(306,-30),(282,6),(256,48)],110);lo=sp([(-206,4),(-150,-46),(-100,-86),(0,-104),(116,-104),(178,-82),(222,-46),(244,-4),(256,48)],110)
    put(im,raw(np.r_[up,lo[::-1]]),LA,1,.8)
    for a,m_,b,w in(((150,-138),(206,-164),(238,-208),26),((216,-112),(276,-126),(318,-152),24),((262,-70),(316,-78),(346,-92),20)):put(im,line([a,m_,b],w,(.01,1)),LA,1,.7)
    put(im,line([(-120,-126),(-10,-158),(110,-152),(206,-104)],13,(.5,.5)),(142,74,76),.55,3)
    # 下のまつ毛
    put(im,line([(-132,60),(-100,114),(-50,145),(96,147),(186,114),(236,58),(258,16)],13,(.35,.05)),(134,58,78),.95,.8)
    put(im,line([(-66,147),(20,151),(106,146)],12,(.4,.4)),(98,34,54),.8,.8)
    put(im,line([(-186,-150),(-110,-200),(60,-222),(196,-206)],13,(.5,.6)),(196,142,142),.85,1.1)
def face2(kind,src):
    rng=np.random.default_rng(11);im=Image.new('RGB',(SW,SH),SKIN)
    g=np.clip(1-np.linspace(0,1,SH)/.17,0,1)[:,None]**1.3*np.ones((1,SW));mul(im,Image.fromarray((g*255).astype('u1')),(250,214,202),.75)
    for s in(-1,1):
        l=lay();cx=(.5+s*.272)*SW;ImageDraw.Draw(l).ellipse([cx-.080*SW,.575*SH,cx+.080*SW,.69*SH],fill=255);mul(im,l,(255,206,202),.40,52)
        eye(im,s,kind,rng)
    l=lay();ImageDraw.Draw(l).polygon([(.4935*SW,.625*SH),(.499*SW,.650*SH),(.489*SW,.653*SH)],fill=255);put(im,l,(196,136,126),.85,1.2)
    l=lay();ImageDraw.Draw(l).ellipse([.503*SW,.622*SH,.512*SW,.636*SH],fill=255);put(im,l,(255,255,252),.8,3)
    if kind in('shout','hurt'):
        a=src.convert('RGB').resize((SW,SH),Image.LANCZOS);b=(int(.40*SW),int(.70*SH),int(.58*SW),int((.92 if kind=='shout' else .82)*SH));l=lay();ImageDraw.Draw(l).rectangle([b[0]+30*S,b[1]+10*S,b[2]-30*S,b[3]-10*S],fill=255);im.paste(a,(0,int(.012*SH)),bl(l,4))
    else:
        y=.790;l=lay();ImageDraw.Draw(l).ellipse([.470*SW,(y+.002)*SH,.530*SW,(y+.026)*SH],fill=255);mul(im,l,(250,190,184),.22,11)
        d=(-.010,.004,-.010) if kind!='battle' else (.004,-.004,.004);w=.044 if kind!='battle' else .034;t=np.linspace(-1,1,60);yy=y+np.where(t<0,d[0],d[2])*np.abs(t)**1.8+d[1]*(1-t*t);th=(.0036*(1-np.abs(t)**6)*(.55+.45*np.abs(t)))
        q=[((.5+w*a)*SW,(b-c/2)*SH) for a,b,c in zip(t,yy,th)]+[((.5+w*a)*SW,(b+c/2)*SH) for a,b,c in zip(t,yy,th)][::-1];l=lay();ImageDraw.Draw(l).polygon(q,fill=255);put(im,l,(150,74,72),.95,.8)
        l=lay();ImageDraw.Draw(l).ellipse([.482*SW,(y+.026)*SH,.518*SW,(y+.034)*SH],fill=255);mul(im,l,(240,190,180),.35,7)
    return im.resize((W,H),Image.LANCZOS)
