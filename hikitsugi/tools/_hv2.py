# 本当の画面で 攻撃の光を 大きく見る: python3 hikari_view.py 出力.png PORT 層 re|ct|sa|im コマ,…   環境 CH=キャラ(astral) CR=切りぬき x0,y0,x1,y1 D=距離
import sys,subprocess,os,pickle
from PIL import Image,ImageDraw,ImageFont
out,port,fl,w,ks=sys.argv[1:6];K=[int(k) for k in ks.split(',')];e=dict(os.environ,W='960',H='540',N=str(max(K)+1));r=subprocess.run([sys.executable,'jissen.py','/tmp/_hv2.pkl',port,fl,w],env=e,capture_output=True,text=True)
for l in r.stdout.splitlines():
    if 'ERR' in l: print(l)
if r.returncode: print(r.stderr[-800:])
L=pickle.load(open('/tmp/_hv2.pkl','rb'))[0][1];c=[int(x) for x in os.environ.get('CR','240,60,720,440').split(',')];cw,ch=c[2]-c[0],c[3]-c[1];n=int(os.environ.get('NC','4'));ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',20)
W=Image.new('RGB',(cw*n,ch*(-(-len(K)//n))))
for i,k in enumerate(K):
    im=Image.frombytes('RGB',(960,540),L[k]).crop(c);ImageDraw.Draw(im).text((6,4),str(k),font=ft,fill='white',stroke_width=2,stroke_fill='black');W.paste(im,(i%n*cw,i//n*ch))
W.save(out)
