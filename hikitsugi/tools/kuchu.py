# 空中のガードと回避の試験: python3 kuchu.py ポート
import sys
from playwright.sync_api import sync_playwright as P
port=sys.argv[1] if len(sys.argv)>1 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=400,height=240)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto(f'http://localhost:{port}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.S=(n,f)=>{for(let k=0;k<n;k++){const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,-14);t.step(1/60);f&&f()}};window.J=(dbl)=>{t.p.pos.set(0,0,6);t.p.v.set(0,0,0);t.p.st='move';S(40);t.press('jump');S(16);if(dbl){t.press('jump');S(8)}}}''')
        def ok(n,js): r=g.evaluate('()=>{const t=__t,p=t.p;'+js+'}'); print(('○ ' if r[0] else '× ')+ch+' '+n,r[1:])
        ok('空中でガードが出る','J();t.press("guard");S(3);return [p.st==="guard"&&p.air&&p.rig.name==="guardA",p.rig.name,+p.pos.y.toFixed(2)]')
        ok('空中ガードの間に受け止める','S(60);J(1);t.press("jump");S(10);p.pos.y=7;t.press("guard");S(14);p.inv=0;const h=p.hp;const y=p.pos.y,r=t.hurt?0:0;const x=t.hurt(20);return [p.hp>h-5,"減ったHP",+(h-p.hp).toFixed(1),"高さ",+y.toFixed(2),x]')
        g.evaluate('S(60);J(1)'); g.keyboard.down('KeyK'); ok('ガードを押したまま着地 → 切れずに地上のガードへ','S(4);const a=p.st;let n=0,cut=0;while(p.air&&n<200){S(1);n++}for(let k=0;k<40;k++){if(p.st!=="guard")cut++;S(1)}return [a==="guard"&&!cut&&p.st==="guard"&&p.rig.name==="guard",a,"切れたコマ",cut,p.rig.name]'); g.keyboard.up('KeyK')
        ok('ボタンを離すと ガードをやめる','S(6);return [p.st==="move",p.st]')
        ok('急に速さが変わらず 加速して落ちる','S(60);J(1);const y=p.pos.y,u=p.v.y;t.press("guard");let a=Math.min(u,4),m=0,n=0;while(p.air&&n<90){S(1);n++;if(p.air){m=Math.max(m,a-p.v.y);a=p.v.y}}return [m<2.6&&a<-14&&n<27,"高さ",+y.toFixed(2),"1コマの変化",+m.toFixed(2),"最後の速さ",+a.toFixed(1),"着地まで",+(n/60).toFixed(2)]')
        ok('のぼっている途中でも すぐ落ちはじめる','S(60);t.press("jump");S(5);const u=p.v.y;t.press("guard");S(4);return [u>5&&p.v.y<0,+u.toFixed(1),+p.v.y.toFixed(1)]')
        ok('短く押しても, 着地してすぐの攻撃を受け止める','S(60);J(1);t.press("guard");while(p.air)S(1);p.inv=0;const c=t.s.cnt.jg,h=p.hp,x=p.st;t.hurt(20);return [x==="guard"&&h-p.hp<5,x,"20の攻撃で減ったHP",+(h-p.hp).toFixed(1)]')
        ok('何も押さなければ ガードは自分で終わる','S(60);J(1);t.press("guard");while(p.air)S(1);S(20);return [p.st==="move",p.st]')
        R='const h=()=>p.rig.k.root.rotation;let m=0;const f=()=>{m=Math.max(m,Math.abs(h().x),Math.abs(h().y),Math.abs(h().z))};'
        ok('ジャンプ・2段ジャンプで 回らない','S(60);'+R+'t.press("jump");S(16,f);t.press("jump");S(1,f);const n=p.rig.name,j=p.jumps;S(30,f);return [m<.01&&n==="jump2"&&j===2,"回った角度",m,n]')
        ok('ジャンプキャンセルで 回らない','S(60);J(1);t.press("dodge");S(10);'+R+'t.press("jump");S(1,f);const v=p.v.y;S(30,f);return [m<.01&&v>5,"回った角度",m]')
        ok('着地キャンセル → すぐ攻撃','S(60);J(1);t.press("guard");S(4);const a=p.st;let n=0;while(p.air&&n<200){S(1);n++}const c=p.st;t.press("atk");S(3);return [a==="guard"&&p.st==="atk",a,c,p.st]')
        ok('着地キャンセル → すぐジャンプ','S(60);J(1);t.press("guard");S(4);const a=p.st;let n=0;while(p.air&&n<200){S(1);n++}const c=p.st;t.press("jump");S(3);return [a==="guard"&&p.air&&p.v.y>5,p.st,+p.v.y.toFixed(1)]')
        ok('着地キャンセル → すぐ回避','S(60);J(1);t.press("guard");S(4);const a=p.st;let n=0;while(p.air&&n<200){S(1);n++}const c=p.st;t.press("dodge");S(2);return [a==="guard"&&p.st==="dodge",p.st]')
        g.evaluate('S(60);J(1);__t.press("guard");S(4);while(__t.p.air)S(1)'); g.keyboard.down('KeyW'); ok('着地キャンセル → すぐ走れる','S(14);return [p.st==="move"&&Math.hypot(p.v.x,p.v.z)>5,p.st,+Math.hypot(p.v.x,p.v.z).toFixed(1)]'); g.keyboard.up('KeyW')
        ok('空中ジャストガード → 着地 → 反撃が出る','S(60);J(1);p.pos.z=0;p.inv=0;t.press("guard");S(3);p.inv=0;const k=t.s.cnt.jg;t.hurt(20);const q=t.s.cnt.jg-k;while(p.air)S(1);const x=p.ctr;t.press("atk");S(2);return [q===1&&x>0&&p.st==="ctr",q,x,p.st]')
        ok('地上のガードは 前のまま','S(90);t.press("guard");S(5);const a=p.st;S(8);const c=p.st;S(12);return [a==="guard"&&c==="guard"&&p.st==="move",a,c,p.st]')
        g.evaluate('J()'); g.keyboard.down('KeyK'); ok('ガードを押したままジャンプ → ふわっと戻る','S(3);const a=p.st;t.press("jump");S(8);const v=p.v.y,b=p.st;let n=0;while(p.air&&n<200){S(1);n++}return [a==="guard"&&b==="move"&&v>0&&n>25,a,b,"上向きの速さ",+v.toFixed(1),"着地まで",+(n/60).toFixed(2)]'); g.keyboard.up('KeyK')
        ok('ダッシュのあとは速く落ちる','S(60);J(1);t.press("dodge");S(20);let m=0;while(p.air){S(1);m=Math.min(m,p.v.y)}return [m<-10,"落ちる速さ",+m.toFixed(1)]')
        ok('2段ジャンプのあとでも, ジャンプでふわっと','S(60);J(1);t.press("dodge");S(12);t.press("jump");S(8);return [p.air&&p.v.y>-3&&!p.ff,+p.v.y.toFixed(1)]')
        ok('ふつうのジャンプは前と同じ高さ','S(60);p.st="move";t.press("jump");let h=0;for(let k=0;k<70;k++){S(1);h=Math.max(h,p.pos.y)}return [Math.abs(h-2.03)<.05,+h.toFixed(2)]')
        g.keyboard.down('KeyW')
        D='const X=[p.pos.x,p.pos.z],d=()=>Math.hypot(p.pos.x-X[0],p.pos.z-X[1]);'
        ok('ジャンプ → ガードは 横の勢いが すっと消えて落ちる','S(60);J(1);const v0=Math.hypot(p.v.x,p.v.z);t.press("guard");S(1);'+D+'let v=0;while(p.air){v=Math.hypot(p.v.x,p.v.z);S(1)}return [v0>4&&d()<1&&v<1.5,"前の速さ",+v0.toFixed(1),"着地前の速さ",+v.toFixed(1),"進んだ",+d().toFixed(2)]')
        g.keyboard.up('KeyW')
        ok('ダッシュ → ガードは 勢いを残す','S(60);J(1);t.press("dodge");S(12);t.press("guard");S(2);'+D+'const st=p.st;while(p.air)S(1);return [st==="guard"&&d()>1.5,"進んだ",+d().toFixed(2)]')
        ok('ダッシュ → ジャンプは 勢いを残す','S(60);J(1);t.press("dodge");S(10);t.press("jump");S(2);'+D+'const vy=p.v.y,v=Math.hypot(p.v.x,p.v.z);while(p.air)S(1);return [vy>5&&d()>5,"速さ",+v.toFixed(1),"進んだ",+d().toFixed(2)]')
        ok('着地したら 次のジャンプは ふつう','S(60);J();t.press("jump");S(5);return [!p.kan&&Math.hypot(p.v.x,p.v.z)<1]')
        ok('空中でジャストガード','J();p.inv=0;t.press("guard");S(3);p.inv=0;const c=t.s.cnt.jg;t.hurt(20);return [t.s.cnt.jg===c+1,p.rig.name]')
        ok('空中ダッシュ','J();const y=p.pos.y,z=p.pos.x,z2=p.pos.z;t.press("dodge");S(2);const n=p.rig.name;S(14);const d=Math.hypot(p.pos.x-z,p.pos.z-z2);return [n==="adash"&&Math.abs(p.pos.y-y)<.5,"進んだ",+d.toFixed(2),"高さの差",+(p.pos.y-y).toFixed(2)]')
        ok('空中ダッシュの無敵とジャスト回避','J();S(5);p.inv=0;t.press("dodge");S(2);const h=p.hp,c=t.s.cnt.jd;t.hurt(20);return [p.hp===h&&t.s.cnt.jd===c+1]')
        ok('1回のジャンプで2回まで, 着地で戻る','J(1);let n=0;const s=()=>{t.press("dodge");let was=p.adn||0;S(13);if(p.adn>was)n++};s();s();s();const m=n;let k=0;while(p.air&&k++<300)S(1);S(5);return [m===2&&p.adn===0,m,p.adn]')
        ok('地上の回避は前転のまま','p.st="move";S(60);t.press("dodge");S(3);return [p.rig.name==="roll"&&!p.ad,p.rig.name]')
        ok('ダッシュのあと攻撃につながる','S(60);J(1);t.press("dodge");S(10);t.press("atk");S(6);return [p.st==="atk",p.st]')
