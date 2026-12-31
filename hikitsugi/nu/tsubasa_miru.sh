# 翼だけ作って 見る: bash nu/tsubasa_miru.sh [形態…]
cd /home/claude/nu; for f in ${@:-1 2 3}; do (W=1 P=${PP:-n${f}_karada} python3 nu$f.py > /tmp/yy/nu/logt$f.txt 2>&1; grep -i "error\|羽\|SKIN" /tmp/yy/nu/logt$f.txt | tail -4); done
cd ..; python3 - ${@:-1 2 3} <<'P'
import sys
from playwright.sync_api import sync_playwright as PP
from PIL import Image
S={1:(215,1480),2:(205,1500),3:(185,1470)};I=[]
with PP() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for f in map(int,sys.argv[1:]):
        s,so=S[f];w=1500;g=b.new_page(viewport=dict(width=2000,height=800));g.goto(f"http://localhost:8123/viewnu.html?m=out/nu{f}w&S={s}&sole={so}&cx=512,512&cy=600&w={w}&h=1200&a=0,180");g.wait_for_function("document.title=='ready'",timeout=90000);g.screenshot(path='/tmp/yy/nu/_t.png');r=Image.open('/tmp/yy/nu/_t.png').convert('RGB');a=Image.open(f'/home/claude/refs/nushi{f}wing.png').convert('RGB').crop((0,0,1536,1024)).resize((1200,800));o=Image.new('RGB',(3200,800));o.paste(a,(0,0));o.paste(r,(1200,0));I.append(o);g.close()
    b.close()
O=Image.new('RGB',(3200,800*len(I)))
for i,q in enumerate(I):O.paste(q,(0,800*i))
O.save('/tmp/yy/nu/tw.png');print(O.size)
P
