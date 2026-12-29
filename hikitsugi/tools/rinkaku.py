# 輪かくを2色で重ねる(青=絵、赤=モデル): python3 rinkaku.py モデル 出力 [絵=refs/maou2.png] [S=236] [SOLE=1503] [DX=0,-27,0,27]
# うすい青=絵にあってモデルに無い所(足りない)、うすい赤=モデルだけにある所(はみ出し)。4面それぞれの 重なり を出す。
import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from playwright.sync_api import sync_playwright
A=sys.argv; m,out=A[1],A[2]; ref=A[3] if len(A)>3 else '/home/claude/refs/maou2.png'; S=float(A[4]) if len(A)>4 else 236; SOLE=float(A[5]) if len(A)>5 else 1503; DX=list(map(int,(A[6] if len(A)>6 else '0,-27,0,27').split(',')))
R=Image.open(ref).convert('RGB'); n=4; w=R.width//n; H=R.height; P=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f in range(n):
        g=b.new_page(viewport={'width':w,'height':H}); g.goto(f'http://localhost:8123/viewg.html?m={m}&a={[0,90,180,-90][f]}&o={H/S}&y={(SOLE-H/2)/S}'); g.wait_for_function("document.title=='ready'",timeout=200000); g.screenshot(path=f'/tmp/_r{f}.png'); g.close()
        M=Image.open(f'/tmp/_r{f}.png').convert('RGB'); s=Image.new('RGB',(w,H),M.getpixel((4,4))); s.paste(M,(DX[f],0)); P.append(s)
from scipy import ndimage as ND
def mask(im,t):
    a=np.abs(np.asarray(im).astype(int)-np.asarray(im)[4,4].astype(int)).max(2)>t
    a=ND.binary_closing(a,iterations=3); a=ND.binary_fill_holes(a); l,k=ND.label(a)   # 中の穴をうめ、小さなごみを消す → 外の輪かくだけ
    if k: z=ND.sum(a,l,range(1,k+1)); a=np.isin(l,[i+1 for i,v in enumerate(z) if v>400])
    return a
def edge(a,r=2):
    i=Image.fromarray((a*255).astype(np.uint8)); return (np.asarray(i.filter(ImageFilter.MaxFilter(2*r+1)))>0)&~(np.asarray(i.filter(ImageFilter.MinFilter(2*r+1)))>0)
O=Image.new('RGB',(w*n,H*2+60),'white'); d=ImageDraw.Draw(O); nm=['正面','横','後ろ','横(反対)']; res=[]
for f in range(n):
    r=R.crop((f*w,0,f*w+w,H)); a=mask(r,22); bb=mask(P[f],22)
    for im,row in ((r,0),(P[f],1)):
        base=np.asarray(im).astype(float)*.35+255*.65; c=base.copy()
        c[a&~bb]=c[a&~bb]*.55+np.array([120,170,255])*.45; c[bb&~a]=c[bb&~a]*.55+np.array([255,130,130])*.45
        c[edge(a)]=[20,80,230]; c[edge(bb)]=[230,30,30]; c[edge(a)&edge(bb)]=[90,20,120]
        O.paste(Image.fromarray(c.astype(np.uint8)),(f*w,60+row*H))
    v=(round((a&bb).sum()/(a|bb).sum(),3),round((bb&~a).sum()/a.sum(),3),round((a&~bb).sum()/a.sum(),3)); res.append(v); print(nm[f],'重なり',v[0],'はみ出し',v[1],'足りない',v[2])
O.save(out)
