# 大きく見る: rjz.py OUT  (絵 / モデル を2形態×2方向)
import subprocess,sys
from PIL import Image
o=Image.new('RGB',(2400,2400))
for r,k in enumerate((1,2)):
    R=Image.open(f'/home/claude/refs/raiju{k}.png').convert('RGB')
    for c,(a,i) in enumerate(((0,0),(62,1))):
        o.paste(R.crop((i*1536+(200 if i==0 else 60),0,i*1536+(1330 if i==0 else 1190),1024)).resize((1200,1087)).crop((0,0,1200,1200)) if 0 else R.crop((i*1536+(250 if i==0 else 60),0,i*1536+(1274 if i==0 else 1084),1024)).resize((600,600)),(c*1200,r*1200)); S=172 if k==2 else 192
        subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_raiju{k}&a={a}&d=17&h=3.4&y=2.55&f=20',f'/tmp/z{k}{i}.png','1200','1200'],capture_output=True)
        m=Image.open(f'/tmp/z{k}{i}.png').convert('RGB'); o.paste(m.crop((0,0,1200,1200)).resize((1200,1200)) if 0 else m,(c*1200,r*1200)); o.paste(R.crop((i*1536+(250 if i==0 else 60),0,i*1536+(1274 if i==0 else 1084),1024)).resize((330,330)),(c*1200,r*1200))
o.save(sys.argv[1])
