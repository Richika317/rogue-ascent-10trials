cd /home/claude; python3 shot.py "http://localhost:8123/viewg.html?m=b_kara&a=0,90,180&d=17&h=3&y=2.6&f=19" /tmp/_ka.png 1800 900 > /dev/null 2>&1
python3 - <<'P'
from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30); u=Image.open('/mnt/user-data/uploads/2689bc9b-image.png').convert('RGB').crop((0,0,1024,473)).resize((1800,831),3); C=Image.new('RGB',(1800,1735),'white'); C.paste(u,(0,0)); C.paste(Image.open('/tmp/_ka.png').convert('RGB'),(0,834)); d=ImageDraw.Draw(C); d.text((16,10),'資料',fill='white',font=ft); d.text((16,844),'女王の体（服の下）',fill=(40,50,110),font=ft); C.save('/home/claude/film/karada.png')
P
