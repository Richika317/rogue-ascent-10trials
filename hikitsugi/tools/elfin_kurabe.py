# 見くらべ: 手本 / 前 / 今 を 6方向: python3 elfin_kurabe.py 出力
import subprocess,sys,shutil,os
from PIL import Image,ImageDraw,ImageFont
A=['0','45','90','180','270','315'];R=[];shutil.copy('kao_mae/elfin.glb','game/models/_h.glb')
for md in('_h','elfin'):subprocess.run(['python3','tonari.py','elfin','/tmp/_kk.png',','.join(A),'-.40,-.02,.40,1.03'],env={**os.environ,'M':md},capture_output=True);R.append(Image.open('/tmp/_kk.png').convert('RGB'))
os.remove('game/models/_h.glb');w=R[0].width//len(A);p=(w-10)//2;H=R[0].height;s=560;h=int(H*s/p);f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',40);O=Image.new('RGB',(s*6+60,h*3),'white');d=ImageDraw.Draw(O)
for i in range(6):
    for r,(im,o) in enumerate(((R[0],0),(R[0],p),(R[1],p))):
        q=im.crop((i*w+o,0,i*w+o+p,H))
        if o==0:
            px=q.load()
            for y in range(H):
                for x in list(range(0,130))+list(range(p-130,p)):
                    if sum(px[x,y])<12:px[x,y]=(250,250,250)
        O.paste(q.resize((s,h),Image.LANCZOS),(60+i*s,r*h))
for r,t in enumerate(('手本','前','今')):d.text((8,r*h+20),t,font=f,fill='#c03030')
O.save(sys.argv[1]);print(O.size)
