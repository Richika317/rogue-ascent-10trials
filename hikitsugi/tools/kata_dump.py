# ゲームの全部の動きの 関節を 1コマずつ書き出す: python3 kata_dump.py 出力.json キャラ [PORT] [技,…]   → node kansetsu.mjs 出力.json で 人の範囲とくらべる(MANABI 45章)
from playwright.sync_api import sync_playwright as P
import sys,json,os
OUT,CH=sys.argv[1:3];PORT=sys.argv[3] if len(sys.argv)>3 else '8123'
B=['hips','chest','up','head','armR','foreR','handR','palmR','fgR11','fgR41','armL','foreL','handL','palmL','fgL11','fgL41','weaponR','legR','shinR','footR','legL','shinL','footL']
N="window.BZ=0;p.pos.set(0,0,-7);p.cdA=p.cdB=0;p.mp=100;"
# 技: (始め, コマ数, {コマ:する事})
W={'立ち':("window.BZ=60",90,{}),
 '走る→止まる':("window.BZ=60",150,{0:"key('w',1)",80:"key('w',0)"}),
 '走る→切り返し':("window.BZ=60",130,{0:"key('w',1)",60:"key('w',0);key('s',1)",105:"key('s',0)"}),
 'ジャンプ':("window.BZ=60",80,{0:"press('jump')",18:"press('jump')"}),
 'よける':("window.BZ=60",70,{0:"press('dodge')"}),
 '走ってよける':("window.BZ=60",110,{0:"key('w',1)",40:"press('dodge')",80:"key('w',0)"}),
 'ガード':("window.BZ=60",80,{0:"key('k',1)",50:"key('k',0)"}),
 '連続攻撃':("window.BZ=60",150,{0:"press('atk')",14:"press('atk')",40:"press('atk')",62:"press('atk')"}),
 '反撃':(N+"p.ctr=1.2",80,{0:"press('atk')"}),
 'スキルA':(N,130,{0:"press('skA')"}),'スキルB':(N,130,{0:"press('skB')"}),
 '大技':(N+"p.gauge=100;p.formT=0",330,{0:"press('form')"}),
 '空中攻撃':("window.BZ=60",100,{0:"press('jump')",12:"press('atk')",24:"press('atk')",46:"press('atk')"}),
 'やられ前':(N,60,{0:"HU(4,8)"}),'やられ後ろ':(N,60,{0:"HU(-4,8)"}),'吹き飛び→起きる':(N,200,{0:"HU(4,60)"}),
 '癒し':(N+"p.hp=30",130,{0:"press('heal')"}),'勝ち':(N,260,{0:"t.win()"})}
if len(sys.argv)>4: W={k:v for k,v in W.items() if k in sys.argv[4].split(',')}
R={}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script(os.environ.get("FLAGS","")+"localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    rest=g.evaluate('''async(B)=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
    window.key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));
    window.HU=(z,n)=>{const p=t.p;p.inv=0;p.koT=n>20?0:9;p.sh=0;window.SAFE=0;t.hurt(n,{x:0,z:p.pos.z+z})};
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,window.BZ??60);if(window.SAFE)t.p.inv=9;t.p.hp=Math.max(30,t.p.hp);t.step(1/60)};
    window.SM=(n,ev)=>{const p=t.p,V=p.pos.constructor,R=p.rig,Q=R.n.hips.quaternion.constructor,o=[];for(let i=0;i<n;i++){if(ev[i]){const press=t.press;eval(ev[i])}G();R.k.root.parent.updateMatrixWorld(true);const f=x=>x.map(v=>+v.toFixed(5));o.push([R.name,p.st,p.yaw,B.map(n=>f(R.n[n].getWorldPosition(new V()).toArray())),B.map(n=>f(R.n[n].getWorldQuaternion(new Q()).toArray())),+p.pos.y.toFixed(3),R.clip?+R.clip.t.toFixed(4):-1,R._tk?+(R._tk.ph*57.29578).toFixed(1):0])}return o};window.B=B;
    const q=t.p.rig.k.q;return B.map(n=>q[n]?q[n].q.toArray():[0,0,0,1])}''',B)
    for w,(s,n,ev) in W.items():
        g.evaluate("()=>{const t=__t,p=t.p;for(const k of 'wasdk')key(k,0);window.BZ=60;window.SAFE=1;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}")
        g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+s+"}");R[w]=g.evaluate('([n,ev])=>SM(n,ev)',[n,{str(k):v for k,v in ev.items()}]);print(w,'>'.join(dict.fromkeys(f[0] for f in R[w])),flush=True)
    if os.environ.get('HIL'):print('\n'.join(map(str,g.evaluate('()=>globalThis.HIL||[]'))))
    b.close()
json.dump(dict(B=B,rest=rest,D=R),open(OUT,'w'))
