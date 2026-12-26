# 白い服の4面くらべ: 輪郭の重なりと色の割合。iqcheck.py 参考図 モデル S sole dx(4) dy(4) 正面の腕(open/なし) 出力
import sys,subprocess,json,urllib.parse,numpy as np,cv2; sys.path.insert(0,'/home/claude/boss')
from PIL import Image; from iqc import solid,cloI,view
n,m,S,sole=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); dx=[float(v) for v in sys.argv[5].split(',')]; dy=[float(v) for v in sys.argv[6].split(',')]; op=sys.argv[7]; out=sys.argv[8]; H=1536; o=H/S; y=(sole-H/2)/S; M=[]
A=json.loads(op) if op!='-' else {}
for i,a in enumerate((0,90,180,-90)):
    subprocess.run(['python3','/home/claude/shot.py',f"http://localhost:8123/viewg.html?m={m}&a={a}&o={o}&y={y}"+('&p='+urllib.parse.quote(json.dumps(A)) if i==0 and A else ''),'/tmp/_c.png','1024','1536'],capture_output=True); x=np.asarray(Image.open('/tmp/_c.png').convert('RGB')); x=np.roll(x,(int(dy[i]),int(dx[i])),(0,1)); M.append(x)
def col(v,mk):
    h=cv2.cvtColor(v,cv2.COLOR_RGB2HSV).astype(int); H_,s,V=h[...,0]*2,h[...,1],h[...,2]; k=mk.sum(); r=v.astype(int); return [round(100*(q&mk).sum()/k) for q in ((s<=22)&(V>225),(s>22)&(s<=105)&(H_>190)&(H_<290),(s>105)&(H_>195)&(H_<260),(r[...,0]-r[...,2]>8))]
O=[]
for i in range(4):
    a=view(n,i); s=solid(n,i,14 if i%2 else 9); k,L,st,_=cv2.connectedComponentsWithStats(s.astype(np.uint8)); s=L==1+st[1:,4].argmax(); b=np.abs(M[i].astype(int)-M[i][3,3].astype(int)).max(2)>1; b=cv2.morphologyEx(b.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); C,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); b=cv2.drawContours(np.zeros_like(b),C,-1,1,-1)>0
    print(('正面','横','後ろ','横')[i],'重なり',round((s&b).sum()/(s|b).sum(),3),'はみ出し',round((b&~s).sum()/s.sum(),3),'足りない',round((s&~b).sum()/s.sum(),3),'| 白/うす紫/青/はだ金 原画',col(a,s),'モデル',col(M[i],b)); O.append(np.concatenate([a,M[i]],0))
Image.fromarray(np.concatenate(O,1)).resize((1920,1440),3).save(out)
