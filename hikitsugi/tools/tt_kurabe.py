# ターンテーブル動画と モデルを 回しながら 輪かくを2色で重ねる: python3 tt_kurabe.py 動画 モデル(models/astral) 出力 [骨の回転JSON] [コマ数=8]
# 青=動画(手本)、赤=モデル。動画の各コマに 一番よく合う モデルの角度を 15度きざみで さがす。高さをそろえ、足もとで 左右をそろえる。
import sys,subprocess,urllib.parse,numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageFont
from scipy import ndimage as ND
from playwright.sync_api import sync_playwright
V,m,out=sys.argv[1:4]; J=sys.argv[4] if len(sys.argv)>4 else '{"armL":68,"armR":-68}'; K=int(sys.argv[5]) if len(sys.argv)>5 else 8; HN=640; W=720
nf=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',V],capture_output=True,text=True).stdout.strip().strip(','))
def clean(a):
    a=ND.binary_closing(a,iterations=3); a=ND.binary_fill_holes(a); l,k=ND.label(a)
    if k: z=ND.sum(a,l,range(1,k+1)); a=l==(int(np.argmax(z))+1)
    return a
def norm(a,im=None):     # 高さ HN、足もと(下の18%)のまん中を 画面のまん中へ
    ys,xs=np.where(a); y0,y1=ys.min(),ys.max(); h=y1-y0+1; ft=np.where(a[int(y1-h*.18):y1+1].any(0))[0]; cx=(ft.min()+ft.max())/2; k=HN/h
    def f(i,mode):
        i=i.crop((int(cx-W/2/k),int(y0-40/k),int(cx+W/2/k),int(y0+(HN+40)/k))).resize((W,HN+80),mode); return i
    return np.asarray(f(Image.fromarray((a*255).astype(np.uint8)),Image.BILINEAR))>127,(f(im,Image.LANCZOS) if im is not None else None)
FR=[]
for i in range(K):
    n=int(i*nf/K); subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-vf',f"select='eq(n,{n})'",'-frames:v','1','/tmp/_f.png']); im=Image.open('/tmp/_f.png').convert('RGB'); x=np.asarray(im).astype(int)
    a=(np.abs(x-x[6,6]).max(2)>46)|(x.max(2)-x.min(2)>34); a=clean(a); ys=np.where(a.any(1))[0]; yb=int(ys.max()-(ys.max()-ys.min())*.13); g_=(x.max(2)-x.min(2)<26)&(x.min(2)>118); a[yb:]&=~g_[yb:]; a[yb:]=ND.binary_opening(a[yb:],structure=np.ones((9,1))); FR.append(norm(clean(a),im))        # うすい灰色の地面の影は ひろわない
MD={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':720,'height':720})
    for a in range(0,360,15):
        g.goto(f'http://localhost:8123/viewt.html?m={m}&a={a}&w='+urllib.parse.quote(J)); g.wait_for_function("document.title=='ready'",timeout=60000); g.screenshot(path='/tmp/_m.png'); x=np.asarray(Image.open('/tmp/_m.png').convert('RGB')).astype(int); MD[a]=norm(clean(x.sum(2)<600))[0]
def edge(a,r=2):
    i=Image.fromarray((a*255).astype(np.uint8)); return (np.asarray(i.filter(ImageFilter.MaxFilter(2*r+1)))>0)&~(np.asarray(i.filter(ImageFilter.MinFilter(2*r+1)))>0)
fn=subprocess.run("fc-list :lang=ja -f '%{file}\n' | grep -i sans | grep -i regular | head -1",shell=True,capture_output=True,text=True).stdout.strip(); F=ImageFont.truetype(fn,26)
tot={sg:sum((a&MD[(sg*round(i*360/K/15)*15)%360]).sum()/(a|MD[(sg*round(i*360/K/15)*15)%360]).sum() for i,(a,_) in enumerate(FR)) for sg in (1,-1)}; SG=int(__import__('os').environ.get('SG',0)) or max(tot,key=tot.get); print('回る向き',SG,tot)       # 動画は 240コマで ちょうど1回転(同じ速さ)と見る
c=4; O=Image.new('RGB',(W*c,(HN+130)*((K+c-1)//c)),'white'); d=ImageDraw.Draw(O); R=[]
for i,(a,im) in enumerate(FR):
    # 点数は まん中の帯だけ(動画はTポーズ、モデルは腕を下げているので 腕とマントは くらべない); k=max(sc,key=sc.get); bb=MD[k]; R.append((k,sc[k]))
    k=(SG*round(i*360/K/15)*15)%360; bb=MD[k]; v=(a&bb).sum()/(a|bb).sum(); R.append((k,v)); sc={k:v}
    q=np.asarray(im).astype(float)*.35+255*.65; q[a&~bb]=q[a&~bb]*.55+np.array([120,170,255])*.45; q[bb&~a]=q[bb&~a]*.55+np.array([255,130,130])*.45; q[edge(a)]=[20,80,230]; q[edge(bb)]=[230,30,30]; q[edge(a)&edge(bb)]=[90,20,120]
    x,y=(i%c)*W,(i//c)*(HN+130); O.paste(Image.fromarray(q.astype(np.uint8)),(x,y+50)); d.text((x+20,y+10),f'{i+1}コマ目　モデルの角度 {k}°　重なり {sc[k]*100:.1f}%',fill=(20,20,20),font=F)
    print(i,'角度',k,'重なり',round(sc[k],3))
O.save(out); print('平均',round(sum(v for _,v in R)/len(R),3))
