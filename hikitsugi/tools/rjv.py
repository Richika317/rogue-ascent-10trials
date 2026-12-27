# 回転動画と8方向で並べる: film/rj_douga1/2.png
import subprocess
from PIL import Image,ImageDraw,ImageFont; import glob
FT=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f][0],30)
for k,(v,sg,W0) in enumerate((('a02',1,960),('a03',-1,1280)),1):
    A=[sg*45*i for i in range(8)]; T=(0,1.9,3.0,4.6,6.0,7.5,9.0,10.4) if k==1 else (0,1.5,3.0,4.6,6.0,7.5,9.0,10.5); S=172 if k==2 else 192
    subprocess.run(['python3','/home/claude/shot.py',f"http://localhost:8123/viewg.html?m=b_raiju{k}&a={','.join(map(str,A))}&d=24&h=3.6&y=2.6&f=16",f'/tmp/v{k}.png','3840','480'],capture_output=True)
    M=Image.open(f'/tmp/v{k}.png').convert('RGB'); O=Image.new('RGB',(3840,48+960),(24,24,28)); ImageDraw.Draw(O).text((14,4),f'雷獣 第{k}形態　上＝いただいた回転動画　下＝新しいモデル',font=FT,fill='white')
    for i in range(8):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(T[i]),'-i',f'/home/claude/douga/v/{v}.mp4','-frames:v','1','/tmp/vf.png']); f=Image.open('/tmp/vf.png').convert('RGB'); h=f.height; w=int(h); x=(f.width-w)//2; O.paste(f.crop((x,0,x+w,h)).resize((480,480)),(i*480,48))
    O.paste(M,(0,528)); O.save(f'/home/claude/film/rj_douga{k}.png')
