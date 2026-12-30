# アストラルの顔の絵に 細かい描きこみを足す + 髪の筋の絵を作る (全部コードで描く)。元 = kao_mae/, 出力 = game/models/
import numpy as np,json,struct,io
from PIL import Image,ImageDraw,ImageFilter,ImageChops
W,H=2048,1664;S=2;SW,SH=W*S,H*S;rng=np.random.default_rng(7)
def lay():return Image.new('L',(SW,SH),0)
def P(p):return [(x*SW,y*SH) for x,y in p]
def bez(a,b,c,n=24):t=np.linspace(0,1,n)[:,None];a,b,c=map(np.array,(a,b,c));return (1-t)**2*a+2*t*(1-t)*b+t*t*c
def sasa(d,a,b,c,w0,v=255,tip0=False):# 先が細い線
    q=bez(a,b,c)*[SW,SH];n=len(q);L=[];R=[]
    for i in range(n):
        t=q[min(i+1,n-1)]-q[max(i-1,0)];t=t/(np.linalg.norm(t)+1e-9);u=i/(n-1);w=w0*SW*((1-u)**.8 if not tip0 else np.sin(np.pi*u)**.7)/2;o=np.array([-t[1],t[0]])*w;L.append(tuple(q[i]+o));R.append(tuple(q[i]-o))
    d.polygon(L+R[::-1],fill=v)
def put(im,m,c,a=1.,blur=0):
    if blur:m=m.filter(ImageFilter.GaussianBlur(blur*S))
    if a<1:m=m.point(lambda v:int(v*a))
    im.paste(Image.new('RGB',im.size,c),(0,0),m)
def mul(im,m,c,a=1.,blur=0):
    if blur:m=m.filter(ImageFilter.GaussianBlur(blur*S))
    k=np.asarray(m,'f4')[...,None]/255*a;x=np.asarray(im,'f4');return Image.fromarray((x*(1-k+k*np.array(c,'f4')/255)).clip(0,255).astype('u1'))
EYE=[dict(c=(.2505,.415),rx=.0745,ry=.098,hl=(.265,.372),s=-1),dict(c=(.7275,.405),rx=.0745,ry=.096,hl=(.742,.357),s=1)]
def eyes(im):
    A=np.asarray(im,'i4');r,g,b=A[...,0],A[...,1],A[...,2];Y,X=np.mgrid[0:SH,0:SW];X=X/SW;Y=Y/SH
    for e in EYE:
        cx,cy=e['c'];s=e['s'];dx=(X-cx)/e['rx'];dy=(Y-cy)/e['ry'];rr=np.hypot(dx,dy)
        iris=(rr<1.02)&~((r>235)&(g>205))&~((r<112)&(g<42)&(abs(b-g)<16)&(dy<-.45));m=Image.fromarray((iris*255).astype('u1')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.5*S))
        iro_=1;im=mul(im,m,(238,196,212),1.)
        def I(l):return ImageChops.multiply(l,m)
        # 放射の線(暗い/明るい)
        for col,num,a0,wd in(((120,20,70),34,.42,.0042),((255,214,226),26,.50,.0034)):
            l=lay();d=ImageDraw.Draw(l)
            for k in range(num):
                t=2*np.pi*(k+rng.uniform(-.3,.3))/num;r0=rng.uniform(.34,.5);r1=rng.uniform(.72,.97)
                if col[0]>200 and np.sin(t)<-.15:continue
                a=(cx+np.cos(t)*e['rx']*r1,cy+.01+np.sin(t)*e['ry']*r1);c=(cx+np.cos(t)*e['rx']*r0,cy+.01+np.sin(t)*e['ry']*r0);sasa(d,a,((a[0]+c[0])/2,(a[1]+c[1])/2),c,wd*rng.uniform(.6,1.2))
            put(im,I(l),col,a0,1.1)
        # ふちの濃い輪
        l=lay();d=ImageDraw.Draw(l);d.ellipse([(cx-e['rx']*.93)*SW,(cy-e['ry']*.97)*SH,(cx+e['rx']*.93)*SW,(cy+e['ry']*.99)*SH],outline=255,width=int(.007*SW));im=mul(im,I(l),(150,60,95),.55,2.5)
        # 下の明るい三日月
        l=lay();d=ImageDraw.Draw(l);d.ellipse([(cx-e['rx']*.62)*SW,(cy+e['ry']*.18)*SH,(cx+e['rx']*.62)*SW,(cy+e['ry']*.86)*SH],fill=255);k=lay();ImageDraw.Draw(k).ellipse([(cx-e['rx']*.6)*SW,(cy-e['ry']*.12)*SH,(cx+e['rx']*.6)*SW,(cy+e['ry']*.60)*SH],fill=255);put(im,I(ImageChops.subtract(l,k)),(255,226,226),.75,3)
        # まぶたの落とす影
        l=lay();ImageDraw.Draw(l).ellipse([(cx-.12)*SW,(cy-.165)*SH,(cx+.12)*SW,(cy-.028)*SH],fill=255);im=mul(im,I(l),(120,70,120),.5,5)
        # 光: 大1 中1 小3
        hx,hy=e['hl'];l=lay();d=ImageDraw.Draw(l)
        def el(x,y,a,b):d.ellipse([(x-a)*SW,(y-b)*SH,(x+a)*SW,(y+b)*SH],fill=255)
        el(hx,hy,.0165,.0265);el(cx-.034,cy+.044,.0085,.0115);el(cx+.040,cy+.010,.0042,.0055);el(cx-.018,cy+.066,.0036,.0046);el(cx+.022,cy+.058,.0030,.0038)
        put(im,l.filter(ImageFilter.GaussianBlur(9*S)),(255,190,214),.55);put(im,l,(255,255,255),1.,.7)
        # まつげ: 外がわに分かれた毛, 上に短い毛
        l=lay();d=ImageDraw.Draw(l);ox=cx+s*.115
        base=(.052,.392) if s<0 else (.872,.345)
        bx,by=base
        for (px,py),(qx,qy),w in(((.062,-.026),(-.004,-.040),.026),((.044,-.006),(-.016,-.010),.026),((.046,.010),(-.010,.018),.020)):
            sgn=1 if s<0 else -1;k_=1 if s<0 else .45;a=(bx+sgn*px*k_,by+py*k_);c=(bx+sgn*qx,by+qy);sasa(d,a,((a[0]+c[0])/2,(a[1]+c[1])/2+.012),c,w)
        for k in (4,5,6):
            u=k/6;x=cx+s*(-.040+.125*u);top=cy-.112-.012*np.sin(u*3.1)+(.012 if s<0 else -.004)+(.030*(u-.55)**2*4 if u>.55 else 0);sasa(d,(x,top+.012),(x+s*.004,top-.006),(x+s*(.010+.012*u),top-.015+.008*u),.011)
        put(im,l,(70,24,32),1.,.8)
        # まつげの中の明るい筋
        l=lay();d=ImageDraw.Draw(l)
        for k in range(6):
            u=k/5;x=cx+s*(-.03+.105*u);y=cy-.100-.010*np.sin(u*3.1)+(.010 if s<0 else -.006)+(.05*(u-.6) if u>.6 else 0);sasa(d,(x,y+.012),(x+s*.006,y),(x+s*.015,y-.008),.0040,tip0=True)
        put(im,l,(150,72,74),.30,2)
        # 目のまわりの うすい赤み / 下まつげ
        l=lay();ImageDraw.Draw(l).ellipse([(cx-.115)*SW,(cy-.150)*SH,(cx+.115)*SW,(cy-.085)*SH],fill=255);im0=im;im1=mul(im,l,(248,196,188),.38,22);sk=np.asarray(im0,'i4');skin=((sk[...,0]>236)&(sk[...,1]>190)&(sk[...,2]>180))[...,None];im=Image.fromarray(np.where(skin,np.asarray(im1),np.asarray(im0)).astype('u1'))
        l=lay();d=ImageDraw.Draw(l)
        for k in range(4):
            u=k/3;x=cx+s*(.045+.045*u);y=cy+.098-.024*u;sasa(d,(x,y),(x+s*.004,y+.006),(x+s*.010,y+.015),.0045)
        
    return im
def face(im,k):
    im=im.convert('RGB').resize((SW,SH),Image.LANCZOS)
    if k in('calm','battle','shout'):im=eyes(im)
    # 鼻: 影と光
    l=lay();ImageDraw.Draw(l).polygon(P([(.487,.560),(.500,.612),(.478,.617)]),fill=255);im=mul(im,l,(240,176,164),.40,7)
    l=lay();ImageDraw.Draw(l).ellipse([.494*SW,.577*SH,.502*SW,.589*SH],fill=255);put(im,l,(255,255,252),.9,2.5)
    # ほおの細い線と光
    for x0 in():
        l=lay();d=ImageDraw.Draw(l)
        for q in range(4):sasa(d,(x0+q*.018,.590),(x0+q*.018-.004,.602),(x0+q*.018-.008,.614),.0032,tip0=True)
        put(im,l,(238,140,136),.55,1)
    # くちびる
    if k in('calm','blink','battle'):
        y=.772 if k!='battle' else .762
        l=lay();ImageDraw.Draw(l).ellipse([.440*SW,(y-.012)*SH,.534*SW,(y+.024)*SH],fill=255);im=mul(im,l,(250,186,180),.50,11)
        l=lay();ImageDraw.Draw(l).ellipse([.474*SW,(y+.007)*SH,.500*SW,(y+.012)*SH],fill=255);put(im,l,(255,246,244),.55,4)
        l=lay();ImageDraw.Draw(l).ellipse([.462*SW,(y+.034)*SH,.512*SW,(y+.044)*SH],fill=255);im=mul(im,l,(240,186,176),.35,8)
        l=lay();d=ImageDraw.Draw(l);yy=.770 if k!='battle' else .751;sasa(d,(.452,yy-(.004 if k!='battle' else -.004)),(.487,yy+(.006 if k!='battle' else -.006)),(.522,yy-(.004 if k!='battle' else -.004)),.0055,tip0=True);put(im,l,(150,62,68),.75,.8)
    return hashi(im.resize((W,H),Image.LANCZOS))
def hashi(im):
    A=np.asarray(im,'f4').copy()       # 絵の左右のはしは 肌の色だけに(横顔に 線が のびないように)
    for sd in(0,1):
        B_=A[:,::-1] if sd else A;c=np.median(B_[int(H*.62):int(H*.68),2:30].reshape(-1,3),0);e0,e1=(.040,.062);m=int(e1*W);t=np.clip((np.arange(m)/W-e0)/(e1-e0),0,1)[None,:,None];B_[:,:m]=B_[:,:m]*t+c*(1-t)
    return Image.fromarray(A.clip(0,255).astype('u1'))
def kami():# 髪の細い筋: 横=束の幅, たて=根もとから毛先
    w,h=2048,1024;L=np.ones((h,w,3),'f4')*.955;yy=np.linspace(0,1,h)[:,None];xx=np.arange(w)[None,:]
    for i in range(90):
        x0=rng.uniform(0,w);ww=rng.choice([2.2,3.5,6,13],p=[.35,.35,.2,.1]);a=rng.uniform(.015,.055)*(1 if ww<10 else .55);s0=rng.uniform(-.2,.6);s1=s0+rng.uniform(.35,.9);sw=rng.uniform(-14,14);cx=x0+sw*np.sin(yy*3+i)
        dx=(xx-cx+w/2)%w-w/2;env=np.clip((yy-s0)/.12,0,1)*np.clip((s1-yy)/.2,0,1);k=np.exp(-(dx/ww)**2)*env*a
        col=np.array([.80,.60,.50]) if i%3 else np.array([1.05,1.05,1.05]);L=L*(1-k[...,None])+k[...,None]*(col if i%3 else col*1.0)
    return Image.fromarray((L.clip(0,1)*255).astype('u1'))
def glb(src,dst,imgs):
    d=open(src,'rb').read();n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);B=d[20+n+8:];im={j['images'][i]['bufferView']:x for i,x in imgs.items()};out=b''
    for i,v in enumerate(j['bufferViews']):
        b=im.get(i) or B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']];out+=b'\0'*(-len(out)%4);v['byteOffset']=len(out);v['byteLength']=len(b);out+=b
    out+=b'\0'*(-len(out)%4);j['buffers'][0]['byteLength']=len(out);js=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*(-len(js)%4);open(dst,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(out))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(out),b'BIN\0')+out)
def png(im):b=io.BytesIO();im.save(b,'PNG',optimize=True);return b.getvalue()
if __name__=='__main__':
    from kao2 import face2
    F={k:hashi(face2(k,Image.open(f'kao_mae/{k}.png' if k=='calm' else f'kao_mae/astral_{k}.png'))) for k in('calm','battle','blink','shout','hurt')}
    0 and {k:face(Image.open(f'kao_mae/{k}.png' if k=='calm' else f'kao_mae/astral_{k}.png'),k) for k in('calm','battle','blink','shout','hurt')}
    # 右下の 空いた所: あごの下の 色の帯 (上=顔の色 → 下=かげの色)。kubi.py が使う
    g=np.linspace(0,1,1664)[:,None];g=np.clip((g-.845)/.115,0,1)
    for k in F:
        a=np.asarray(F[k]).astype('f4').copy();c0=a[int(.70*1664),int(.93*2048),:3];g3=g[int(.825*1664):]**.85;a[int(.825*1664):,int(.905*2048):,:3]=(c0*(1-g3)+np.array((232.,177.,163.))*g3)[:,None];F[k]=Image.fromarray(a.clip(0,255).astype('u1'),F[k].mode)
    for k in('battle','blink','shout','hurt'):F[k].save(f'game/models/astral_{k}.png',optimize=True)
    glb('kao_mae/astral_ao.glb','game/models/astral.glb',{0:png(kami()),1:png(F['calm'])})
    V=Image.new('RGB',(2000,1640))
    for i,k in enumerate(('calm','battle')):V.paste(F[k].resize((1000,812)),(i*1000,0))
    V.paste(kami().resize((1000,812)),(0,820));V.paste(F['shout'].resize((1000,812)),(1000,820));V.save('/tmp/fx.png')
