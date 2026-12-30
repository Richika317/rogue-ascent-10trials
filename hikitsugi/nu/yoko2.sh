# 大きく 横にならべる(左=手本 右=今): bash nu/yoko2.sh 形態 view → /tmp/yy/nu/y{形態}{view}.png
cd /home/claude; python3 nu/kura.py $1 ${3:-20,20,1004,1490} /tmp/yy/nu/_y.png $2 ${4:-.98} | tail -1; python3 -c "
from PIL import Image
a=Image.open('/tmp/yy/nu/_y.png');w,h=a.size;O=Image.new('RGB',(w*2,h//2));O.paste(a.crop((0,0,w,h//2)),(0,0));O.paste(a.crop((0,h//2,w,h)),(w,0));O.save('/tmp/yy/nu/y$1$2.png')"
