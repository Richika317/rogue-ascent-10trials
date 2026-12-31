# 頭の大写し(今だけ): bash fm.sh "角度,.." 枠 出力
cd /home/claude; M=_v3 python3 tonari.py elfin /tmp/yy/b.png "$1" "${2:--.09,.765,.09,.90}" 2>&1 | grep " err"; python3 - "$1" "${3:-/tmp/yy/b2.png}" "${4:-0}" <<'P'
import sys;from PIL import Image
a=Image.open('/tmp/yy/b.png');n=len(sys.argv[1].split(','));w=a.width//n;p=(w-10)//2;R=2 if n>2 else 1;C=-(-n//R);o=Image.new('RGB',(p*C,a.height*R))
for i in range(n):o.paste(a.crop((i*w+p,0,i*w+2*p,a.height)),(i%C*p,i//C*a.height))
o.thumbnail((2000,2000));o.save(sys.argv[2])
P
