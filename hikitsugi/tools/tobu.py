# ジャンプと攻撃を近い時に押した時の いちばん高い所 / 空中ダッシュ・ガードのあと落ちる速さ: python3 tobu.py ポート
import sys
from playwright.sync_api import sync_playwright as P
port=sys.argv[1] if len(sys.argv)>1 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=400,height=240)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto(f'http://localhost:{port}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(ch,g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,S=(n,f)=>{for(let k=0;k<n;k++){const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,-14);t.step(1/60);f&&f(k)}},Z=()=>{p.pos.set(0,0,6);p.v.set(0,0,0);p.air=false;p.jumps=0;p.st='move';p.gauge=0;S(50)};const R={};
         const top=(acts,n=150)=>{Z();let h=0,air=0;S(n,k=>{h=Math.max(h,p.pos.y);if(p.air)air++;for(const [f,a] of acts)if(f===k)t.press(a)});return h.toFixed(2)+'m/'+(air/60).toFixed(2)+'秒'};
         R['ジャンプだけ']=top([[0,'jump']]);R['2段']=top([[0,'jump'],[18,'jump']]);for(const d of [-3,-1,0,1,2,4,8])R['攻撃が'+d+'コマ後']=top([[5,'jump'],[5+d,'atk']]);R['2段+攻撃1コマ後']=top([[0,'jump'],[18,'jump'],[19,'atk']]);R['連打']=top([[5,'jump'],[6,'atk'],[14,'atk'],[24,'atk'],[34,'atk'],[44,'atk']]);
         const land=(a,extra=[])=>{Z();t.press('jump');S(14);t.press('jump');S(14);const y=p.pos.y;t.press(a);let n=0,e=0;S(200,k=>{for(const [f,q] of extra)if(f===k)t.press(q);if(p.air)n++});return y.toFixed(2)+'mから着地まで'+(n/60).toFixed(2)+'秒'};
         R['何もしない']=land('x');R['ダッシュ']=land('dodge');R['ガード']=land('guard');R['ダッシュ→ジャンプ']=land('dodge',[[20,'jump']]);R['ガード→ジャンプ']=land('guard',[[8,'jump']]);return JSON.stringify(R,null,0)}'''))
