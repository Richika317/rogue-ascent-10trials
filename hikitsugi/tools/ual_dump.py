import sys
# 今のアストラルの連続攻撃を 手本と同じ測り方で
import re,numpy as np
from playwright.sync_api import sync_playwright as P
s=open('/home/claude/ual_kurabe.py').read();SETUP=s[s.index("SETUP='''")+9:s.index("'''\nwith P()")]
src=open('/home/claude/kata_dump.py').read();exec(re.search(r'^N=.*$',src,re.M).group(0));exec(src[src.index("W={'立ち'"):src.index("if len(sys.argv)>4")])
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=300,height=300));g.add_init_script("globalThis.HITO=1;globalThis.ME=1;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.evaluate(SETUP)
    JS="""()=>{const o={};const p=__t.p,n=p.rig.k.nodes,V=p.pos;const q=k=>{const e=n[k].matrixWorld.elements;return[0,1,2,4,5,6,8,9,10].map(i=>e[i])};n.hips.updateWorldMatrix(true,true);for(const k of ['hips','chest','up','head','armR','foreR','handR','armL','legR','legL','shinR','shinL'])o[k]=q(k);o.tip=n.weaponR.localToWorld(V.clone().set(0,0,1)).toArray();for(const k of ['hips','footR','footL','head','handL'])o['p_'+k]=n[k].getWorldPosition(V.clone()).toArray();o.nm=p.rig.name;o.ct=p.rig.clip?p.rig.clip.t:-1;o.st=p.st;o.hs=0;return o}"""
    import json;OUT={}
    for w in ('連続攻撃','反撃','空中攻撃','スキルA','スキルB'):
        g.evaluate("()=>{const p=__t.p;AP=null;window.BZ=60;window.SAFE=1;for(const k of 'wasdk')key(k,0);for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}");R=[];n,ev=W[w][1],W[w][2]
        for t in range(n):
            if t in ev:g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+ev[t]+"}")
            g.evaluate("()=>G()");R.append(g.evaluate(JS))
        OUT[w]=R
    for name in ('Sword_Regular_Combo','Sword_Heavy_Combo','Sword_Dash'):
        D=g.evaluate("n=>RF.ual2.A[n].duration",name);R=[]
        g.evaluate("()=>{const p=__t.p;AP=null;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0}")
        for t in range(int(D*60)):
            g.evaluate("([n,t])=>{AP={f:'ual2',n,t};const r=RF.ual2;r.at(n,t);__t.p.pos.z=-16+r.n.root.getWorldPosition(__t.p.pos.clone()).z*SU.ual2.sc;__t.p.v.set(0,0,0);__t.p.yaw=0;G()}",[name,t/60]);r=g.evaluate(JS);r['nm']=name;R.append(r)
        OUT['手本 '+name]=R
    json.dump(OUT,open(sys.argv[1],'w'));b.close()
