# 手本 / 今の公開版 / 作業版 を 8方向で ならべる → astral_tehon_kurabe.png
cd /home/claude; cp pub/models/astral.glb game/models/_t.glb
for m in _t astral; do M=$m python3 tonari.py astral /tmp/A$m.png 0,45,180,270 -.36,0,.36,1.03 >/dev/null; M=$m python3 tonari.py astral /tmp/B$m.png 0,45,180,300 -.13,.80,.13,1.02 >/dev/null; done; rm -f game/models/_t.glb
python3 - <<'P'
from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
def cells(f):
    a=Image.open(f).convert('RGB');w=a.width//4;return[(a.crop((i*w,0,i*w+(w-20)//2,a.height)),a.crop((i*w+(w-20)//2,0,i*w+w-20,a.height))) for i in range(4)]
rows=[]
for k in 'BA':
    o,n=cells(f'/tmp/{k}_t.png'),cells(f'/tmp/{k}astral.png')
    for pr in((0,1),(2,3)):
        r=Image.new('RGB',(2400,int(400*n[0][0].height/n[0][0].width)),'white');d=ImageDraw.Draw(r)
        for q,i in enumerate(pr):
            for c,im in enumerate((n[i][0],o[i][1],n[i][1])):
                r.paste(im.resize((398,r.height),Image.LANCZOS),((q*3+c)*400,0));d.text(((q*3+c)*400+8,4),('手本','前（公開版）','今回')[c],font=ft,fill=(200,20,40) if c==2 else (40,40,60),stroke_width=3,stroke_fill='white')
        d.line((1199,0,1199,r.height),fill=(220,30,30),width=4);rows.append(r)
W=Image.new('RGB',(2400,sum(r.height for r in rows)));y=0
for r in rows:W.paste(r,(0,y));y+=r.height
W.save('/home/claude/astral_tehon_kurabe.png')
P
