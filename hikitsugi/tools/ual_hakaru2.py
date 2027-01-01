# 今のアストラルの連続攻撃を 手本と同じ測り方で
import re,numpy as np
from playwright.sync_api import sync_playwright as P
s=open('/home/claude/ual_kurabe.py').read();SETUP=s[s.index("SETUP='''")+9:s.index("'''\nwith P()")]
src=open('/home/claude/kata_dump.py').read();exec(re.search(r'^N=.*$',src,re.M).group(0));exec(src[src.index("W={'立ち'"):src.index("if len(sys.argv)>4")])
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=300,height=300));g.add_init_script("globalThis.HITO=1;globalThis.ME=1;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.evaluate(SETUP)
    g.evaluate("()=>{const p=__t.p;AP=null;window.BZ=60;window.SAFE=1;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}");R=[];ev=W['連続攻撃'][2]
    for t in range(150):
        if t in ev:g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+ev[t]+"}")
        R.append(g.evaluate("()=>{G();const n=__t.p.rig.k.nodes,V=__t.p.pos,w=k=>n[k].getWorldPosition(V.clone()).toArray(),T=V.clone().set(0,0,1);return{nm:__t.p.rig.name,tip:n.weaponR.localToWorld(T).toArray(),h:w('hips'),ll:w('legL'),lr:w('legR'),al:w('armL'),ar:w('armR')}}"))
    b.close()
A=lambda k:np.array([r[k] for r in R]);yaw=lambda a,b:np.degrees(np.unwrap(np.arctan2((A(a)-A(b))[:,0],(A(a)-A(b))[:,2])))
tip,hip,hy,sy=A('tip'),A('h'),yaw('ll','lr'),yaw('al','ar');v=np.linalg.norm(np.gradient(tip,1/60,axis=0),axis=1);hv,sv=abs(np.gradient(hy)),abs(np.gradient(sy));print('腰の高さ %.2f〜%.2f'%(hip[:,1].min(),hip[:,1].max()))
for i in range(2,148):
    if v[i]==v[max(0,i-9):i+10].max() and v[i]>v.max()*.4:
        s=slice(max(0,i-14),i+6);print(R[i]['nm'],'%.2f秒 剣先 %.1f | 腰 %+.0f 肩 %+.0fコマ | 腰 %.0f度 肩 %.0f度 | 進み %.2f'%(i/60,v[i],np.argmax(hv[s])+s.start-i,np.argmax(sv[s])+s.start-i,np.ptp(hy[s]),np.ptp(sy[s]),np.linalg.norm((hip[min(i+5,149)]-hip[s.start])[[0,2]])))
