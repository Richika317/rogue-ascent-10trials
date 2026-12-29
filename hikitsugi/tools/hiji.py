# ひじの角度(180=まっすぐ)と 手首だけで振っていないか(肩から手先の動き 対 刃の回転)を 前の版と並べて測る
import numpy as np,kachi_h,kachi_h30
from playwright.sync_api import sync_playwright as P
JS='''()=>{globalThis.KANSEI=0;const R=RG,G=R.k.root.parent,V=TH.Vector3,inv=new TH.Matrix4(),out=[];PO({...R.set.idle});R.pose('win',7);for(let i=0;i<=150;i++){if(i)R.update(1/60,{speed:0,ground:true});G.updateMatrixWorld(true);inv.copy(G.matrixWorld).invert();const w=n=>R.n[n].getWorldPosition(new V()).applyMatrix4(inv).toArray();out.push([...w('armR'),...w('foreR'),...w('handR'),...R.n.weaponR.localToWorld(new V(0,0,.8)).applyMatrix4(inv).toArray()])}return out}'''
A=[]
with P() as p:
    for K in(kachi_h30,kachi_h):b,g=K.open_(p);A.append(np.array(g.evaluate(JS)));b.close()
an=lambda q:180-np.degrees(np.arccos((((q[:,3:6]-q[:,:3])*(q[:,6:9]-q[:,3:6])).sum(1)/np.linalg.norm(q[:,3:6]-q[:,:3],axis=1)/np.linalg.norm(q[:,6:9]-q[:,3:6],axis=1)).clip(-1,1)))
e0,e1=an(A[0]),an(A[1])
for t in(.27,.40,.45,.50,.55,.60,.66,.80,1.0,1.1,1.2,1.35,1.5,1.6,1.7,1.8,2.0,2.4):
    i=int(round(t*60));print('%.2f秒 ひじ 前%4.0f 今%4.0f | 剣先の場所の差 %3.0f mm'%(t,e0[i],e1[i],np.linalg.norm(A[0][i,9:]-A[1][i,9:])*1000))

# ひじの曲がる向き: 表(KW)の角度から。前(+)なら人の曲がり方, マイナスは 逆に折れている
import json,re
from scipy.spatial.transform import Rotation as Ro
K=np.array(json.loads(re.search(r'const KW=(\[\[.*?\]\]);',open('game/js/motion.js').read(),re.S).group(1)),float)
d=Ro.from_euler('XYZ',K[:,24:27]/10,degrees=True).apply([0,-1,0]);f=np.degrees(np.arctan2(d[:,2],-d[:,1]));sd=np.degrees(np.arcsin(d[:,0]))
print('ひじの曲がる向き: 一番小さい %.0f度(%.2f秒) 一番大きい %.0f度 | 横への折れ 最大 %.0f度(%.2f秒)'%(f.min(),f.argmin()/60,f.max(),np.abs(sd).max(),np.abs(sd).argmax()/60))
