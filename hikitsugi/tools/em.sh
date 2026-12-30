# 手本 | 公開版(kao_mae) | 今 を並べる: bash em.sh モデル "角度,.." 枠 出力 [幅]
cd /home/claude; [ -f game/models/_pub.glb ] || cp kao_mae/elfin.glb game/models/_pub.glb
M=_pub python3 tonari.py elfin /tmp/yy/_p.png "$2" "$3" 2>&1 | grep -i " err"; M=$1 python3 tonari.py elfin /tmp/yy/_q.png "$2" "$3" 2>&1 | grep -i " err"
python3 -c "
from PIL import Image
a=Image.open('/tmp/yy/_p.png').convert('RGB');b=Image.open('/tmp/yy/_q.png').convert('RGB');n=len('$2'.split(','));w=a.width//n;p=(w-10)//2;O=Image.new('RGB',(n*(3*p+12),a.height),'red')
for i in range(n):
    O.paste(a.crop((i*w,0,i*w+p,a.height)),(i*(3*p+12),0));O.paste(a.crop((i*w+p,0,i*w+2*p,a.height)),(i*(3*p+12)+p+3,0));O.paste(b.crop((i*w+p,0,i*w+2*p,a.height)),(i*(3*p+12)+2*p+6,0))
W=${5:-2300};O.resize((W,int(O.height*W/O.width)),Image.LANCZOS).save('$4')"
