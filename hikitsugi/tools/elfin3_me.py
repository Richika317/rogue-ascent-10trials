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
        TU=.1091;Xt=sg*(XM+sg*42.3)/TU;Yt=-(YM-1303.5)/TU
        g=lambda p:np.array([fw(sg*((a-350)*TU)-sg*42.3,1303.5-(b-632)*TU) for a,b in p]);ex=lambda x,y,a,b,k=1.:np.clip((1-np.hypot((Xt-x)/a,(Yt-y)/b))*min(a,b)*.45*k+.5,0,1)
        up=np.r_[hikaku([(34,634),(92,566),(175,504),(290,468),(396,480),(462,518),(508,588)]),hikaku([(508,588),(455,553),(390,520),(300,506),(216,526),(152,566),(108,616),(100,672)]),hikaku([(100,672),(66,658),(34,634)],12)]
        wh=g(np.r_[hikaku([(118,668),(112,626),(154,566),(214,520),(300,498),(390,512),(455,546),(488,600)]),hikaku([(488,600),(486,686),(410,756),(300,768),(196,738),(118,668)])]);W_=men_(wh)
        nuru(W_,(255,251,250));nuru(W_*np.clip(1-(Yt+106)/55,0,1),(214,200,216),.75)
        ir=ex(0,0,131,136);yy=Yt;ys=[-140,-60,0,45,95,140];col=np.stack([np.interp(yy,ys,c) for c in([72,80,98,132,172,202],[72,98,148,208,238,248],[136,162,208,238,250,251])],-1)
        nuru(ir*W_,col);d=np.hypot(Xt/131,Yt/136);rg=np.clip((d-.80)/.13,0,1)*ir*W_;nuru(rg,np.stack([np.interp(yy,ys,c) for c in([36,36,40,50,70,90],[34,38,58,96,140,165],[80,86,110,150,184,200])],-1),.92)
        nuru(np.clip(1-np.hypot(Xt/68,(Yt-79)/41),0,1)**.8*ir*W_,(212,250,250),.75)          # 下の 明るい所
        nuru(np.clip((1-np.hypot(Xt/53,(Yt+5)/63))*3,0,1)*ir*W_,(66,96,160),.45);nuru(ex(0,-8,44,50)*W_,(28,34,84));nuru(ex(0,14,26,20,.4)*W_,(70,110,176),.7)
        nuru(np.clip(1-(yy+75)/52,0,1)*ir*W_,(44,38,86),.75)       # まぶたの影
        nuru(ex(-44,-58,27,22,.7)*W_,(238,236,252),.95);nuru(ex(-62,30,12,17,.6)*W_,(226,250,255),.55)
        U=men_(g(up));ax=np.abs(Xt+20)/300;c0=np.array((66,28,40.));c1=np.array((132,54,58.));k=np.clip((ax-.25)/.6,0,1)[...,None];nuru(U,c0*(1-k)+c1*k)
        q=g(hikaku([(150,470),(270,436),(400,444),(512,512)]));nuru(sen(q,2.6*np.sin(np.linspace(.12,3.0,40))),(196,140,132),.85);q=g(hikaku([(108,664),(190,738),(300,769)]));nuru(sen(q,np.linspace(3.2,1.4,40)),(176,104,102),.9);q=g(hikaku([(300,769),(400,762),(450,738)]));nuru(sen(q,1.3*np.ones(40)),(120,120,150),.5)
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
