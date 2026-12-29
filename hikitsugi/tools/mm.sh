# 早い確認(焼きこみなし): bash mm.sh "角度 枠" "角度 枠" → /tmp/q.png
cd /home/claude; [ -n "$SKIP" ] || python3 fuku_astral.py kao_mae/astral.glb /tmp/c1.glb >/tmp/fu.txt 2>&1 || { tail -5 /tmp/fu.txt; rm -f /tmp/q.png; exit 1; }; tail -1 /tmp/fu.txt; cp /tmp/c1.glb game/models/_h.glb; i=0; for v in "$@"; do i=$((i+1)); set -- $v; python3 memori.py $1 $2 /tmp/mm$i.png _h >/dev/null; done; rm -f game/models/_h.glb; python3 -c "
from PIL import Image
I=[Image.open(f'/tmp/mm{k+1}.png') for k in range($i)];I=[a.resize((2400,int(a.height*2400/a.width)),Image.LANCZOS) for a in I];W=Image.new('RGB',(2400,sum(a.height for a in I)));y=0
for a in I:W.paste(a,(0,y));y+=a.height
W.save('/tmp/q.png')"
