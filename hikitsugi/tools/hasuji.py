# 連続攻撃・反撃・トリプル・大技の 刃すじ: 剣先の速さと 刃のずれ(0=斬れる 90=腹)、人さし指がわ、手首、ひじ、1コマの剣の回り。 python3 hasuji.py PORT 技
import sys,re
from playwright.sync_api import sync_playwright as P
import numpy as np
PORT,w=sys.argv[1:3];JS=eval(re.search(r"^JS=(\{.*\})$",open('zenshin.py').read(),re.M).group(1))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    r=g.evaluate('''async([js,n])=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,press=t.press;const G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,window.BZ??60);t.step(1/60)};window.PR=[];for(let i=0;i<60;i++)G();p.pos.set(0,0,-16);p.yaw=0;for(let i=0;i<10;i++)G();eval(js);const o=[],R=p.rig,V=p.pos.constructor,q=a=>R.n[a].getWorldPosition(new V());for(let f=0;f<n;f++){if(window.PR.includes(f))press('atk');G();R.k.root.parent.updateMatrixWorld(true);const W=R.n.weaponR,s=W.scale.clone();W.scale.set(1,1,1);W.updateMatrixWorld(true);const g0=q('weaponR'),e=(R.k.roll||W),e0=e.getWorldPosition(new V()),tip=W.localToWorld(new V(0,0,.8)),Y=e.localToWorld(new V(0,1,0)).sub(e0).normalize(),d=tip.clone().sub(g0).normalize(),f_=q('handR').sub(q('foreR')).normalize(),u=q('foreR').sub(q('armR')).normalize(),T=q('fgR11').sub(q('fgR41')).normalize();W.scale.copy(s);o.push([R.name,tip.toArray(),Y.toArray(),d.toArray(),f_.angleTo(d)*57.3,180-u.angleTo(f_)*57.3,T.angleTo(d)*57.3])}return o}''',[JS[w][0],JS[w][1]]);b.close()
tip=np.array([x[1] for x in r]);v=np.zeros_like(tip);v[1:-1]=(tip[2:]-tip[:-2])*30;d=np.array([x[3] for x in r]);Y=np.array([x[2] for x in r]);vp=v-(v*d).sum(1,keepdims=True)*d;sp=np.linalg.norm(vp,axis=1)
roll=np.r_[0,np.degrees(np.arccos((Y[1:]*Y[:-1]).sum(1).clip(-1,1)))]
print('コマ 型 剣先m/s 刃のずれ 前腕と刃 ひじ 人さし指がわ 刃の面の回り/コマ')
for i,x in enumerate(r):
    if sp[i]>14 or roll[i]>70: print(i,x[0],'%.0f  %.0f  %.0f  %.0f  %.0f  %.0f'%(sp[i],np.degrees(np.arccos(min(1,abs(vp[i]@Y[i])/max(sp[i],1e-6)))),x[4],x[5],x[6],roll[i]))
