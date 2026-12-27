# 髪を ぐるっと8方向 + 絵 → film/tenshi_kami.png
import subprocess
from PIL import Image,ImageDraw,ImageFont; import glob
FT=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f][0],28)
W=600; Hh={1:850,2:850,3:850}; o=Image.new('RGB',(3600,3*(1246)),(24,24,28)); d=ImageDraw.Draw(o)
for i,n in enumerate((1,2,3)):
    S={1:262,2:266,3:248}[n]; to={1:1478,2:1500,3:1448}[n]+6; y0={1:30,2:20,3:90}[n]; H=850; Y=i*1246; a=Image.open(f'/home/claude/refs/angel{n}.png').convert('RGB')
    d.text((12,Y+4),f'第{n}形態　上の左3つ＝絵（正面・横・うしろ）　ほか＝今の3D　上の右＝ななめ前・ななめうしろ・真上より　下＝正面・ななめ・横・ななめうしろ・うしろ・反対の横',font=FT,fill='white')
    for q in range(3): o.paste(a.crop((1024*q+87,y0,1024*q+937,y0+H)).resize((W,W),3),(q*W,Y+46))
    def sh(A,w,h,hh,yy): subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}_n&a={A}&o={hh/S}&y={(to-yy)/S}','/tmp/k5.png',str(w),str(h)],capture_output=True); return Image.open('/tmp/k5.png').convert('RGB')
    o.paste(sh('325,215,20',1800,600,H*.52,y0+H*.27),(1800,Y+46)); o.paste(sh('0,45,90,135,180,270',3600,600,H,y0+H/2),(0,Y+646))
o.save('/home/claude/film/tenshi_kami.png')
