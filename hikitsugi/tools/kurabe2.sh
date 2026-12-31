# bash kurabe2.sh "角度" 枠 幅 : 手本|今 を1列に(作る所から)
cd /home/claude; python3 elfin3.py /tmp/yy/v3.glb 2>&1 | grep -E "Err|err:|だめ|rror" ; cp /tmp/yy/v3.glb game/models/_v3.glb;M=_v3 python3 tonari.py elfin /tmp/yy/_mm.png "$1" "$2" 2>&1 | grep " err"; python3 -c "
from PIL import Image
a=Image.open('/tmp/yy/_mm.png');a.resize((${3:-2560},int(a.height*${3:-2560}/a.width)),Image.LANCZOS).save('/tmp/yy/mm.png')"
