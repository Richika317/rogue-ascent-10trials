# 4面図と同じ向き・同じ大きさで並べる: python3 cmp4.py 名前 S cx sole "角度4つ" 横ずれ(4つ) → /tmp/cmp_名前.png, 重なりの割合
import sys,subprocess,numpy as np
from PIL import Image
n,S,cx,sole,ang=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; dx=[float(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else [0]*4; dy=[float(v) for v in sys.argv[7].split(',')] if len(sys.argv)>7 else [0]*4
R=Image.open(f'/home/claude/refs/{n}.png').convert('RGB'); H=R.height; w=R.width//4; o=H/S; y=(sole-H/2)/S; k=720/H; cw=int(w*k)
subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m={__import__('os').environ.get('MODEL','b_'+n)}&a={ang}&o={o}&y={y}',f'/tmp/c_{n}.png',str(cw*4),'720'],capture_output=True)
M=Image.open(f'/tmp/c_{n}.png').convert('RGB'); O=Image.new('RGB',(cw*4,1440),'white')
for i in range(4):
    r=R.crop((i*w,0,i*w+w,H)).resize((cw,720),Image.LANCZOS); m=M.crop((i*cw,0,i*cw+cw,720)); s=Image.new('RGB',(cw,720),(244,244,246)); s.paste(m,(int((cx-w/2+dx[i])*k),int(dy[i]*k))); O.paste(r,(i*cw,0)); O.paste(s,(i*cw,720)); f=lambda im:np.abs(np.asarray(im).astype(int)-np.asarray(im)[4,4].astype(int)).max(2)>22; a,b=f(r),f(s); print(i,'重なり',round((a&b).sum()/(a|b).sum(),3),'はみ出し',round((b&~a).sum()/a.sum(),3),'足りない',round((a&~b).sum()/a.sum(),3))
O.save(f'/tmp/cmp_{n}.png')
