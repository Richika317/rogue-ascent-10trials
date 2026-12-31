# 作って 数字は出さず 並べるだけ(早い): bash mm.sh "角度" 枠 幅 列
cd /home/claude; python3 elfin3.py /tmp/yy/v3.glb 2>&1 | grep -iE "error|Trace|line|だめ|ZeroDiv" | tail -5; cp /tmp/yy/v3.glb game/models/_v3.glb; [ -n "$1" ] && M=_v3 python3 tonari.py elfin /tmp/yy/_mm.png "$1" "$2" 2>&1 | grep -iE " err"; python3 - "${3:-1900}" "${4:-9}" "$1" <<'P'
import sys;from PIL import Image
a=Image.open('/tmp/yy/_mm.png');W,C=int(sys.argv[1]),int(sys.argv[2]);n=len(sys.argv[3].split(','));w=a.width//n;C=min(C,n);R=-(-n//C);o=Image.new('RGB',(w*C,a.height*R))
for i in range(n):o.paste(a.crop((i*w,0,i*w+w,a.height)),(i%C*w,i//C*a.height))
o.resize((W,int(o.height*W/o.width)),Image.LANCZOS).save('/tmp/yy/mm.png')
P
