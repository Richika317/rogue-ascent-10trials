cd /home/claude; bash em.sh _v3 "${1:-0,45,315,270}" "${2:--.105,.71,.105,.89}" /tmp/yy/a1.png 3600 | grep -v proxy; python3 -c "
from PIL import Image
im=Image.open('/tmp/yy/a1.png');w=im.width//2;O=Image.new('RGB',(w,im.height*2));O.paste(im.crop((0,0,w,im.height)),(0,0));O.paste(im.crop((w,0,2*w,im.height)),(0,im.height));O.save('/tmp/yy/a1.png')"
