# 自動操作で実際に戦っている所を撮る: python3 fightm.py キャラ ボス番号 部 秒 ボスの残り体力(割合)
import sys,json,os,shutil
from playwright.sync_api import sync_playwright as P
ch,bi,part,sec,hp=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); out=f'/home/claude/film/fight_{ch}_{bi}/{part}'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=1280,height=720)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async([i,hp])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.b.hp=t.b.max*hp;t.bot(.92);for(let k=0;k<40;k++){t.step(1/60);t.cam(1)}window.SL=[];window.FT=0;window.__sl=(n,v,r)=>SL.push([FT,n,v,r])}''',[bi,hp])
    N=int(sec*30)
    for f in range(N):
        m=g.evaluate('()=>{const t=__t;t.p.gauge=Math.max(t.p.gauge,FT>3?100:0);t.step(1/60);t.cam(1);t.step(1/60);FT+=1/30;t.draw();return t.s.mode}'); g.screenshot(path=f'{out}/{f:04d}.jpg',type='jpeg',quality=90)
        if m!='fight': N=f+1; break
    json.dump(dict(sl=g.evaluate('SL'),n=N),open(out+'/a.json','w')); print(part,N,g.evaluate('JSON.stringify(__t.s)'))
