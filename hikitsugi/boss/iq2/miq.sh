# 使い方: miq.sh モデル名 動画(b01|b02) 出力  → 上=動画 下=モデル(8方向) , 出力_k=顔と上半身
cd /home/claude; m=$1
python3 shot.py "http://localhost:8123/viewg.html?m=$m&a=0,45,90,135&o=6.6&y=2.95" /tmp/_a.png 2400 860 >/dev/null 2>&1; python3 shot.py "http://localhost:8123/viewg.html?m=$m&a=180,225,270,315&o=6.6&y=2.95" /tmp/_b.png 2400 860 >/dev/null 2>&1
python3 shot.py "http://localhost:8123/viewg.html?m=$m&a=0,40,90,180&d=4.6&h=4.75&y=4.6&f=30" /tmp/_c.png 2800 900 >/dev/null 2>&1
python3 - $2 $3 <<'P'
import sys
from PIL import Image
C=Image.new('RGB',(2400,1720*2+0),'white')
for r in (0,1):
    for k in range(4): C.paste(Image.open(f'/home/claude/douga/{sys.argv[1]}_{r*4+k}.png').convert('RGB').resize((600,800)),(k*600,r*1720+30))
    C.paste(Image.open('/tmp/_a.png' if r==0 else '/tmp/_b.png').convert('RGB'),(0,r*1720+860))
C.save(sys.argv[2]); Image.open('/tmp/_c.png').save(sys.argv[2].replace('.png','_k.png'))
P
