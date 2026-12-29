# 目・耳を 6つの角度で拡大: bash meee.sh [モデル] → /tmp/q.png
cd /home/claude; export M=${1:-astral}; for v in "a 30,60" "b 90,270" "c 300,330"; do set -- $v; python3 tonari.py astral /tmp/u$1.png $2 -.07,.82,.07,.935 >/dev/null 2>&1; done; python3 -c "
from PIL import Image
I=[Image.open(f'/tmp/u{k}.png').convert('RGB') for k in 'abc'];I=[a.resize((2300,int(a.height*2300/a.width)),Image.LANCZOS) for a in I];W=Image.new('RGB',(2300,sum(a.height for a in I)));y=0
for a in I:W.paste(a,(0,y));y+=a.height
W.save('/tmp/q.png');print(W.size)"
