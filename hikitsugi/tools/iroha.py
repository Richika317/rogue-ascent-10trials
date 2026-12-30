# 髪の色を 手本と くらべる: 角度ごと・高さごとの まん中の色と 明るさの ばらつき
import subprocess,sys,numpy as np
from PIL import Image
A=sys.argv[1] if len(sys.argv)>1 else '0,45,90,135,180,225,270,315'
subprocess.run(['python3','tonari.py','astral','/tmp/_i.png',A,'-.115,.81,.115,1.0'],capture_output=True)
I=np.asarray(Image.open('/tmp/_i.png').convert('RGB')).astype(float);L=A.split(',');w=I.shape[1]//len(L);p=(w-10)//2
def hp(x):r,g,b=x[...,0],x[...,1],x[...,2];return (r>g+6)&(g>b+8)&(r>95)&(r-b<125)&(r-b>22)&((r-g)<(g-b)*1.9)
for i,a in enumerate(L):
    s=a.rjust(4)
    for o in(0,p):
        x=I[:,i*w+o:i*w+o+p]
        for h0,h1 in((.0,.3),(.3,.6),(.6,.95)):
            y=x[int(h0*x.shape[0]):int(h1*x.shape[0])];m=hp(y);q=y[m];l=q.mean(1);s+=' |%4d%4d%4d σ%2d'%(*np.median(q,0),l.std())
        s+=' ||'
    print(s)
