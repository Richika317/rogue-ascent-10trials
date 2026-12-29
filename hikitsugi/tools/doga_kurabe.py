# 移動の動きの 前(8130)と後(8123)をならべる動画: 実際の速さ1回 → 3分の1の速さ1回: python3 doga_kurabe.py キャラ 出力.mp4
import sys,os,subprocess,pickle,shutil
from PIL import Image,ImageDraw,ImageFont
CH,OUT=sys.argv[1:3];o='/tmp/dk_'+CH;shutil.rmtree(o,ignore_errors=True);os.makedirs(o)
ps=[subprocess.Popen(['python3','ugoki_strip.py',CH,f'/tmp/dk_{CH}_{p}.pkl',p]+sys.argv[3:4],env={**os.environ,'VID':'1'},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for p in('8130','8123')];[x.wait() for x in ps]
A,B=[pickle.load(open(f'/tmp/dk_{CH}_{p}.pkl','rb')) for p in('8130','8123')]
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24);n=0
for (nm,a),(_,b) in zip(A,B):
    fr=[]
    for x,y in zip(a,b):
        W=Image.new('RGB',(960,480));d=ImageDraw.Draw(W)
        for i,q in enumerate((x,y)): W.paste(Image.frombytes('RGB',(320,320),q).resize((480,480),Image.LANCZOS),(480*i,0))
        d.text((10,6),nm+'  前（今の公開版）',font=ft,fill='white',stroke_width=3,stroke_fill='black');d.text((490,6),'後（作業版）',font=ft,fill='white',stroke_width=3,stroke_fill='black');fr.append(W)
    for k,t in((1,'実際の速さ'),(3,'3分の1の速さ')):
        for W in fr:
            V=W.copy();ImageDraw.Draw(V).text((10,440),t,font=ft,fill='white',stroke_width=3,stroke_fill='black');V.save(f'{o}/{n:05d}.jpg',quality=90);n+=1
            for _ in range(k-1): os.link(f'{o}/{n-1:05d}.jpg',f'{o}/{n:05d}.jpg');n+=1
        for _ in range(12): os.link(f'{o}/{n-1:05d}.jpg',f'{o}/{n:05d}.jpg');n+=1
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','60','-i',f'{o}/%05d.jpg','-pix_fmt','yuv420p','-crf','22',OUT]);print(OUT,n/60,'秒')
