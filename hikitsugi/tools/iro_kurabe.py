# 部品ごとの色を 手本とくらべる(sRGB の 10,25,50,75,90%): python3 iro_kurabe.py モデル名 "角度" 枠  … 髪=明るく うすい色
import sys,subprocess,os,numpy as np;from PIL import Image
M,A,B=sys.argv[1:4];subprocess.run(['python3','tonari.py','elfin','/tmp/_ik.png',A,B],env={**os.environ,'M':M},capture_output=True);I=np.asarray(Image.open('/tmp/_ik.png').convert('RGB')).astype(int);n=len(A.split(','));w=I.shape[1]//n;p=(w-10)//2
from hakari import iro
for i in range(n):
    for t,o in(('手本',0),('今',p)):
        q=I[:,i*w+o:i*w+o+p];l=iro(q);m=(q.min(2)<246)
        for k,nm in((5,'髪'),(1,'茶'),(2,'紺')):
            h=(l==k)&m
            if h.sum()>3000:print(A.split(',')[i],t,nm,h.sum(),[np.percentile(q[h],x,axis=0).astype(int).tolist() for x in(10,25,50,75,90)])
