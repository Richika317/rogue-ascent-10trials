# 3形態を作って 横と後ろを1枚に: bash nu/san.sh → /tmp/yy/nu/kk.png
cd /home/claude; for f in 1 2 3; do bash nu/miru.sh $f 20,20,1004,1490 ${1:-0123} .6; cp /tmp/yy/nu/k.png /tmp/yy/nu/k_$f.png; grep "髪の検査\|Error" /tmp/yy/nu/log$f.txt; done; python3 -c "
from PIL import Image
O=Image.new('RGB',(590*4,882*3),'white')
for i in(1,2,3):
    a=Image.open(f'/tmp/yy/nu/k_{i}.png'); O.paste(a.crop((590*1,0,590*3,882)),(0,882*(i-1))); O.paste(a.crop((590*1,882,590*3,1764)),(1180,882*(i-1)))
O.save('/tmp/yy/nu/kk.png')"
