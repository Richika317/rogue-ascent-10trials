# 胸〜腰の大写し(左=手本 右=今): bash nu/ue.sh 形態 [view]
cd /home/claude; python3 nu/kura.py $1 112,300,912,860 /tmp/yy/nu/_u.png ${2:-0} 1.2;python3 -c "
from PIL import Image
a=Image.open('/tmp/yy/nu/_u.png');w,h=a.size;O=Image.new('RGB',(w*2,h//2));O.paste(a.crop((0,0,w,h//2)),(0,0));O.paste(a.crop((0,h//2,w,h)),(w,0));O.save('/tmp/yy/nu/u$1.png')"
