# 顔を大きく 手本|今 : bash kao2.sh "角度,.." 枠 出力
cd /home/claude; M=${M:-_v3} python3 tonari.py elfin /tmp/yy/_k.png "$1" "${2:--.12,.70,.13,.90}" 2>&1 | grep -i " err"; python3 -c "
from PIL import Image
im=Image.open('/tmp/yy/_k.png');n=len('$1'.split(','));w=im.width//n;h=im.height;c=2;O=Image.new('RGB',(w*c,h*((n+1)//2)),'white')
for i in range(n):O.paste(im.crop((i*w,0,i*w+w,h)),(i%c*w,i//c*h))
O.save('${3:-/tmp/yy/kz.png}');print(O.size)"
