# 診断の絵(ものさし): python3 shindan.py 出力.png [モデル名] [角度,..]   → 出力.png(影絵と ずれの色絵) と 出力_zoom.png(ずれが大きい所を 自動で丸かこみ・拡大)
#  1) 横ずれを 影絵が一番重なる所へ そろえる 2) 影絵の重なり(青=足りない 赤=はみ出し) 3) 色のずれの 色絵 4) 髪・肌・黒・赤 の部品ごとの 重なり 5) 悪い所を順に 拡大
import sys,os,subprocess,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
O=sys.argv[1];M=sys.argv[2] if len(sys.argv)>2 else 'astral';A=[int(a) for a in (sys.argv[3] if len(sys.argv)>3 else '0,45,90,135,180,225,270,315').split(',')]
T=1575.;B=(-230,1235,230,1600);r=subprocess.run(['python3','tonari.py','astral','/tmp/_sd.png',','.join(map(str,A)),','.join('%.5f'%(v/T) for v in B)],env={**os.environ,'M':M},capture_output=True,text=True)
I=cv2.imread('/tmp/_sd.png');H=I.shape[0];w=I.shape[1]//len(A);p=(w-10)//2;mm=(B[3]-B[1])/H;Y=lambda y:int((B[3]-y)/mm)
def mask(x):
    m=(np.abs(x.astype(int)-255).max(2)>26).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)));c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);o=np.zeros_like(m);cv2.drawContours(o,[q for q in c if cv2.contourArea(q)>600],-1,1,-1);return o
def bui(x):      # 部品の色分け
    h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV);b,g,r_=[x[...,i].astype(int) for i in range(3)];s,v=h[...,1],h[...,2];red=(r_-g>70)&(g<110);blk=(v<115)&~red;hair=(r_>g+6)&(g>b+8)&(r_>95)&~red&(r_-b>30)&((r_-g)<(g-b)*1.9);skin=(r_>215)&(r_-b>8)&(r_-b<62)&~hair&~red;k=np.ones((5,5));return {n_:cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,k) for n_,m in(('髪',hair),('黒',blk),('赤',red))}
def sh(x,dx,dy,v=255):return cv2.warpAffine(x,np.float32([[1,0,dx],[0,1,dy]]),(x.shape[1],x.shape[0]),borderValue=(v,v,v) if x.ndim==3 else v)
iou=lambda a,b:(a&b).sum()/max(1,(a|b).sum())
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22);S=[];cols=[];y1=Y(1300)
for i,a in enumerate(A):
    R=I[:,i*w:i*w+p].copy();N=I[:,i*w+p:i*w+2*p].copy();a0,b0=[(lambda m,u:cv2.morphologyEx((m&(1-u['黒'])&(1-u['赤'])),cv2.MORPH_OPEN,np.ones((9,9))))(mask(x),bui(x))[:y1] for x in(R,N)]      # そろえるのは 髪と顔だけ(リボンの ずれに 引っぱられない)
    a8,b8=[cv2.resize(q,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for q in(a0,b0)];best=max(((iou(sh(a8,dx,dy,0),b8),dx,dy) for dx in range(-40,41) for dy in range(-6,7)));dx0,dy0=best[1]*4,best[2]*4
    _,dx,dy=max((iou(sh(a0,x,y,0),b0),x,y) for x in range(dx0-4,dx0+5,2) for y in range(dy0-4,dy0+5,2))
    R=sh(R,dx,dy);ma,mb=mask(R),mask(N);e0,e1=max(0,dx)+6,p+min(0,dx)-6
    for q_ in(ma,mb):q_[:,:e0]=0;q_[:,e1:]=0
    ma[y1:]=0;mb[y1:]=0;v=iou(ma,mb);ca=cv2.morphologyEx(ma,cv2.MORPH_GRADIENT,np.ones((3,3)));cb=cv2.morphologyEx(mb,cv2.MORPH_GRADIENT,np.ones((3,3)));ca[y1-4:]=0;cb[y1-4:]=0
    dt=cv2.distanceTransform(1-ca,cv2.DIST_L2,5);er=dt[cb>0]*mm;pa,pb=bui(R),bui(N);pv={k:iou(pa[k][:y1],pb[k][:y1]) for k in pa}
    so=np.full(R.shape,255,'u1');so[(ma&mb)>0]=(205,205,205);so[(ma>0)&(mb==0)]=(235,120,40);so[(mb>0)&(ma==0)]=(60,60,235)
    la,lb=[cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype('f4'),(0,0),5) for x in(R,N)];de=np.sqrt((((la-lb)*np.array((100/255.,1,1)))**2).sum(2));de[(ma|mb)==0]=0;hm=cv2.applyColorMap(np.clip(de/45*255,0,255).astype('u1'),cv2.COLORMAP_JET);hm[(ma|mb)==0]=(255,255,255)
    j=cv2.GaussianBlur(de,(0,0),14);hp=[]
    for _ in range(3):
        k=np.unravel_index(j.argmax(),j.shape);hp.append((float(j[k]),k[1],k[0]));cv2.circle(j,(int(k[1]),int(k[0])),95,0,-1)
    S.append(dict(kakudo=a,yoko=round(dx*mm,1),tate=round(dy*mm,1),kasanari=round(float(v),3),sen_mm=round(float(er.mean()),2),sen95=round(float(np.percentile(er,95)),1),iro=round(float(de[(ma|mb)>0].mean()),1),**{k:round(float(x),2) for k,x in pv.items()}));cols.append((a,R,N,so,hm,hp))
print('角度 横ずれ 影絵の重なり 線のずれmm(平均/95%) 色のずれ | 髪 黒 赤')
for s in S:print('%4d %6.1f   %.3f   %4.2f /%5.1f   %5.1f | %.2f %.2f %.2f'%(s['kakudo'],s['yoko'],s['kasanari'],s['sen_mm'],s['sen95'],s['iro'],s['髪'],s['黒'],s['赤']))
q=lambda k:np.mean([s[k] for s in S]);print('平均         %.3f   %4.2f          %5.1f | %.2f %.2f %.2f'%(q('kasanari'),q('sen_mm'),q('iro'),q('髪'),q('黒'),q('赤')));json.dump(S,open(O.replace('.png','.json'),'w'),ensure_ascii=False)
W=330;h=int(W*H/p);G=Image.new('RGB',(W*len(A)+70,h*4+30),'white');d=ImageDraw.Draw(G)
for i,(a,*ims,hp) in enumerate(cols):
    d.text((70+i*W+8,2),'%d°  重なり%.0f%%'%(a,S[i]['kasanari']*100),font=ft,fill=(20,20,20))
    for r_,x in enumerate(ims):G.paste(Image.fromarray(cv2.cvtColor(cv2.resize(x,(W,h),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),(70+i*W,30+r_*h))
for r_,t in enumerate(('手本','今回','影絵','ずれ')):d.text((8,40+r_*h),t,font=ft,fill=(200,20,40))
G.save(O);L=sorted(((s,a,x,y,R,N) for a,R,N,_,_,hp in cols for s,x,y in hp),key=lambda t:-t[0])[:8];K=300;Z=Image.new('RGB',(K*8,K*2+30),'white');d=ImageDraw.Draw(Z)
for i,(s,a,x,y,R,N) in enumerate(L):
    for r_,im in enumerate((R,N)):
        q=cv2.copyMakeBorder(im,110,110,110,110,cv2.BORDER_CONSTANT,value=(255,255,255))[y:y+220,x:x+220].copy();cv2.circle(q,(110,110),62,(30,30,230),2);Z.paste(Image.fromarray(cv2.cvtColor(cv2.resize(q,(K-6,K-6),interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB)),(i*K,30+r_*K))
    d.text((i*K+6,2),'%d° ずれ%.0f'%(a,s),font=ft,fill=(200,20,40))
Z.save(O.replace('.png','_zoom.png'))
