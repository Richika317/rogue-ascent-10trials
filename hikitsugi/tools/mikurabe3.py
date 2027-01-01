# 手本・公開版(game/models/_pub.glb に写しておく)・作業版 を 3段で: python3 mikurabe3.py 出力 "角度,.." "x0,y0,x1,y1(mm)" 幅 [キャラ]
import sys,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
O,A,B,W=sys.argv[1],sys.argv[2].split(','),sys.argv[3],int(sys.argv[4]);CH=sys.argv[5] if len(sys.argv)>5 else 'elfin';bx=','.join('%.5f'%(float(v)/1620) for v in B.split(','));R=[]
import os
for pt in('_pub',CH):
    subprocess.run(['python3','tonari.py',CH,'/tmp/_m3.png',','.join(A),bx],capture_output=True,env={**os.environ,'M':pt});I=cv2.imread('/tmp/_m3.png');n=len(A);w=I.shape[1]//n;p=(w-10)//2;H=int(W*I.shape[0]/p);f=lambda o:np.hstack([cv2.resize(I[:,i*w+o:i*w+o+p],(W,H),interpolation=cv2.INTER_AREA) for i in range(n)])
    if pt=='_pub':R.append(f(0))
    R.append(f(p))
im=Image.fromarray(np.vstack(R)[...,::-1]);d=ImageDraw.Draw(im);import glob;ft=ImageFont.truetype(sorted(glob.glob('/usr/share/fonts/**/*CJK*Bold*.tt*',recursive=True)+glob.glob('/usr/share/fonts/**/*CJK*.tt*',recursive=True))[0],30)
for i,t in enumerate(('手本','公開版(前)','今回')):d.rectangle((0,i*H,200,i*H+42),fill='white');d.text((8,i*H+2),t,fill=(190,0,0),font=ft)
im.save(O,quality=92);print(im.size)
