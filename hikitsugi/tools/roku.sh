# 6方向の 手本(上)/今回(下): bash roku.sh 出力 角度6こ
cd /home/claude; sed 's/for md in(.*)/for md in("astral",)/;' kao_kurabe3.py >/dev/null
python3 - "$1" "$2" <<'P'
import subprocess,sys
from PIL import Image
A=sys.argv[2].split(',');o=Image.new('RGB',(800*((len(A)+1)//2),3200),'white')
subprocess.run(['python3','tonari.py','astral','/tmp/_r.png',sys.argv[2],'-.125,.775,.125,1.025'],capture_output=True)
R=Image.open('/tmp/_r.png').convert('RGB');w=R.width//len(A);p=(w-10)//2;k=(len(A)+1)//2
for i in range(len(A)):
    for j,s in enumerate((0,p)):o.paste(R.crop((i*w+s,0,i*w+s+p,R.height)).resize((800,800),Image.LANCZOS),(i%k*800,(i//k*2+j)*800))
o.save(sys.argv[1])
P
