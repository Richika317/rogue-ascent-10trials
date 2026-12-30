# 画面に出る まっ黒な点(計算がこわれた画素)を さがす: python3 kuroten.py PORT 層 技 コマ数
import sys,subprocess,os,pickle,numpy as np
from scipy import ndimage as nd
e=dict(os.environ,W='960',H='540',N=sys.argv[4]);subprocess.run([sys.executable,'jissen.py',f'/tmp/_kt{os.getpid()}.pkl',*sys.argv[1:4]],env=e,capture_output=True,text=True);L=pickle.load(open(f'/tmp/_kt{os.getpid()}.pkl','rb'))[0][1];os.remove(f'/tmp/_kt{os.getpid()}.pkl')
A=[np.frombuffer(x,np.uint8).reshape(540,960,3).astype(int) for x in L];o=[]
for i in range(1,len(A)-1):
    k=(A[i].max(2)<=2)&(A[i-1].max(2)>25)&(A[i+1].max(2)>25);k[:60]=0;k[400:,700:]=0;k[380:,:140]=0;l,n=nd.label(k,np.ones((3,3)))
    for j,c in enumerate(nd.sum(k,l,range(1,n+1))):
        if c>=5: o.append((i,int(c),tuple(int(v) for v in nd.center_of_mass(k,l,j+1))))
print(sys.argv[3],'黒い点',len(o),o[:14])
