# 採点(62章): 手本の動画と モデルを 同じ場所で くらべる。色のまとまりごとに 形=IoU, 色=100−ΔE×4, 低い方が その場所の点
# python3 mirei/tensu.py [モデル] [出力の絵]   KEN=1: 手本どうし(100点になるか)
import sys,os,numpy as np,cv2;from PIL import Image;from playwright.sync_api import sync_playwright
m=sys.argv[1] if len(sys.argv)>1 else '_m';out=sys.argv[2] if len(sys.argv)>2 else '/tmp/yy/ten.png';S=.002
PAL={'髪':[(215,224,245),(180,192,226),(150,160,205)],'肌':[(252,226,214),(225,170,158)],'白':[(246,245,250),(205,203,215)],'紺':[(36,37,60),(24,24,42)],'青':[(50,98,146),(34,66,104)],'茶':[(138,78,66),(95,50,46)],'クリーム':[(236,222,200),(190,166,142)],'水色':[(160,188,222),(122,152,192)],'くつ下':[(60,44,46),(125,92,92)],'金':[(196,168,112)]}
lab=lambda a:cv2.cvtColor(a.astype('f4')/255,cv2.COLOR_RGB2LAB)
K=[(k,lab(np.array([[c]],'u1'))[0,0]) for k,v in PAL.items() for c in v];NM=list(PAL)
def bunrui(im,mask):
    L=lab(im);d=np.stack([np.linalg.norm((L-c)*np.array([.8,1.25,1.25]),axis=2) for _,c in K]);k=np.array([NM.index(a) for a,_ in K])[d.argmin(0)];k=np.where(mask,k,-1);o=np.full(k.shape,-1);b=np.stack([cv2.GaussianBlur((k==i).astype('f4'),(0,0),2.2) for i in range(len(NM))]);o=np.where(mask,b.argmax(0),-1);return o,L
M=np.load('mirei/mask_low.npz')['F'];FR=[0,15,30,60,90,120,150,178,210,225];B=(40,905);R={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':720,'height':B[1]-B[0]});g.goto(f'http://localhost:8123/viewc.html?m=models/{m}&a=0&hy=1.56&l=.82&W=.0016&pd=4.8&ph=.14');g.wait_for_function("document.title=='ready'",timeout=90000)
    for f in FR:
        if os.environ.get('KEN'):R[f]=None;continue
        g.evaluate(f"Z({-1.5*f},{-360*S},{(940-B[1])*S},{360*S},{(940-B[0])*S})");g.screenshot(path='/tmp/yy/_t.png');R[f]=np.asarray(Image.open('/tmp/yy/_t.png').convert('RGB'))
DD={};T={};rows=[];AL=[]
for f in FR:
    r=np.asarray(Image.open(f'refs/mirei/low/{f+1:04d}.png').convert('RGB'))[B[0]:B[1]];rm=M[f][B[0]:B[1]]>0;q=R[f] if R[f] is not None else r;qm=(np.abs(q.astype(int)-255).max(2)>3);qm=cv2.morphologyEx(qm.astype('u1'),cv2.MORPH_CLOSE,np.ones((7,7)))>0
    if R[f] is None:qm=rm
    else:      # 白い服は 背景と同じ色なので 中を うめる
        c,h=cv2.findContours(qm.astype('u1'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);z=np.zeros(qm.shape,'u1')
        for i,cc in enumerate(c):
            if h[0][i][3]<0:cv2.drawContours(z,[cc],-1,1,-1)
        for i,cc in enumerate(c):
            if h[0][i][3]>=0 and cv2.contourArea(cc)>900:cv2.drawContours(z,[cc],-1,0,-1)
        qm=z>0
    # カメラの ずれ: 左右だけ 合わせる
    best=max(range(-14,15,2),key=lambda d:(np.roll(qm,d,1)&rm).sum()/(np.roll(qm,d,1)|rm).sum());qm=np.roll(qm,best,1);q=np.roll(q,best,1);a,La=bunrui(r,rm);c,Lc=bunrui(q,qm);tot=(rm&qm).sum()/(rm|qm).sum();s=[];
    for i,n in enumerate(NM):
        A,C=a==i,c==i
        if A.sum()<1500:continue
        Ad,Cd=[cv2.dilate(v.astype('u1'),np.ones((9,9)))>0 for v in(A,C)];iou=((A&Cd).sum()+(C&Ad).sum())/max(1,A.sum()+C.sum())*100;e=np.linalg.norm(La[A].mean(0)-Lc[C].mean(0)) if C.any() else 50;co=100-e*4;T.setdefault(n,[]).append((iou,co,A.sum()));DD.setdefault(n,[]).append((f,*np.round(La[A].mean(0)).astype(int),'→',*(np.round(Lc[C].mean(0)).astype(int) if C.any() else (0,0,0))));s.append((min(iou,co),A.sum()**.5))
    al=sum(x*w for x,w in s)/sum(w for _,w in s);AL.append(al);rows.append(f'{f:3d}コマ 輪かく {tot*100:5.1f}  場所の点 {al:5.1f}  横ずれ {best}');print(rows[-1])
print('全体 %.1f'%np.mean(AL))
for n,v in T.items():v=np.array(v);w=v[:,2]**.5;print(f'  {n:5s} 形 {np.average(v[:,0],weights=w):5.1f}  色 {np.average(v[:,1],weights=w):5.1f}')
if os.environ.get('IRO'):
    for n,v in DD.items():print(n,' | '.join(' '.join(map(str,x)) for x in v if x[0] in(0,30,90,120,178)))
W=[]
for f in(0,30,90,120,178,210):
    r=np.asarray(Image.open(f'refs/mirei/low/{f+1:04d}.png').convert('RGB'))[B[0]:B[1]];rm=M[f][B[0]:B[1]]>0;q=R[f] if R[f] is not None else r;qm=(np.abs(q.astype(int)-255).max(2)>3);qm=cv2.morphologyEx(qm.astype('u1'),cv2.MORPH_CLOSE,np.ones((9,9)))>0;v=r*.45+255*.55;v[rm&~qm]=(90,140,255);v[qm&~rm]=(255,110,110);W.append(v.astype('u1'))
Image.fromarray(np.hstack(W)).save(out)
