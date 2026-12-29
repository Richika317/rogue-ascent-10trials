cd /home/claude; python3 fuku_astral.py kao_mae/astral.glb /tmp/c1.glb >/tmp/fu.txt 2>&1 || { tail -5 /tmp/fu.txt; rm -f /tmp/ww.png; exit 1; }; tail -1 /tmp/fu.txt; bash kaku.sh; python3 - <<'P'
from PIL import Image
I=[Image.open(f'/tmp/w{i}.png').convert('RGB') for i in(1,2,3,4)];W=Image.new('RGB',(2400,sum(int(i.height*2400/i.width) for i in I)));y=0
for i in I:t=i.resize((2400,int(i.height*2400/i.width)),Image.LANCZOS);W.paste(t,(0,y));y+=t.height
W.save('/tmp/ww.png')
P
