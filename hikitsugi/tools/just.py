# ジャストの受付と回避の長さを実測する: python3 just.py PORT
from playwright.sync_api import sync_playwright as P
import sys,json
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin'):
      for diff in (0,1,2):
        g=b.new_page(viewport=dict(width=200,height=200)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:1,best:[],cards:[],diff:%d,char:'%s',vs:0,vb:0,tut:1}))"%(diff,ch)); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(ch,diff,json.dumps(g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const dt=1/120,o={};
        const pin=()=>{t.b.gen=null;t.b.broken=0;t.b.frz=9;t.b.pos.set(0,0,-15)};const rest=()=>{for(let i=0;i<240;i++){t.b.gen=null;t.b.frz=9;t.b.pos.set(0,0,-15);t.p.pos.set(0,0,12);t.p.v.set(0,0,0);t.p.hp=t.p.max;t.p.inv=0;t.p.ctr=0;t.step(dt)}pin()};
        for(const k of ['guard','dodge']){let last=0,prot=0;for(let n=1;n<=60;n++){rest();t.press(k);let i=0;for(;i<30&&t.p.st!==k;i++){pin();t.step(dt)}while(t.p.st===k&&t.p.t<n*dt-1e-6){pin();t.step(dt)}if(t.p.st!==k){o[k+'終わり']=+(n*dt).toFixed(3);break}const T=t.p.t,j=t.s.cnt.jg+t.s.cnt.jd,h=t.p.hp,r=t.hurt(1);if(r==='jg'||r==='jd')last=T;else if(r==='inv')prot=T}o[k+'ジャスト']=+last.toFixed(3);if(k==='dodge')o['無敵']=+prot.toFixed(3)}return o}'''),ensure_ascii=False)); g.close()
