# 勝ちの動き作り: ゲームの中の骨で 形→手・刃・足の場所 を測る下じき
import json,sys
from playwright.sync_api import sync_playwright as P
JS='''async CH=>{const THREE=await import('three');window.TH=THREE;const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);
 window.RG=t.p.rig;const R=RG,G=R.k.root.parent,V=THREE.Vector3,inv=new THREE.Matrix4();
 window.PO=o=>{R.set._t=o;R._fu=null;R.pose('_t',99);R.gs=o.G||0;R.rs=(o.R||0)*Math.PI/180;R.fl=(o.F||0)*Math.PI/180;R.mo=[...(o.M||[0,0])];for(let i=0;i<(o.F2?4:1);i++)R.update(1/30,{speed:0,ground:true});G.updateMatrixWorld(true);inv.copy(G.matrixWorld).invert()};
 window.GP=n=>R.n[n].getWorldPosition(new V()).applyMatrix4(inv).toArray().map(v=>+v.toFixed(4));
 window.BL=()=>{const a=R.n.weaponR.localToWorld(new V(0,0,0)).applyMatrix4(inv),b=R.n.weaponR.localToWorld(new V(0,0,1)).applyMatrix4(inv),c=R.n.weaponR.localToWorld(new V(1,0,0)).applyMatrix4(inv);return[a.toArray(),b.sub(a).normalize().toArray(),c.sub(a).normalize().toArray()].map(q=>q.map(v=>+v.toFixed(4)))};
 return Object.keys(R.n).join()}'''
def open_(p,ch='astral'):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=200,height=200));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch);g.goto('http://localhost:8130/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);print(g.evaluate(JS,ch)[:700]);return b,g
if __name__=='__main__':
    with P() as p:
        b,g=open_(p)
        for n in('idle','winS'):
            print(n,json.dumps(g.evaluate('n=>{PO({...RG.set[n]});const o={};for(const k of ["hips","chest","up","head","armR","foreR","handR","armL","foreL","handL","legR","legL","shinR","shinL","footR","footL"])o[k]=GP(k);o.blade=BL();o.def=RG.set[n];return o}',n)))
        b.close()
