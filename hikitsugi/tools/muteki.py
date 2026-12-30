# 敵の大技の間: 敵は無敵 / 必殺はむだにならない / 必殺中は大技を始めない: python3 muteki.py [ポート]
import sys
from playwright.sync_api import sync_playwright as P
PT=sys.argv[1] if len(sys.argv)>1 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=640,height=360));E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))");g.goto(f'http://localhost:{PT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    r=g.evaluate("""async()=>{const t=__t,R={};t.hold(true);for(const lv of [0,1,2,3,5]){await t.begin(lv);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const b=t.b,p=t.p,ok=()=>{p.inv=9;p.hp=p.max};
      const hit=n=>{let d=0;for(let i=0;i<n&&t.s.mode==='fight';i++){ok();b.ax=[];b.axw=99;const l=Math.hypot(p.pos.x-b.pos.x,p.pos.z-b.pos.z);if(l>b.radius+2&&!b.out){p.pos.x=b.pos.x;p.pos.z=b.pos.z+b.radius+1.4}if(i%14===0)t.press('atk');t.step(1/60)}};
      b.gen=null;b.wait=99;let h=b.hp;hit(60);const a=h-b.hp;b.gen=null;b.ultK=0;b.nextUlt=true;b.wait=0;for(let i=0;i<4;i++){ok();t.step(1/60)}const u=b.inU;h=b.hp;const po=b.post;hit(90);p.gauge=100;t.press('form');for(let i=0;i<10;i++){ok();t.step(1/60)}const c=b.inU?h-b.hp:-1,g2=p.gauge;
      let n=0;while(b.inU&&n++<4000){ok();t.step(1/60)}for(let i=0;i<30;i++){ok();b.gen=null;b.wait=99;t.step(1/60)}
      b.broken=0;b.stun=0;p.gauge=100;p.formT=0;p.pos.set(b.pos.x,0,b.pos.z+b.radius+4);t.press('form');for(let i=0;i<6;i++){t.step(1/60);t.step(.06);}b.nextUlt=true;b.wait=0;let bad=0,sp=0;for(let i=0;i<200;i++){t.step(1/60);if(p.st==='sp'){sp++;if(b.inU)bad++}}
      R[lv]={普通の攻撃:a,大技に入った:u,大技中のダメージ:c,必殺ゲージ:g2,大技の長さ:(n/60).toFixed(1),必殺コマ:sp,必殺中に大技:bad}}return R}""")
    for k,v in r.items():print('○' if v['普通の攻撃']>0 and v['大技に入った'] and v['大技中のダメージ']==0 and v['必殺ゲージ']==100 and v['必殺中に大技']==0 and v['必殺コマ']>0 else '×',k,v)
    print('エラー',E);b.close()
