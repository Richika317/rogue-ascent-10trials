# 堕天使長: 動画と8方向で見比べ(翼なし) → film/tenshi_kurabe.png
import subprocess
from PIL import Image,ImageDraw,ImageFont; import glob
FT=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f][0],26)
o=Image.new('RGB',(8*300,4*400+100),(24,24,28)); d=ImageDraw.Draw(o)
for r,(v,n,S,F,A,nf) in enumerate((('a04',1,262,(0,2.5,4,5,7,8.6,9.9,11),(0,45,90,135,180,225,270,315),288),('a05',3,248,(0,2.5,4,5,7,8.9,10,11),(0,-45,-90,-135,180,135,90,45),269))):
    d.text((10,r*850+8),f'第{n}形態　上＝いただいた動画　下＝今の3D（翼なし）',font=FT,fill='white'); to={1:1484,3:1454}[n]; H=1640
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}_n&a={",".join(map(str,A))}&o={H/S}&y={(to-740)/S}','/tmp/k.png','2400','400'],capture_output=True); m=Image.open('/tmp/k.png').convert('RGB'); o.paste(m,(0,r*850+50+400))
    for k,f in enumerate(F): subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/claude/douga/v/{v}.mp4','-vf',f'select=eq(n\\,{int(f*nf/12)})','-frames:v','1','/tmp/k1.png']); o.paste(Image.open('/tmp/k1.png').convert('RGB').resize((300,400)),(k*300,r*850+50))
o.save('/home/claude/film/tenshi_kurabe.png')
