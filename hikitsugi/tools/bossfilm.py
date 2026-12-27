# ボスの動きを近くで撮る: python3 bossfilm.py ボス番号 部 角度 距離 '[[秒,"ポーズ"|速さ]...]' 総秒
import sys,json,os,shutil
from playwright.sync_api import sync_playwright as P
bi,part,ang,dist,ev,sec=int(sys.argv[1]),sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),json.loads(sys.argv[5]),float(sys.argv[6]); out=f'/home/claude/film/boss{bi}/{part}'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=1120,height=630)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}#cap{position:fixed;left:36px;bottom:28px;z-index:99;color:#fff;font:700 34px "Noto Serif CJK JP",serif;text-shadow:0 2px 8px #000,0 0 3px #000}')
    g.evaluate('''async([i,a,D,FM])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.BZ=0;window.SP=0;if(FM)t.form(FM);const cap=document.createElement('div');cap.id='cap';document.body.append(cap);window.__cv=(cam,p)=>{const b=t.b,x=a/57.3;cam.position.set(b.pos.x+Math.sin(x)*D,3.1,b.pos.z+Math.cos(x)*D);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(b.pos.x,b.h*.46,b.pos.z);return true};
      window.F0=()=>{const b=t.b;b.axw=99;b.ax=[];b.wait=99;b.gen=null;b.hp=b.max;b.yaw=0;b.pos.x=0;t.p.pos.set(0,0,16);t.p.inv=9;t.p.v.set(0,0,0)};for(let k=0;k<60;k++){F0();b_=t.b;b_.pos.set(0,0,-3);t.step(1/60)}window.SL=[];window.FT=0;{const r=t.b.rig,u=r.update.bind(r);r.update=(d,o)=>u(d,{...o,speed:SP})}for(let k=0;k<70;k++){F0();t.b.pos.z=-3;t.step(1/60)}SL.length=0;window.__sl=(n,v,r)=>SL.push([FT,n,v,r])}''',[bi,ang,dist,1 if ev and isinstance(ev[0][1],str) and 'form(1)' in ev[0][1] else 2 if ev and isinstance(ev[0][1],str) and 'form(2)' in ev[0][1] else 0]); N=int(sec*30); i=0
    for f in range(N):
        while i<len(ev) and ev[i][0]<=f/30+1e-6:
            e=ev[i]; i+=1
            if isinstance(e[1],(int,float)): g.evaluate('v=>{window.SP=v}',e[1])
            elif e[1][0]=='@': g.evaluate('()=>{const b=__t.b,A=b.A;'+e[1][1:]+'}')   # 光や玉を出す命令
            else: g.evaluate("n=>{n==='spin'&&(__t.b.rig.set.legs||!__t.b.rig.fc)?(__t.b.rig.spin=__t.b.rig.set.spinV||-820,__t.b.rig.pose('spin',30)):(__t.b.rig.spin=0,__t.b.rig.pose(n,20))}",e[1])
            if len(e)>2: g.evaluate("t=>{document.getElementById('cap').textContent=t}",e[2])
        g.evaluate('''()=>{const t=__t;for(let k=0;k<2;k++){F0();t.b.pos.z=-3;t.step(1/60,0);F0();t.b.pos.z=-3;t.b.g.position.copy(t.b.pos);}t.cam(1);FT+=1/30;t.draw()}'''); g.screenshot(path=f'{out}/{f:04d}.jpg',type='jpeg',quality=90)
    json.dump(dict(sl=[],n=N),open(out+'/a.json','w')); print(part,N)
