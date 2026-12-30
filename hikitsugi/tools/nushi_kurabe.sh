# 迷宮の主の 見くらべ3枚と ゲームの中の姿: bash nushi_kurabe.sh → dasu/nushi{1,2,3}_kurabe.png, dasu/nushi_game.png
cd /home/claude
for f in 1 2 3; do bash nu/miru.sh $f 20,20,1004,1490 0123 .6 | tail -1; cp /tmp/yy/nu/k.png /tmp/yy/nu/k_$f.png; done
n=0; for d in 16 19 22; do python3 pose_ita.py 9 $n 0 $d /tmp/yy/gg$n.jpg "idle:1.5:18" 760 900 2>/dev/null | tail -1; n=$((n+1)); done
python3 - <<'P'
from PIL import Image,ImageDraw,ImageFont
import subprocess
fp=subprocess.run(['fc-match','-f','%{file}','Noto Serif CJK JP'],capture_output=True,text=True).stdout; F=ImageFont.truetype(fp,40)
for i,n in ((1,''),(2,'円盤の玉座'),(3,'くずれゆく回廊')):
    a=Image.open(f'/tmp/yy/nu/k_{i}.png').convert('RGB').resize((1968,1470),Image.LANCZOS); O=Image.new('RGB',(1968,1580),(30,24,48)); O.paste(a,(0,110)); ImageDraw.Draw(O).text((20,28),f'迷宮の主　第{i}形態'+('' if i==1 else f'　{n}')+'　　上=手本　下=今の3Dモデル',font=F,fill='white'); O.save(f'dasu/nushi{i}_kurabe.png')
O=Image.new('RGB',(2280,900))
for i in range(3): O.paste(Image.open(f'/tmp/yy/gg{i}.jpg'),(760*i,0))
O.save('dasu/nushi_game.png')
P
