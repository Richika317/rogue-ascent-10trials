# 宿命(F)を全部: 長さ・ダメージ・横のずれ・着地: python3 ftest.py ポート キャラ 層...
import sys
from playwright.sync_api import sync_playwright as P
port,ch=sys.argv[1],sys.argv[2]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for lv in map(int,sys.argv[3:]):
        g=b.new_page(viewport=dict(width=320,height=200)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and 'ERR_' not in m.text and print('CON',m.text[:200])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto(f'http://localhost:{port}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        for r in g.evaluate("""async lv=>{const t=__t;t.hold(true);await t.begin(lv);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const b=t.b,p=t.p,R=[];const Q=n=>{for(let k=0;k<n;k++){b.axw=99;b.ax=[];if(p.st!=='sp'){b.gen=null;b.wait=99}t.step(1/60)}};
          for(const h of [0,6])for(const k of ['swing','air','rush','shot','breath','ult']){b.broken=0;b.stun=0;b.dr=null;b.hp=b.max;b.post=b.pmax=1e6;p.st='move';p.air=false;p.v.set(0,0,0);p.pos.set(2,0,9);p.inv=9;for(let i=0;i<60;i++){b.pos.set(0,h,0);Q(1)}b.pos.set(0,h,0);b.fateT=1;b.fateK=k;const c0=t.s.cnt.dmg;t.press('fate');Q(1);const ok=p.st==='sp',x0=p.pos.x,z0=p.pos.z;let n=0,d=0,my=0,left=0;while(p.st==='sp'&&n<600){Q(1);n++;d=Math.max(d,Math.hypot(p.pos.x-x0,p.pos.z-z0));my=Math.max(my,p.pos.y);left=b.stun}Q(40);R.push([k,'敵の高さ',h,ok?'':'出ない','秒',+(n/60).toFixed(2),'ダメージ',t.s.cnt.dmg-c0,'横',+d.toFixed(1),'最高',+my.toFixed(1),'着地',+p.pos.y.toFixed(2),'残りスタン',+left.toFixed(1)].join(' '))}return R}""",lv): print(lv,r)
        g.close()
