# 顔の見くらべ: 手本 / 公開版 / 作業版 を 0,30,330,45,285° で: python3 kao_kurabe.py 出力
import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
A=['0','30','330','45','285'];R=[]
import os,shutil
shutil.copy('pub/game/models/astral.glb' if os.path.exists('pub/game/models/astral.glb') else 'pub/models/astral.glb','game/models/_h.glb')
for md in('_h','astral'):
    r=subprocess.run(['python3','tonari.py','astral','/tmp/_kk.png',','.join(A),'-.075,.815,.075,.965'],env={**os.environ,'M':md},capture_output=True,text=True);print(r.stderr[-300:] if r.returncode else 'ok');R.append(Image.open('/tmp/_kk.png').convert('RGB'))
w=R[0].width//len(A);p=(w-10)//2;s=560;ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',34);O=Image.new('RGB',(s*len(A),s*3),'white')
for i in range(len(A)):
    for r,(im,o) in enumerate(((R[0],0),(R[0],p),(R[1],p))):O.paste(im.crop((i*w+o,0,i*w+o+p,im.height)).resize((s,s),Image.LANCZOS),(i*s,r*s))
d=ImageDraw.Draw(O)
for r,t in enumerate(('手本','今の公開版','今回')):d.text((10,r*s+6),t,font=ft,fill=(200,20,40),stroke_width=4,stroke_fill='white')
O.save(sys.argv[1]);print(O.size)

os.remove('game/models/_h.glb')
