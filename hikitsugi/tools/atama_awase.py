# 頭の輪かくを 手本の動画と 全方向で重ねて測る: python3 atama_awase.py モデル名(models/の下) 出力png 出力npz [キャラ]
import sys,subprocess,urllib.parse,io,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as ND
from playwright.sync_api import sync_playwright
M,OUT,NPZ=sys.argv[1:4];CH=sys.argv[4] if len(sys.argv)>4 else 'astral';T={'astral':1.575,'elfin':1.62}[CH];HY={'astral':1.39,'elfin':1.329}[CH]
X0,X1,Y0,Y1={'astral':(-.21,.21,1.20,1.62)}.get(CH,(-.30,.30,1.05,1.65));S=840;AN=list(range(0,360,15));mm=(X1-X0)/S
def body(im):
    x=np.asarray(im).astype(int);a=(np.abs(x-x[4,4]).max(2)>40);a=ND.binary_fill_holes(ND.binary_closing(a,iterations=2));l,k=ND.label(a);z=ND.sum(a,l,range(1,k+1));a=l==int(np.argmax(z))+1
    g=(x.max(2)-x.min(2)<26)&(x.min(2)>118);ys=np.where(a.any(1))[0];yb=int(ys.max()-(ys.max()-ys.min())*.13);a[yb:]&=~g[yb:];a[yb:]=ND.binary_opening(a[yb:],structure=np.ones((5,1)));r=np.where(a.sum(1)>2)[0];y0,y1=r.min(),r.max();h=y1-y0;f=np.where(a[int(y1-h*.18):y1+1].any(0))[0];return y1,h,(f.min()+f.max())/2
def head(im,bg):      # 髪と肌の色だけ(リボン・服・アホ毛は外す)
    x=np.asarray(im).astype(int);R,G,B=x[...,0],x[...,1],x[...,2];m=(R>95)&(R-B>14)&(G>R*.58)&(R>=G-2)&~((R>247)&(G>244)&(B>238))
    m=ND.binary_closing(m,iterations=3);m=ND.binary_fill_holes(m);m=ND.binary_opening(m,structure=np.ones((13,13)));l,k=ND.label(m)
    if not k:return m
    z=ND.sum(m,l,range(1,k+1));return np.isin(l,np.where(z>.06*z.max())[0]+1)
KK=np.load(f'kakudo_{CH}.npy')
H=[];
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':S,'height':S});J='{"armL":68,"armR":-68}'
    g.goto(f'http://localhost:8123/viewc.html?m=models/{M}&hy={HY}&l=.92&w='+urllib.parse.quote(J));g.wait_for_function("document.title=='ready'",timeout=90000)
    for a in AN:
        n=int(np.argmin(np.abs((KK-a+180)%360-180)));subprocess.run(['ffmpeg','-v','error','-y','-i',f'refs/tt/{CH}.mp4','-vf',f"select='eq(n,{n})'",'-frames:v','1','/tmp/_a.png']);im=Image.open('/tmp/_a.png').convert('RGB');y1,h,cx=body(im);k=h/T
        r=im.crop((int(round(cx+X0*k)),int(round(y1-Y1*k)),int(round(cx+X1*k)),int(round(y1-Y0*k)))).resize((S,S),Image.LANCZOS)
        g.evaluate('v=>Z(...v)',[a,X0,Y0,X1,Y1]);m=Image.open(io.BytesIO(g.screenshot())).convert('RGB');H.append((r,m,head(r,0),head(m,0)))
R=np.array([h[2] for h in H]);Q=np.array([h[3] for h in H]);np.savez_compressed(NPZ,ref=R,mod=Q,an=AN,box=(X0,X1,Y0,Y1))
def shift(A,k):return np.roll(A,k,axis=1)
def ends(m,c):
    o=np.full((S,2),np.nan)
    for r in range(90,740,4):
        x=np.where(m[r])[0]
        if len(x)<40:continue
        for q,(e,sg) in enumerate(((x.min(),-1),(x.max(),1))):
            k=np.clip(e+sg*np.arange(5,13),0,S-1)
            if (c[r,k].min(1)>236).mean()>.7:o[r,q]=e
    return o
sh=[]
for h in H:a,b_=ends(h[2],np.asarray(h[0])),ends(h[3],np.asarray(h[1]));d=((a-b_).sum(1)/2);d=d[~np.isnan(d)];sh.append(int(round(np.median(d))) if len(d)>12 else None)
v=[i for i,k in enumerate(sh) if k is not None];sh=[int(round(np.interp(i,v,[sh[q] for q in v],period=len(sh)))) for i in range(len(sh))];print('左右の位置あわせ px',sh)
Q=np.array([shift(q,k) for q,k in zip(Q,sh)]);H=[(h[0],Image.fromarray(np.roll(np.asarray(h[1]),k,axis=1)),h[2],q) for h,k,q in zip(H,sh,Q)]
def eye(im):x=np.asarray(im).astype(int);m=(x[...,0]>150)&(x[...,0]-x[...,1]>70)&(x[...,1]<150);m[:430]=0;m[540:]=0;m[:,:180]=0;m[:,620:]=0;l,k=ND.label(ND.binary_opening(m,iterations=2));z=ND.sum(m,l,range(1,k+1));o=np.argsort(z)[-2:]+1;return sorted([tuple(np.array(ND.center_of_mass(l==q))[::-1].round(1)) for q in o])
print('目の位置(px) 手本',eye(H[0][0]),'モデル',eye(H[0][1]));np.savez_compressed(NPZ,ref=R,mod=Q,an=AN,box=(X0,X1,Y0,Y1),cR=np.array([np.asarray(h[0]) for h in H]),cM=np.array([np.asarray(h[1]) for h in H]))
def ed(a):return a&~ND.binary_erosion(a,iterations=3)
W=Image.new('RGB',(4*S//2,3*S//2));e=[]
for i,a in enumerate(AN):
    u=(R[i]&Q[i]).sum()/(R[i]|Q[i]).sum();dt=ND.distance_transform_edt(~ed(R[i]));d=dt[ed(Q[i])].mean()*mm*1000;da=ends(R[i],np.asarray(H[i][0]));db=ends(Q[i],np.asarray(H[i][1]));dd=np.abs(da-db);d=np.nanmean(dd)*mm*1000 if (~np.isnan(dd)).any() else 0;e.append((u,d))
    if a%30==0:
        q=np.asarray(H[i][0]).copy()*.5+127;q[ed(R[i])]=(20,80,235);q[ed(Q[i])]=(235,30,30);j=a//30;t=Image.fromarray(q.astype('u1')).resize((S//2,S//2),Image.LANCZOS);ImageDraw.Draw(t).text((6,6),f'{a}  {u*100:.1f}%  {d:.1f}mm',fill='black');W.paste(t,(j%4*S//2,j//4*S//2))
W.save(OUT);print('ずれの真ん中の値 %.1fmm'%np.median([np.nanmedian(np.abs(ends(R[i],np.asarray(H[i][0]))-ends(Q[i],np.asarray(H[i][1]))))*mm*1000 for i in range(len(AN))]),end='  ');print('重なり平均 %.1f%% 輪かくのずれ平均 %.1fmm'%(np.mean([x[0] for x in e])*100,np.mean([x[1] for x in e])),' '.join(f'{a}:{x[1]:.1f}' for a,x in zip(AN,e)))
