# 女王の確認: iqz.sh 1|2 出力 → 上=原画(正面 後ろ 横) 下=モデル
cd /home/claude; python3 shot.py "http://localhost:8123/viewg.html?m=b_icequeen$1&a=0,180,90&o=$(python3 -c "print(1536/217)")&y=$(python3 -c "print((1405-768)/217)")" /tmp/_z.png 2100 1050 >/dev/null 2>&1; python3 shot.py "http://localhost:8123/viewg.html?m=b_icequeen$1&a=0,20,160&d=5.4&h=5.2&y=4.7&f=30" /tmp/_y.png 2100 800 > /dev/null 2>&1
python3 - $1 $2 <<'P'
import sys
from PIL import Image
a=Image.open(f'/home/claude/refs/icequeen{sys.argv[1]}.png').convert('RGB'); C=Image.new('RGB',(2100,2900),'white')
for k,i in enumerate((0,2,1)): C.paste(a.crop((i*1024,0,i*1024+1024,1536)).resize((700,1050),3),(k*700,0))
C.paste(Image.open('/tmp/_z.png').convert('RGB'),(0,1050)); C.paste(Image.open('/tmp/_y.png').convert('RGB'),(0,2100)); C.save(sys.argv[2])
P
