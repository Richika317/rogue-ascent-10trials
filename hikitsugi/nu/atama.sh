# 頭の大写し(正面・横・後ろ): bash nu/atama.sh 形態 [枠] → /tmp/yy/nu/h.png
cd /home/claude; for v in 0 1 2; do python3 nu/kura.py $1 ${2:-312,150,712,470} /tmp/yy/nu/h$v.png $v 1.7 >/dev/null; done; python3 -c "
from PIL import Image
a=[Image.open(f'/tmp/yy/nu/h{v}.png') for v in(0,1,2)];O=Image.new('RGB',(a[0].width*3,a[0].height))
for i,q in enumerate(a):O.paste(q,(i*q.width,0))
O.save('/tmp/yy/nu/h.png');print(O.size)"
