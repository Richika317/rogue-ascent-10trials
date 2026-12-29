# 刃の向き: 剣の形(どちらが刃か)と, 振っている時に 刃が 進む向きを向いているか(度: 0=斬れる, 90=平らな面)。python3 ha.py [PORT]
import sys,numpy as np
import kachi_h
from playwright.sync_api import sync_playwright as P
pt=sys.argv[1] if len(sys.argv)>1 else '8123'
with P() as p:
    if pt!='8123':
        import kachi_h30 as K
    else:K=kachi_h
    b,g=K.open_(p)
    print(g.evaluate('''()=>{const w=RG.n.weaponR,o=[];w.updateWorldMatrix(true,true);const inv=new TH.Matrix4().copy(w.matrixWorld).invert();w.traverse(m=>{if(!m.isMesh||m.userData.line)return;const q=m.geometry.attributes.position,v=new TH.Vector3();let L=[1e9,1e9,1e9],H=[-1e9,-1e9,-1e9];const M=new TH.Matrix4().multiplyMatrices(inv,m.matrixWorld);for(let i=0;i<q.count;i++){v.fromBufferAttribute(q,i).applyMatrix4(M);if(v.z<.35||v.z>.7)continue;const a=v.toArray();for(let k=0;k<3;k++){L[k]=Math.min(L[k],a[k]);H[k]=Math.max(H[k],a[k])}}o.push([m.name,L.map(x=>+x.toFixed(3)),H.map(x=>+x.toFixed(3))])});return JSON.stringify([o,RG.k.roll?RG.k.roll.name:0,RG.k.roll===w])}'''))
    r=np.array(g.evaluate('''()=>{globalThis.KANSEI=0;const R=RG,G=R.k.root.parent,V=TH.Vector3,inv=new TH.Matrix4(),out=[];PO({...R.set.idle});R.pose('win',7);const S=R.k.roll||R.n.weaponR;for(let i=0;i<=171;i++){if(i)R.update(1/60,{speed:0,ground:true});G.updateMatrixWorld(true);inv.copy(G.matrixWorld).invert();const f=(x,y,z)=>S.localToWorld(new V(x,y,z)).applyMatrix4(inv);const a=f(0,0,0),t=f(0,0,.7),x=f(1,0,0).sub(a).normalize(),y=f(0,1,0).sub(a).normalize();out.push([i/60,...t.toArray(),...a.toArray(),...x.toArray(),...y.toArray()])}return out}'''));b.close()
v=np.gradient(r[:,1:4],1/60,axis=0);d=r[:,1:4]-r[:,4:7];d/=np.linalg.norm(d,axis=1,keepdims=True);vp=v-(v*d).sum(1,keepdims=True)*d;sp=np.linalg.norm(vp,axis=1);u=vp/np.maximum(sp,1e-6)[:,None];ax=np.degrees(np.arccos(np.abs((u*r[:,7:10]).sum(1)).clip(0,1)));ay=np.degrees(np.arccos(np.abs((u*r[:,10:13]).sum(1)).clip(0,1)))
for i in range(len(r)):
    if sp[i]>4:print('%.2f秒 速さ%4.1f m/s  刃のずれ%3.0f度'%(r[i,0],sp[i],ay[i]))
