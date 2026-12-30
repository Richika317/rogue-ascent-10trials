# 目の色: 手本の青(上=こい青, 下=明るい水色)に。顔の絵 4まい + glb の中の絵
import io;from PIL import Image
def ao(im):
    a=np.asarray(im.convert('RGB')).astype(float)/255;mx=a.max(2);mn=a.min(2);c=mx-mn;r,g,b=a[...,0],a[...,1],a[...,2];h=np.zeros_like(mx);m=c>1e-6
    h=np.where(m&(mx==r),((g-b)/np.maximum(c,1e-6))%6,h);h=np.where(m&(mx==g)&(mx!=r),(b-r)/np.maximum(c,1e-6)+2,h);h=np.where(m&(mx==b)&(mx!=r)&(mx!=g),(r-g)/np.maximum(c,1e-6)+4,h);h*=60;s=np.where(mx>0,c/np.maximum(mx,1e-6),0)
    cool=(b>r+.03)&(h>150)&(h<300);teal=cool&(h<222);h2=np.where(teal,np.interp(h,[150,175,190,205,222],[196,199,204,212,220]),np.where(cool,222,h));s2=np.where(teal,np.clip(s*1.12,0,.92),np.where(cool,np.clip(s*1.8+.22,0,.68),s));v2=np.where(cool&~teal,mx*.86,np.where(teal,np.clip(mx*1.02,0,1),mx))
    hh=h2/60;i=np.floor(hh).astype(int)%6;f=hh-np.floor(hh);p=v2*(1-s2);q=v2*(1-s2*f);t=v2*(1-s2*(1-f));R=np.choose(i,[v2,q,p,p,t,v2]);G=np.choose(i,[t,v2,v2,q,p,p]);B_=np.choose(i,[p,p,t,v2,v2,q]);o=np.stack([R,G,B_],-1);o=np.where(cool[...,None],o,a);return Image.fromarray((o*255+.5).astype('u1'))
from PIL import ImageDraw,ImageFilter
from scipy.interpolate import splprep,splev
S_=3
def magaru(p,m=160,cl=True):p=np.array(p,float);p=np.r_[p,p[:1]] if cl else p;t,_=splprep(p.T,s=0,per=cl,k=3);return np.stack(splev(np.linspace(0,1,m),t),1)
def hikaku(p,m=40):p=np.array(p,float);return CubicSpline(np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))],p)(np.linspace(0,np.linalg.norm(np.diff(p,axis=0),axis=1).sum(),m))
def me_e():       # 目 2つ(すけた絵 2400x2400)。形は 手本の正面の絵(16倍)で 測った点。 1点=.520
    Y_,X_=np.mgrid[0:800*S_,0:800*S_]/S_;O=np.zeros((800*S_,800*S_,4))
    def nuru(m,c,a=1.):m=(np.clip(m,0,1)*a)[...,None];c=np.asarray(c,float);c=np.broadcast_to(c,O.shape[:2]+(3,));al=O[...,3:];na=m+al*(1-m);O[...,:3]=np.where(na>1e-6,(c*m+O[...,:3]*al*(1-m))/np.maximum(na,1e-6),0);O[...,3:]=na
    def men_(p,b=.5):im=Image.new('L',(800*S_,)*2);ImageDraw.Draw(im).polygon([tuple(q) for q in np.asarray(p)*S_],fill=255);return np.asarray(im.filter(ImageFilter.GaussianBlur(b*S_/2))).astype(float)/255
    def sen(p,w,b=.5):
        p=np.asarray(p,float);T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);Q=np.stack([-T[:,1],T[:,0]],1);w=np.asarray(w)[:,None]/2;return men_(np.r_[p+Q*w,(p-Q*w)[::-1]],b)
    fc3=n.prim('face','face');P=fc3['a']['POSITION'].astype(float)*1000;uv=fc3['a']['TEXCOORD_0'].astype(float);uv=uv/65535*800 if uv.max()>2 else uv*800;q_=(P[:,2]>18)&(np.abs(P[:,0])<KHB(np.clip(P[:,1],1215,1450))*.99)&(P[:,1]>1228)      # 顔の面の場所(mm) ←→ 絵の画素
    from scipy.interpolate import LinearNDInterpolator as LN2;fw=LN2(P[q_][:,:2],uv[q_]);st=8;gy,gx=np.mgrid[0:800*S_:st*S_,0:800*S_:st*S_]/S_;bw=LN2(uv[q_],P[q_][:,:2]);mm=np.nan_to_num(bw(gx,gy),nan=-999.);import cv2 as c2;XM,YM=[c2.resize(mm[...,e].astype('f4'),(800*S_,800*S_),interpolation=c2.INTER_LINEAR) for e in(0,1)];print('ひとみの絵の場所',fw(-42.3,1303.5),fw(42.3,1303.5))
    for sg in(1,-1):
        TU=.1091;Xt=sg*(XM+sg*42.3)/TU;hb=np.clip(1-np.hypot((XM+sg*48.)/27,(YM-1281.)/13.5),0,1)**.8;nuru(hb,(248,176,172),.33);Yt=-(YM-1302.0)/TU
        g=lambda p:np.array([fw(sg*((a-350)*TU)-sg*42.3,1302.0-(b-632)*TU) for a,b in p]);ex=lambda x,y,a,b,k=1.:np.clip((1-np.hypot((Xt-x)/a,(Yt-y)/b))*min(a,b)*.45*k+.5,0,1)
        kk=lambda l:[(350+a,632+b) for a,b in l]
        up=np.r_[hikaku(kk([(-314,20),(-246,-44),(-166,-108),(-80,-138),(16,-138),(98,-106),(152,-52),(186,-12)])),hikaku(kk([(186,-12),(150,-26),(98,-68),(16,-94),(-80,-92),(-152,-60),(-212,-4),(-250,44)])),hikaku(kk([(-250,44),(-284,38),(-314,20)]),12)]
        wh=g(np.r_[hikaku(kk([(-248,34),(-212,-8),(-152,-66),(-80,-98),(16,-100),(98,-74),(146,-30),(158,6)])),hikaku(kk([(158,6),(152,70),(118,122),(40,158),(-60,152),(-150,112),(-214,70),(-248,34)]))]);W_=men_(wh)
        wc=np.stack([np.interp(Yt,[-110,-40,60,150],c) for c in([222,250,255,254],[196,232,243,238],[204,230,240,234])],-1);nuru(W_,wc)          # 白目: まっ白にしない(上は まつ毛の影)
        d=((np.abs(Xt)/132)**2.45+(np.abs(Yt-4)/np.where(Yt<4,152,156))**2.45)**(1/2.45);ir=np.clip((1-d)*62+.5,0,1);yy=Yt
        ys=[-110,-70,-30,10,50,90,130,160];col=np.stack([np.interp(yy,ys,c) for c in([60,80,94,106,134,176,212,220],[56,80,112,154,202,236,250,251],[100,130,170,206,232,247,252,251])],-1);nuru(ir*W_,col)
        rg=np.clip((d-.80)/.16,0,1)*ir*W_;nuru(rg,np.stack([np.interp(yy,ys,c) for c in([44,48,56,66,84,112,146,160],[38,46,66,98,140,184,212,218],[82,96,124,152,186,214,228,232])],-1),.85)
        nuru(np.clip(1-np.hypot(Xt/92,(Yt-108)/46),0,1)**.7*ir*W_,(226,254,253),.85)          # 下の 明るい所
        nuru(np.clip(1-np.hypot(Xt/74,(Yt+6)/74),0,1)**.7*ir*W_,(58,84,152),.70);nuru(np.clip((1-np.hypot(Xt/46,(Yt-2)/54))*2.2,0,1)*W_,(30,36,92))          # ひとみ(ふちは ぼかす)
        nuru(np.clip(1-(yy+92)/58,0,1)*ir*W_,(58,46,92),.62)       # まぶたの影
        nuru(np.clip((1-np.hypot((Xt+38)/36,(Yt+58)/27))*3,0,1)*W_,(246,242,255),.95);nuru(np.clip((1-np.hypot((Xt-46)/17,(Yt-62)/15))*2.4,0,1)*ir*W_,(255,255,255),.85);nuru(np.clip((1-np.hypot((Xt-34)/30,(Yt+66)/20))*2,0,1)*ir*W_,(176,166,220),.45)
        U=men_(g(up));ax=np.abs(Xt+20)/300;c0=np.array((62,28,42.));c1=np.array((140,66,66.));k=np.clip((ax-.35)/.6,0,1)[...,None];nuru(U,c0*(1-k)+c1*k)
        q=g(hikaku(kk([(-196,-134),(-90,-184),(40,-184),(140,-132),(196,-66)])));nuru(sen(q,3.0*np.sin(np.linspace(.12,3.0,40))),(206,140,132),.80);q=g(hikaku(kk([(-250,44),(-206,86),(-146,120)])));nuru(sen(q,np.linspace(3.4,1.2,40)),(190,112,108),.85);q=g(hikaku(kk([(-96,150),(0,162),(92,148)])));nuru(sen(q,1.5*np.ones(40)),(104,128,160),.55)
    im=Image.fromarray((np.concatenate([O[...,:3].clip(0,255),O[...,3:]*255],-1)+.5).astype('u1'));return im
ME_=me_e()
def me_kaku(im):       # 古い目を けして 新しい目を のせる
    a=np.asarray(im.convert('RGB').resize((1536,1248))).astype(float);sx,sy=1.92,1.56
    for x0,x1 in((30,322),(478,770)):
        X0,X1,Y0,Y1=int(x0*sx),int(x1*sx),int(176*sy),int(436*sy);t=np.linspace(0,1,Y1-Y0)[:,None,None];top=np.median(a[Y0-3:Y0+1,X0:X1],0)[None];bt=np.median(a[Y1:Y1+3,X0:X1],0)[None];p=top*(1-t)+bt*t**2+top*(t-t**2);w=np.clip(np.minimum(np.arange(X1-X0),np.arange(X1-X0)[::-1])/14.,0,1)[None,:,None];a[Y0:Y1,X0:X1]=a[Y0:Y1,X0:X1]*(1-w)+p*w
    e=np.asarray(ME_.resize((1536,1248),Image.LANCZOS)).astype(float);k=e[...,3:]/255;return Image.fromarray((a*(1-k)+e[...,:3]*k+.5).clip(0,255).astype('u1'))
j_=n.g.j;n.imo={}
for i_ in j_['images']:
    b_=j_['bufferViews'][i_['bufferView']];d_=bytes(n.g.bin)[b_.get('byteOffset',0):b_.get('byteOffset',0)+b_['byteLength']];im=Image.open(io.BytesIO(d_))
    if im.size==(1536,1248):f_=io.BytesIO();r0=me_kaku(im);r0.save(f_,'PNG',optimize=True);r0.save('/tmp/yy/kao0.png');im.convert('RGB').save('/tmp/yy/kao0m.png');n.imo[i_['bufferView']]=f_.getvalue()
for k in('battle','hurt','shout','blink'):
    s_=f'kao_mae/elfin_{k}.png'
    im=Image.open(s_);(me_kaku(im) if k in('battle','shout') else im.convert('RGB')).save(f'/tmp/yy/tx_{k}.png',optimize=True)

# はだの色: 手本は 少し ももいろ(服のはだと 顔の絵を 同じだけ)
HD=np.array((1.,.945,.965))
for t in n.T:
    if t['mat']=='skin':t['a']['COLOR_0'][:,:3]=(t['a']['COLOR_0'][:,:3]*HD).clip(0,255)
def momo(im):a=np.asarray(im.convert('RGB')).astype(float);l=lin(a)*HD/255;s_=np.where(l<.0031308,l*12.92,1.055*np.maximum(l,0)**(1/2.4)-.055)*255;return Image.fromarray((s_+.5).clip(0,255).astype('u1'))
for k_ in list(n.imo):f_=io.BytesIO();momo(Image.open(io.BytesIO(n.imo[k_]))).save(f_,'PNG',optimize=True);n.imo[k_]=f_.getvalue()
for k in('battle','hurt','shout','blink'):momo(Image.open(f'/tmp/yy/tx_{k}.png')).save(f'/tmp/yy/tx_{k}.png',optimize=True)
