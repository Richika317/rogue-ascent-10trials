# エルフィンを 手本と並べて見る: bash emiru.sh "角度,.." 枠 出力 [幅]
cd /home/claude; M=elfin_n python3 tonari.py elfin /tmp/yy/_e.png "$1" "$2" 2>&1 | grep -i err; python3 -c "
from PIL import Image
im=Image.open('/tmp/yy/_e.png');w=${4:-2200};im.resize((w,int(im.height*w/im.width)),Image.LANCZOS).save('$3')"
