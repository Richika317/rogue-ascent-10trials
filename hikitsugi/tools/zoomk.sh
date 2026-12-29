# 部分の拡大くらべ: bash zoomk.sh [モデル名] → /tmp/zz1.png(頭のリボン・肩・胸) /tmp/zz2.png(腰・すそ・くつ)
cd /home/claude; export M=${1:-astral}; T="python3 tonari.py astral"
$T /tmp/y1.png 45,90 .0,.86,.16,1.0 >/dev/null; $T /tmp/y2.png 0,45 .0,.70,.17,.85 >/dev/null; $T /tmp/y3.png 0,30 -.08,.70,.08,.84 >/dev/null
$T /tmp/y4.png 0,45 -.09,.52,.09,.68 >/dev/null; $T /tmp/y5.png 0,45 -.13,.0,.13,.23 >/dev/null; $T /tmp/y6.png 0,180 -.15,.40,.15,.55 >/dev/null
python3 - <<'P'
from PIL import Image
for o,ks in(('/tmp/zz1.png',(1,2,3)),('/tmp/zz2.png',(4,5,6))):
    I=[Image.open(f'/tmp/y{k}.png').convert('RGB') for k in ks];I=[i.resize((2200,int(i.height*2200/i.width)),Image.LANCZOS) for i in I];W=Image.new('RGB',(2200,sum(i.height for i in I)));y=0
    for i in I:W.paste(i,(0,y));y+=i.height
    W.save(o);print(W.size)
P
