# 技の 始めの構えを 4方向から大きく: bash miru4.sh 技 コマ… (3つまで)
cd /home/claude; T=$1; shift; i=0
for a in 0 60 120 -60; do i=$((i+1)); TE=1 TD=${TD:-.8} NOFX=1 ST=1 F0=0 N=22 CA=$a S=420 VID=1 timeout 150 python3 waza_strip.py astral /tmp/q$i.pkl 8123 $T >/dev/null 2>&1; done
python3 - $* <<'P'
import pickle,sys
from PIL import Image,ImageDraw
K=[int(x) for x in sys.argv[1:]];S=420;W=Image.new('RGB',(S*4,S*len(K)))
for i in range(4):
    L=pickle.load(open(f'/tmp/q{i+1}.pkl','rb'))[0][1]
    for r,k in enumerate(K): W.paste(Image.frombytes('RGB',(S,S),L[k]),(S*i,S*r));ImageDraw.Draw(W).text((S*i+6,S*r+4),str(k),fill='white')
W.save('/tmp/w.png')
P
