import json,os,shutil,sys
from playwright.sync_api import sync_playwright as P
ch=sys.argv[1]
K={'astral':['yon','kagami','honoo','hoshi','toge','fushi'],'elfin':['rai','oi','kudaki','raiu','tomoshi','hinoko']}[ch]
EV={'astral':"({8:()=>t.press('skA'),84:()=>g(),86:()=>H(5),120:()=>t.press('jump'),127:()=>t.press('atk'),165:()=>{t.p.cdB=0;t.press('skB')},196:()=>{t.p.sh=30;H(9)},235:()=>{t.p.sh=0;t.p.hp=1;H(20)}})",
'elfin':"({8:()=>t.press('skA'),70:()=>t.press('skB'),150:()=>t.press('dodge'),151:()=>H(5),185:()=>{t.p.hp=40;t.p.mp=100;t.press('heal')}})"}[ch]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    o=f'/home/claude/film/fuda_{ch}/a'; shutil.rmtree(o,ignore_errors=True); os.makedirs(o); g=b.new_page(viewport=dict(width=1280,height=720)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('async K=>{const t=__t;t.hold(true);await t.begin(4);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);for(const k of K)t.stk()[k]=1;t.p.pos.set(0,0,3.4);t.b.pos.set(0,0,-1);for(let k=0;k<50;k++){t.b.gen=null;t.b.wait=99;t.b.axT=99;t.step(1/60);t.cam(1)}window.SL=[];window.FT=0;window.__sl=(n,v,r)=>SL.push([FT,n,v,r])}',K)
    N=300
    for f in range(N):
        g.evaluate('''([f,ev,ch])=>{const t=__t,H=d=>{t.p.inv=0;t.hurt(d)},g=()=>t.press('guard');t.b.gen=null;t.b.wait=99;t.b.axT=99;t.p.inv=Math.max(t.p.inv,.05);const E=(new Function('t','H','g','return '+ev))(t,H,g);E[f]?.();if((ch==='elfin'?(f>104&&f<145||f>215):(f>44&&f<80||f>255))&&f%4===0)t.press('atk');for(let i=0;i<2;i++){t.step(1/60);t.cam(1)}FT+=1/30;t.draw()}''',[f,EV,ch]); g.screenshot(path=f'{o}/{f:04d}.jpg',type='jpeg',quality=88)
    json.dump(dict(sl=g.evaluate('SL'),n=N),open(o+'/a.json','w'))
