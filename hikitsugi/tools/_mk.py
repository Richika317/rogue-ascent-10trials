import pickle,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s)
def ff(o,w,h): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','60','-i','-','-c:v','libx264','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',o],stdin=subprocess.PIPE)
def tx(d,xy,t,s=26): d.text(xy,t,font=F(s),fill='white',stroke_width=3,stroke_fill='black')
# 斬撃 前|今
p=ff('astral_zangeki_hikari.mp4',1280,360);sh=Image.new('RGB',(1280,360*4));r=0
for k,n,z,pk in(('re','1〜4段目',125,(20,102)),('sa','トリプルラッシュ',105,(70,)),('ct','反撃',70,(26,))):
    A,B=[pickle.load(open(f'/tmp/zd_{q}_{k}.pkl','rb'))[0][1] for q in 'ba']
    for rep in(1,2):
        for i in range(min(z,len(A),len(B))):
            W=Image.new('RGB',(1280,360))
            for j,X in enumerate((A,B)): W.paste(Image.frombytes('RGB',(960,540),X[i]).resize((640,360),Image.LANCZOS),(640*j,0))
            d=ImageDraw.Draw(W);tx(d,(16,150),'さっき');tx(d,(656,150),'今');tx(d,(16,186),n+(' ゆっくり' if rep>1 else ''),20)
            if rep==1 and i in pk: sh.paste(W,(0,360*r));r+=1
            for _ in range(rep): p.stdin.write(W.tobytes())
p.stdin.close();p.wait();sh.save('astral_zangeki_hikari.png')
# まばたき 前|今|エルフィン
O,N,E=[pickle.load(open(f'/tmp/me_{q}.pkl','rb'))[0] for q in 'one'];S=480
def win(L,c,a=24,b=66): return [L[min(max(i,0),len(L)-1)] for i in range(c-a,c+b)]
R=[O[12:36]+O[0:66],win(N,194),win(E,288)];p=ff('mabataki.mp4',S*3,S)
for rep in(1,1,4):
    for i in range(90):
        W=Image.new('RGB',(S*3,S))
        for j,X in enumerate(R): W.paste(Image.frombytes('RGB',(S,S),X[i]),(S*j,0))
        d=ImageDraw.Draw(W);[tx(d,(S*j+12,8),t+(' ゆっくり' if rep>1 else ''),24) for j,t in enumerate(('さっき','今','今(エルフィン)'))]
        for _ in range(rep): p.stdin.write(W.tobytes())
p.stdin.close();p.wait()
T=Image.new('RGB',(240*10,480))
for r,X in enumerate(R[:2]):
    for i in range(10): T.paste(Image.frombytes('RGB',(S,S),X[22+i*2]).resize((240,240)),(240*i,240*r))
T.save('/tmp/zan/mb.png')
