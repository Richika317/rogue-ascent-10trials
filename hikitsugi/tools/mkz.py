# 近くから見る: python3 mkz.py モデル 出力 "角度,高さ,広さ;…"
import sys,subprocess
from PIL import Image
m,o,L=sys.argv[1],sys.argv[2],[q.split(',') for q in sys.argv[3].split(';')]; I=[]
for i,(a,y,w) in enumerate(L): subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m={m}&a={a}&o={w}&y={y}',f'/tmp/z{i}.png','900','900'],capture_output=True); I.append(Image.open(f'/tmp/z{i}.png').convert('RGB'))
c=min(3,len(I)); W=Image.new('RGB',(900*c,900*((len(I)+c-1)//c))); [W.paste(p,(i%c*900,i//c*900)) for i,p in enumerate(I)]; W.save(o)
