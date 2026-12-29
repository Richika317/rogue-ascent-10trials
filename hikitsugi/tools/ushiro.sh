cd /home/claude; export M=_h; cp /tmp/c1.glb game/models/_h.glb; python3 tonari.py astral /tmp/ak0.png ${1:-180,0} -.13,.79,.13,1.01 >/dev/null 2>&1; rm -f game/models/_h.glb; python3 -c "
from PIL import Image
a=Image.open('/tmp/ak0.png').convert('RGB');w=a.width//2;h=int(a.height*1900/w);W=Image.new('RGB',(1900,h*2))
for i in(0,1):W.paste(a.crop((i*w,0,i*w+w,a.height)).resize((1900,h),Image.LANCZOS),(0,i*h))
W.save('/tmp/ak.png')"
