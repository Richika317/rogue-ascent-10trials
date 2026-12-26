cd /home/claude/boss; KARA=1 IQ=${1:-1} timeout 200 python3 iq1.py 2>&1 | grep -i "error"; cd ..; python3 shot.py "http://localhost:8123/viewg.html?m=b_kara&a=-90,0,-35&d=3.2&h=4.86&y=4.76&f=17" /tmp/_at.png 1800 760 > /dev/null 2>&1
python3 - <<'P'
from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30); u=Image.open('/mnt/user-data/uploads/d51477d3-image.png').convert('RGB').resize((1800,787),3); C=Image.new('RGB',(1800,1550),'white'); C.paste(u,(0,0)); C.paste(Image.open('/tmp/_at.png').convert('RGB'),(0,790)); d=ImageDraw.Draw(C); d.text((16,8),'資料',fill='white',font=ft); d.text((16,800),'女王の頭（髪の下）',fill=(40,50,110),font=ft); C.save('/home/claude/film/atama.png')
P
