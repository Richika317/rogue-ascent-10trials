# 頭ぜんぶの見比べ 上=絵 下=3D(正面・横・うしろ・ななめ) → /tmp/ahd{n}.png  SF=_n で翼なし
import subprocess,sys,os
from PIL import Image
SF=os.environ.get('SF','')
for n in map(int,sys.argv[1:] or (1,2,3)):
    S={1:262,2:266,3:248}[n]; ey={1:196,2:216,3:309}[n]; to={1:1478,2:1500,3:1448}[n]+6; W=600; h=400; y0=max(0,ey-175)
    a=Image.open(f'/home/claude/refs/angel{n}.png').convert('RGB'); o=Image.new('RGB',(W*4,W*2),'white')
    for i,(x,p) in enumerate(((512,0),(1536,1),(2560,2))): o.paste(a.crop((x-200,y0,x+200,y0+h)).resize((W,W),3),(p*W,0))
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}{SF}&a=0,90,180,35&o={h/S}&y={(to-y0-h/2)/S}','/tmp/k8.png',str(W*4),str(W)],capture_output=True); o.paste(Image.open('/tmp/k8.png').convert('RGB'),(0,W)); o.save(f'/tmp/ahd{n}.png')
