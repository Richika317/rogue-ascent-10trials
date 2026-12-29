cd /home/claude; for c in 150 60; do CA=$c python3 ugoki_strip.py astral /tmp/k$c.png 8123 回転斬り 2>&1 | grep "ERR\|Error\|回転斬り"; done; python3 -c "
from PIL import Image
a=[Image.open(f'/tmp/k{c}.png') for c in(150,60)];h=min(570,a[0].height);W=Image.new('RGB',(1900,h*2));W.paste(a[0],(0,0));W.paste(a[1],(0,h));W.save('/tmp/kk3.png')"
