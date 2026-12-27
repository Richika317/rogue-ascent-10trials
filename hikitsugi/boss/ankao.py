# 顔の見比べ: 絵(上)と3D(下) 正面・横・ななめ, 同じ大きさ → /tmp/akao{n}.png
import subprocess,sys,os
SF=os.environ.get('SF','')
from PIL import Image
for n in map(int,sys.argv[1:] or (1,2,3)):
    S={1:262,2:266,3:248}[n]; ey={1:196,2:216,3:309}[n]; to={1:1478,2:1500,3:1448}[n]+6; W=800; h=130; y0=ey-60
    a=Image.open(f'/home/claude/refs/angel{n}.png').convert('RGB'); o=Image.new('RGB',(W*3,W*2),'white')
    o.paste(a.crop((512-65,y0,512+65,y0+130)).resize((W,W),Image.LANCZOS),(0,0))
    # 横の絵: 顔の前のはしを そろえる
    import numpy as np
    b=np.asarray(a.crop((1024,0,2048,1536))).astype(int); row=b[ey+20:ey+40]; m=(abs(row-b[5,5]).max(2)>24).any(0); xs=np.where(m)[0]; x0=xs[0]
    for q in range(len(xs)-12):
        if xs[q+12]-xs[q]==12: x0=xs[q]; break
    o.paste(a.crop((1024+x0-25,y0,1024+x0+105,y0+130)).resize((W,W),Image.LANCZOS),(W,0))
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}{SF}&a=0,90,35&o={h/S}&y={(to-y0-65)/S}','/tmp/k9.png',str(W*3),str(W)],capture_output=True); o.paste(Image.open('/tmp/k9.png').convert('RGB'),(0,W)); o.save(f'/tmp/akao{n}.png')
