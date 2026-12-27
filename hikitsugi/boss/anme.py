# 目の見比べ: 絵(左)と 3D(右)を 同じ大きさで → /tmp/me.png / film/tenshi_me.png   引数 = 形態
import subprocess,sys
from PIL import Image,ImageDraw,ImageFont; import glob
FT=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f][0],26)
W,H=1200,560; o=Image.new('RGB',(W*2,H*3),'white'); w=60; h=w*H/W
for r,n in enumerate((1,2,3)):
    S={1:262,2:266,3:248}[n]; ey={1:196,2:216,3:309}[n]; to={1:1478,2:1500,3:1448}[n]+6
    a=Image.open(f'/home/claude/refs/angel{n}.png').convert('RGB').crop((512-w,int(ey-h+4),512+w,int(ey+h+4))).resize((W,H),Image.LANCZOS); o.paste(a,(0,r*H))
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}&a=0&o={2*h/S}&y={(to-ey-4)/S}','/tmp/m1.png',str(W),str(H)],capture_output=True); o.paste(Image.open('/tmp/m1.png').convert('RGB'),(W,r*H))
o.save('/tmp/me.png')
