# 手本と今の 色の分布を 部品ごとにくらべる(本当の塗りで描いた絵): python3 iro_hakaru.py モデル "角度,.."
import sys,subprocess,os,numpy as np;from PIL import Image
from hakari import iro
M,A=sys.argv[1],sys.argv[2];subprocess.run(['python3','tonari.py','elfin','/tmp/_ic.png',A,'-.38,-.02,.38,1.03'],env={**os.environ,'M':M,'ASI':'3.2'},capture_output=True);I=np.asarray(Image.open('/tmp/_ic.png').convert('RGB'));n=len(A.split(','));w=I.shape[1]//n;p=(w-10)//2
for k,nm in((5,'髪'),(2,'紺'),(1,'茶'),(4,'白布'),(3,'緑')):
    for s,t in((0,'手本'),(1,'今')):
        c=np.concatenate([(lambda q:q[(iro(q)==k)&(q.min(-1)<(246 if k in(4,5) else 256))])(I[:,i*w+s*p+2:i*w+s*p+p-4]) for i in range(n)]);L=c@[.3,.59,.11];o=[c[np.abs(L-np.percentile(L,q)).argsort()[:200]].mean(0).round().astype(int).tolist() for q in(5,25,50,75,95)];print(nm,t,len(c),'暗5%',o[0],'25%',o[1],'中',o[2],'75%',o[3],'明95%',o[4])
