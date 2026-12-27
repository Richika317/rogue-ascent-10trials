# 大きく見る: anz.py N OUT  上=絵(前・横・後ろ) 下=モデル(前・横・後ろ・斜め)
import subprocess,sys
from PIL import Image
n=int(sys.argv[1]); S={1:262,2:266,3:248}[n]; T={1:1484,2:1506,3:1454}[n]; R=Image.open(f'/home/claude/refs/angel{n}.png').convert('RGB'); o=Image.new('RGB',(4096,3072),'white'); [o.paste(R.crop((i*1024,0,i*1024+1024,1536)),(i*1024,0)) for i in range(4)]
r=subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}&a=0,90,180,35&o={1536/S}&y={(T-768)/S}','/tmp/anz.png','4096','1536'],capture_output=True,text=True); print([l for l in (r.stdout+r.stderr).split('\n') if 'rror' in l][:3])
o.paste(Image.open('/tmp/anz.png').convert('RGB'),(0,1536)); o.save('/tmp/anz_full.png'); o.resize((2048,1536),Image.LANCZOS).save(sys.argv[2])
