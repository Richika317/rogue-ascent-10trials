# 前の勝ちの動き(公開版 8130)から 手の場所・刃の向き・関節の角度を 取り出す → kachi_mae.npy
from kachi_h30 import open_
from playwright.sync_api import sync_playwright as P
import numpy as np
with P() as p:
    b,g=open_(p)
    r=g.evaluate('''()=>{globalThis.KANSEI=0;const R=RG,G=R.k.root.parent;PO({...R.set.idle});R.pose('win',7);const out=[];const inv=new TH.Matrix4(),V=TH.Vector3;for(let i=0;i<=138;i++){if(i)R.update(1/60,{speed:0,ground:true});G.updateMatrixWorld(true);inv.copy(G.matrixWorld).invert();const w=n=>R.n[n].getWorldPosition(new V()).applyMatrix4(inv);const a=R.n.weaponR.localToWorld(new V()).applyMatrix4(inv),d=R.n.weaponR.localToWorld(new V(0,0,1)).applyMatrix4(inv).sub(a).normalize(),e=R.n.weaponR.localToWorld(new V(1,0,0)).applyMatrix4(inv).sub(a).normalize();out.push([i/60,...w('handR').toArray(),...d.toArray(),R.fl*57.3,R.rs*57.3,...w('foreR').toArray(),R.gs,...R.j.armR.c,...R.j.foreR.c,...R.j.handR.c,...e.toArray(),...w('armR').toArray(),...R.j.hips.c,...R.j.chest.c])}return out}''');b.close()
a=np.array(r);np.save('/home/claude/kachi_mae.npy',a)
for q in a[::4]:print('%.2f 手 %.2f %.2f %.2f 刃 上下%4.0f 横%4.0f F%4.0f R%4.0f ひじ %.2f %.2f %.2f | 腕 %4.0f %4.0f %4.0f 前腕 %4.0f %4.0f %4.0f 手首 %4.0f %4.0f %4.0f'%(q[0],*q[1:4],np.degrees(np.arcsin(q[5])),np.degrees(np.arctan2(-q[4],q[6])),q[7],q[8],*q[9:12],*q[13:22]))
