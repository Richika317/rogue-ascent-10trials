# 2段目を 2方向から見る: bash miru2.sh [名前]
cd /home/claude; python3 ken_tsukuru.py > /tmp/ken.txt || exit 1; head -1 /tmp/ken.txt; N=${1:-2段目}
CA=${A:-60} S=250 timeout 280 python3 ugoki_strip.py astral /tmp/r1.png 8123 $N 2>&1 | grep 'カク\|ERR'; CA=${B:--40} S=250 timeout 280 python3 ugoki_strip.py astral /tmp/r2.png 8123 $N >/dev/null 2>&1
python3 -c "
from PIL import Image
a=Image.open('/tmp/r1.png');b=Image.open('/tmp/r2.png');W=Image.new('RGB',(2500,1000));W.paste(a,(0,0));W.paste(b,(0,500));W.save('/tmp/r.png')"
