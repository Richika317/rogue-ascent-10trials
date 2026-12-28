# 空中ガードと空中ダッシュの動画: film/kuchu_キャラ のコマ
import sys,os,shutil,json
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for c,ch in enumerate(('astral','elfin')):
        out=f'/home/claude/film/kuchu/{c}'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out); g=b.new_page(viewport=dict(width=960,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.add_style_tag(content='#hud,#res,#banner{display:none!important}#cap{position:fixed;left:30px;bottom:24px;z-index:99;color:#fff;font:700 30px "Noto Serif CJK JP",serif;text-shadow:0 2px 8px #000,0 0 3px #000}')
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(8);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.form(1);const cap=document.createElement('div');cap.id='cap';document.body.append(cap);window.SL=[];window.FT=0;window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,-9);t.step(1/60)};let cx=0,cy=1.6,cz=5;window.__cv=(cam,p)=>{cx+=(p.pos.x-cx)*.08;cy+=(p.pos.y*.7+1.1-cy)*.1;cz+=(p.pos.z-cz)*.08;cam.position.set(cx+5.2,cy+.7,cz+3.4);cam.fov=40;cam.updateProjectionMatrix();cam.lookAt(cx,cy,cz);return true};t.p.pos.set(0,0,5);for(let k=0;k<60;k++)F();window.__sl=(n,v,r)=>SL.push([FT,n,v,r])}''')
        EV={6:"t.press('jump')",14:"t.press('jump')",22:"t.press('guard');CAP('空中ガード（両手で斜めに）→ ストンと落ちる');t.p.inv=0",25:"HIT()",60:"t.press('jump')",68:"t.press('jump')",78:"t.press('dodge');CAP('空中ダッシュ → ストンと落ちる')",
          112:"t.press('jump')",120:"t.press('jump')",130:"t.press('dodge');CAP('空中ダッシュ → ジャンプで取り消し → ふわっと')",138:"t.press('jump')",185:"CAP('ジャンプのすぐあとに攻撃（飛び上がらない）');t.press('jump')",186:"t.press('atk')",194:"t.press('atk')",202:"t.press('atk')"}; N=240
        g.evaluate("window.CAP=x=>document.getElementById('cap').textContent=x;window.HIT=()=>{__t.p.inv=0;__t.hurt(15)}")
        for f in range(N):
            if 24<=f<=48 and f==24: g.keyboard.down('KeyK')
            if f==48: g.keyboard.up('KeyK')
            if f in EV: g.evaluate('()=>{const t=__t;'+EV[f]+'}')
            g.evaluate('()=>{F();F();FT+=1/30;__t.cam(1);__t.draw()}'); g.screenshot(path=f'{out}/{f:04d}.jpg',type='jpeg',quality=90)
        json.dump(dict(sl=g.evaluate('SL'),n=N),open(out+'/a.json','w'))
