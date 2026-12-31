# 4角度を 2x2 で(作る所から): bash kake4.sh "a,b,c,d" 枠 [作らない=1]
cd /home/claude; [ -z "$3" ] && { python3 elfin3.py /tmp/yy/v3.glb 2>&1 | grep -E "Err|だめ|rror"; cp /tmp/yy/v3.glb game/models/_v3.glb; }
M=_v3 python3 tonari.py elfin /tmp/yy/_mm.png "$1" "$2" 2>&1 | grep " err"; python3 - "$1" <<'P'
import sys;from PIL import Image
a=Image.open('/tmp/yy/_mm.png');n=len(sys.argv[1].split(','));w=a.width//n;o=Image.new('RGB',(w*2,a.height*((n+1)//2)));[o.paste(a.crop((i*w,0,i*w+w,a.height)),(i%2*w,i//2*a.height)) for i in range(n)];o.resize((2400,int(o.height*2400/o.width)),Image.LANCZOS).save('/tmp/yy/mm.png')
P
