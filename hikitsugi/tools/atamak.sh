# 首から上の 大きい拡大くらべ: bash atamak.sh [モデル] "角度,角度" → /tmp/ak.png
cd /home/claude; export M=${1:-astral}; python3 tonari.py astral /tmp/ak0.png ${2:-0,45} ${3:--.13,.83,.13,1.01} >/dev/null 2>&1; python3 -c "
from PIL import Image
a=Image.open('/tmp/ak0.png').convert('RGB');w=a.width//2;W=Image.new('RGB',(1900,int(a.height*1900/w)*2))
for i in(0,1):W.paste(a.crop((i*w,0,i*w+w,a.height)).resize((1900,W.height//2),Image.LANCZOS),(0,i*(W.height//2)))
W.save('/tmp/ak.png');print(W.size)"
