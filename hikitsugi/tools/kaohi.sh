# 顔を原画と同じ大きさで重ねてくらべる: kaohi.sh 回 → /tmp/kh回.png
cd /home/claude/boss; for k in 1 2; do KAO=1 IQ=$k timeout 200 python3 iq1.py > /tmp/kb$k.log 2>&1 & done; wait; grep -i "error" /tmp/kb?.log; cd ..
for k in 1 2; do python3 shot.py "http://localhost:8123/viewg.html?m=b_kao$k&a=0,90,40&o=0.69124&y=4.8157" /tmp/ko$k.png 2160 675 >/dev/null 2>&1; done
python3 - $1 <<'P'
import sys
from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24); C=Image.new('RGB',(2160,1410),'white'); d=ImageDraw.Draw(C)
for r,(n,x,y,X2,Y2) in enumerate((('icequeen1',430,285,0,0),('icequeen2',434,253,0,0))):
    a=Image.open(f'/home/claude/refs/{n}.png').convert('RGB').crop((x,y,x+160,y+150)).resize((720,675),3); m=Image.open(f'/tmp/ko{r+1}.png').convert('RGB'); f=m.crop((0,0,720,675)); q=Image.new('RGB',(720,675),(244,244,246)); q.paste(f,(-1*4 if r==0 else 0,0)); o=Image.blend(a,q,.5)
    s=Image.open(f'/home/claude/refs/{n}.png').convert('RGB').crop((1370,250,1370+181,250+170)).resize((int(181*4.5/1.13),int(170*4.5/1.13)),3)
    y0=r*705+30
    C.paste(a.resize((576,540)),(0,y0)); C.paste(q.resize((576,540)),(576,y0)); C.paste(o.resize((576,540)),(1152,y0)); 
    C.paste(m.crop((720,0,1440,675)).resize((432,405)),(1728,y0)); C.paste(m.crop((1440,0,2160,675)).resize((288,270)),(1800,y0+405))
    for i,t in enumerate(('原画','モデル','重ね','横・ななめ')): d.text((576*i+8,r*705),t+f' 第{r+1}　{sys.argv[1]}回目' if i==1 else t,fill=(30,30,90),font=ft)
d.text((700,1385),"",fill=0)
C.save(f'/tmp/kh{sys.argv[1]}.png')
P
python3 - <<'P'
from PIL import Image; import numpy as np
for r,(n,x,y) in enumerate((('icequeen1',430,285),('icequeen2',434,253))):
    a=np.asarray(Image.open(f'/home/claude/refs/{n}.png').convert('RGB').crop((x,y,x+160,y+150)).resize((720,675)),int); m=np.asarray(Image.open(f'/tmp/ko{r+1}.png').convert('RGB').crop((0,0,720,675)),int)
    for t,(p,q,u,v) in dict(ほお=(290,470,440,520),前髪=(300,255,400,330),くび=(330,612,390,660) if r==0 else (330,625,395,650),横髪=(60,420,130,560),うしろ髪=(250,600,300,670)).items(): print('第%d'%(r+1),t,'原画',a[q:v,p:u].reshape(-1,3).mean(0).round().astype(int),'モデル',m[q:v,p:u].reshape(-1,3).mean(0).round().astype(int))
P
