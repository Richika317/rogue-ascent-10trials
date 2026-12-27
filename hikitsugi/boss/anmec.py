# 虹彩の色を 絵と3Dで 高さごとに くらべる
import numpy as np,sys
from PIL import Image
import subprocess
E={1:(196,26.2,1.0,6.7,6.3,262,1484),2:(216,29.7,1.0,7.4,6.9,266,1506),3:(309,25.7,1.1,6.1,5.5,248,1454)}
hx=lambda c:'#%02x%02x%02x'%tuple(int(round(v)) for v in c)
for n,(ey,cx,cy,rx,ry,S,to) in E.items():
    a=np.asarray(Image.open(f'/home/claude/refs/angel{n}.png').convert('RGB')).astype(float); w=60; h=28
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}&a=0&o={2*h/S}&y={(to-ey)/S}','/tmp/m2.png','1200','560'],capture_output=True); m=np.asarray(Image.open('/tmp/m2.png').convert('RGB')).astype(float)
    print('第',n)
    for v in (-.75,-.5,-.25,0,.25,.5,.75):
        A=[];M=[]
        for sd in (-1,1):
            for u in np.linspace(-.5,.5,9):
                x,y=sd*(cx+u*rx),cy+v*ry; A.append(a[int(round(ey+y)),int(round(512+x))]); M.append(m[int((y+h)*10),int((x+w)*10)])
        A,M=np.median(A,0),np.median(M,0); print(v,'絵',hx(A),'3D',hx(M),'差',int(abs(A-M).mean()))
    for nm,x,y in (('白目',cx+rx+2.3,2.5),('ほお',31,14),('ひたい',20,-9)): 
        A=np.median([a[int(ey+y)+j,int(512+sd*x)+i] for sd in (-1,1) for i in (-1,0,1) for j in (-1,0,1)],0); M=np.median([m[int((y+h)*10),int((sd*x+w)*10)] for sd in (-1,1)],0); print(nm,'絵',hx(A),'3D',hx(M))
