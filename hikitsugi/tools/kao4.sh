cd /home/claude; bash em.sh _v3 "${1:-270,285,300,0}" "${2:--.06,.73,.10,.85}" /tmp/yy/a1.png 4400 | grep -v proxy;python3 -c "
from PIL import Image
im=Image.open('/tmp/yy/a1.png');w=im.width//2;O=Image.new('RGB',(w,im.height*2));O.paste(im.crop((0,0,w,im.height)),(0,0));O.paste(im.crop((w,0,2*w,im.height)),(0,im.height));O.save('/tmp/yy/a1.png')"
