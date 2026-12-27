# 翼つき全身を 絵と並べる → film/tenshi_tsubasa.png
import subprocess
from PIL import Image
o=Image.new('RGB',(3*1400,1400),'white')
for k,n in enumerate((1,2,3)):
    S={1:262,2:266,3:248}[n]; T={1:1484,2:1506,3:1454}[n]; H=1900
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}&a=0,62&o={H/S}&y={(T-660)/S}',f'/tmp/w{n}.png','2800','1400'],capture_output=True)
    m=Image.open(f'/tmp/w{n}.png').convert('RGB').resize((1400,700),Image.LANCZOS); r=Image.open(f'/home/claude/refs/angel{n}w.png').convert('RGB'); 
    for i in (0,1): c=r.crop((i*1024,180,i*1024+1024,1380)).resize((597,700),Image.LANCZOS); o.paste(c,(k*1400+50+i*700,0))
    o.paste(m,(k*1400,700))
o.save('/home/claude/film/tenshi_tsubasa.png'); o.resize((2100,700),Image.LANCZOS).save('/tmp/w.png')
