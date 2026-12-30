# 部品の場所を 全部の角度から 3Dで出す(手本と今を 同じ方法で): python3 ichi.py [モデル名]
#  耳かざり(赤い小さい丸)と ひとみ(赤むらさき)を 15°ごとに さがし, 頭の横ずれ・大きさのちがいを ひとみで そろえてから 最小二乗で (左右x, 高さy, 前後z) mm を出す
import sys,os,subprocess,numpy as np,cv2,json
M=sys.argv[1] if len(sys.argv)>1 else 'astral';A=list(range(0,360,15));T=1575.;B=(-130,1290,190,1420);B=(-190,1290,190,1420)
subprocess.run(['python3','tonari.py','astral','/tmp/_ic.png',','.join(map(str,A)),','.join('%.5f'%(v/T) for v in B)],env={**os.environ,'M':M},capture_output=True)
I=cv2.imread('/tmp/_ic.png');H=I.shape[0];w=I.shape[1]//len(A);p=(w-10)//2;mm=(B[3]-B[1])/H
def blobs(x,kind):
    h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV);b,g,r=[x[...,i].astype(int) for i in range(3)]
    m=((r-g>95)&(r-b>75)&(r>125)) if kind=='mimi' else ((r-g>70)&(b-g>10)&(r>110))
    m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5)));n,l,s,c=cv2.connectedComponentsWithStats(m);return [(c[i][0]*mm+B[0],B[3]-c[i][1]*mm,s[i][4]*mm*mm,s[i][2]*mm,s[i][3]*mm) for i in range(1,n)]
D={}
for k,o in(('手本',0),('今',p)):
    for i,a in enumerate(A):
        x=I[:,i*w+o:i*w+o+p];D[k,a]=dict(mimi=[q for q in blobs(x,'mimi') if 1315<q[1]<1352 and 15<q[2]<160 and q[3]<16 and q[4]<20],me=[q for q in blobs(x,'me') if 1355<q[1]<1395 and q[2]>60])
for k in('手本','今'):
    print('==',k)
    for a in A:print(a,'耳',[tuple(np.round(q,0).astype(int)) for q in D[k,a]['mimi']],'目',[tuple(np.round(q,0).astype(int)) for q in D[k,a]['me']])
