# 前の勝ちの動き(公開版)の 全部の関節の角度を 1/60秒ごとに取り出す → kachi_moto.json
from kachi_h30 import open_
from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b,g=open_(p)
    r=g.evaluate('''()=>{globalThis.KANSEI=0;const R=RG,G=R.k.root.parent,V=TH.Vector3,inv=new TH.Matrix4(),out=[];PO({...R.set.idle});R.pose('win',7);const N=['hips','chest','up','head','armL','foreL','handL','armR','foreR','handR','legR','shinR','legL','shinL'];for(let i=0;i<=138;i++){if(i)R.update(1/60,{speed:0,ground:true});G.updateMatrixWorld(true);inv.copy(G.matrixWorld).invert();const w=n=>R.n[n].getWorldPosition(new V()).applyMatrix4(inv).toArray();const o={t:i/60,F:R.fl*57.29578,R:R.rs*57.29578,G:R.gs};for(const n of N)o[n]=[...R.j[n].c];o.p={};for(const n of ['footL','footR','legL','legR','handR','armR'])o.p[n]=w(n);out.push(o)}return out}''');b.close()
json.dump(r,open('kachi_moto.json','w'));q=r[0];print(q['p']);print(r[24]['p']);print(r[36]['p']);print(r[-1]['p']);print({k:[round(v) for v in r[36][k]] for k in('hips','chest','up','head','armL','foreL','legR','shinR','legL','shinL')})
