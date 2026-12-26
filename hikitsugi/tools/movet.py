# ゲーム内で技を1つずつ出し, エラーと見た目を確かめる: python3 movet.py ボス番号 出力の頭 '[[技番号,"名前",距離,秒,段階]...]' (技番号=moves(A)のならび順, -1=奥義)
import sys,json,time
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
i,out,M=int(sys.argv[1]),sys.argv[2],json.loads(sys.argv[3]); ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',20)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=800,height=450)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and print('CON',m.text[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.LG=[];const r=t.b.rig,f=r.pose.bind(r);r.pose=(n,k)=>{if(!r.set[n]&&!(r.set.alias||{})[n]&&!(n.endsWith('m')&&r.set[n.slice(0,-1)]))LG.push('無い姿勢 '+n);LG.push(n);return f(n,k)}}''',i)
    for n,nm,dist,sec,ph in M:
        t0=time.time(); r=g.evaluate('''([n,D,ph])=>{const t=__t,b=t.b,p=t.p;LG.length=0;b.ph=ph;b.hp=b.max*(ph===1?.9:ph===2?.45:.2);b.pos.set(0,0,-4);b.yaw=0;b.gen=null;b.lp=b.mv=null;p.pos.set(0,0,-4+D);p.hp=p.max=9999;p.mp=0;p.gauge=0;p.st='move';window.HP0=p.hp;b.wait=99;for(let k=0;k<50;k++)t.step(1/60);p.pos.set(0,0,-4+D);b.post=b.pmax;const L=b.def.moves(b.A).filter(Boolean);b.gen=n<0?b.def.ult(b.A):L[n].f();b.wait=0;window.HPB=b.hp;return L.length}''',[n,dist,ph]); F=[]; N=12; bad=0
        for k in range(N):
            q=g.evaluate('''([s])=>{const t=__t;let bad=0;for(let k=0;k<s;k++){t.p.hp=Math.max(t.p.hp,5000);t.step(1/60);if(!isFinite(t.b.pos.x+t.b.pos.y+t.b.hp))bad++}t.cam(20);t.draw();return[bad,!!t.b.gen]}''',[round(sec*60/N)]); bad+=q[0]; g.screenshot(path='/tmp/_m.jpg',type='jpeg',quality=88); im=Image.open('/tmp/_m.jpg').convert('RGB').resize((480,270)); ImageDraw.Draw(im).text((6,4),f'{nm} {(k+1)*sec/N:.1f}s',font=ft,fill='white',stroke_width=2,stroke_fill='black'); F.append(im)
        res=g.evaluate('()=>({pose:[...new Set(LG)].join(" "),errs:__t.err,dmg:Math.round(HP0-__t.p.hp),heal:Math.round(__t.b.hp-HPB),running:!!__t.b.gen,mode:__t.s.mode})')
        c=Image.new('RGB',(480*4,270*3)); [c.paste(f,(480*(k%4),270*(k//4))) for k,f in enumerate(F)]; c.save(f'{out}_{nm}.jpg',quality=88); print(nm,'技の数',r,'NaN',bad,res,round(time.time()-t0),'s',flush=True)
