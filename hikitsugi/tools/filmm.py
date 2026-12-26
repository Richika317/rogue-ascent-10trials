# 主人公の動きを撮る
import sys,json,os,shutil
from playwright.sync_api import sync_playwright as P
part,tot=int(sys.argv[1]),int(sys.argv[2]); only=sys.argv[3:] ; FPS=30; D='/home/claude/film/m'; os.makedirs(D,exist_ok=True)
# n 名前, a カメラの角度(向きに対して), d 距離, h 高さ, s 秒, r 再生の速さ, k 押すもの[(ゲーム内の秒,操作)], run 走る
L=[dict(n='ダッシュ',t='横から',a=90,s=2.4,r=1,run=1),dict(n='ダッシュ',t='横から　スロー',a=90,s=3.6,r=.22,run=1,d=3.6),dict(n='ダッシュ',t='ななめ前から',a=28,s=2.2,r=1,run=1),dict(n='ダッシュ',t='後ろから',a=180,s=2,r=1,run=1,h=1.9),
 dict(n='一段目　袈裟斬り',t='',a=40,s=1.1,r=1,k=[[.15,0]]),dict(n='一段目　袈裟斬り',t='スロー',a=40,s=3.6,r=.18,k=[[.02,0]]),
 dict(n='二段目　斬り上げ',t='',a=30,s=1.1,r=1,k=[[.15,1]]),dict(n='二段目　斬り上げ',t='スロー',a=30,s=3.4,r=.18,k=[[.02,1]]),
 dict(n='三段目　横薙ぎ',t='',a=30,s=1.1,r=1,k=[[.15,2]]),dict(n='三段目　横薙ぎ',t='スロー',a=30,s=3.6,r=.18,k=[[.02,2]]),
 dict(n='四段目　両手斬り',t='',a=60,s=1.5,r=1,k=[[.15,3]],d=5.2),dict(n='四段目　両手斬り',t='スロー',a=60,s=4.6,r=.2,k=[[.02,3]],d=5.2),
 dict(n='四段の連撃',t='ななめ前から',a=40,s=3,r=1,c=1,d=5.2),dict(n='四段の連撃',t='横から',a=90,s=3,r=1,c=1,d=5.2),dict(n='前転回避',t='横から',a=90,s=1.5,r=1,dg=1,d=5),dict(n='勝利ポーズ',t='剣を払ってから構える',a=194,s=4.4,r=1,win=1,d=4.2)]
BK=[dict(n='アストラル　二段目',t='後ろから　スロー',a=150,s=3.4,r=.18,k=[[.02,1]]),dict(n='アストラル　三段目',t='後ろから　スロー',a=150,s=3.4,r=.18,k=[[.02,2]]),dict(n='アストラル　四段の連撃',t='後ろから',a=150,s=3,r=1,c=1,d=5.2)]
L+=[None]*24+BK
CH=os.environ.get('CH','astral')
if CH=='elfin': L=[None]*16+[dict(n='エルフィン　ダッシュ',t=t,a=a,s=s_,r=r,run=1,**k) for t,a,s_,r,k in (('横から',90,2.6,1,{}),('横から　スロー',90,4,.22,dict(d=3.6)),('ななめ前から',28,2.6,1,{}),('ななめ前から　スロー',28,4,.22,dict(d=3.6)),('後ろから',180,2,1,dict(h=1.9)))]+[dict(n='エルフィン　'+n,t=t,a=a,s=s_,r=r,k=[[.12 if r==1 else .02,q]],d=4.8) for q,n,a,sl in ((0,'一段目　すくい上げ',35,3.0),(1,'二段目　回転なぎ払い',35,3.6),(2,'三段目　突き',70,3.0),(3,'四段目　石突き',60,4.4)) for t,s_,r in (('',1.1 if q<3 else 1.5,1),('スロー',sl,.18))]+[dict(n='エルフィン　四段の連撃',t='ボスに当てた時',a=150,s=3.2,r=1,c=1,d=6.4,h=2.2,bz=7),dict(n='フロストバインド',t='',a=140,s=3,r=1,sk='skA',d=6.4,h=2.2,bz=7),dict(n='ブレイブフレア',t='',a=150,s=5.5,r=1,sk='form',d=7.5,h=2.8,bz=7)]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=1280,height=720)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+CH+"',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}#cap{position:fixed;left:40px;bottom:32px;z-index:99;color:#fff;font:700 40px "Noto Serif CJK JP",serif;text-shadow:0 2px 8px #000,0 0 3px #000}#cap small{display:block;font:700 22px "Noto Sans CJK JP",sans-serif;color:#ffe2a0;margin-top:2px}')
    for i,m in enumerate(L):
        if not m: continue
        if i%tot!=part or only and str(i) not in only: continue
        out=f'{D}/{i:02d}'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
        g.evaluate('''async m=>{const t=__t;t.hold(true);window.__cv=null;await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);
          const key=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,bubbles:true}));window.KEY=key;for(const c of ['KeyW','KeyA','KeyS','KeyD'])key(c,0);
          window.far=()=>{const b=t.b;b.wait=99;b.gen=null;b.hp=Math.max(b.hp,m.win?1:b.max);b.pos.set(0,0,m.win?window.PZ-2.4:m.bz?window.PZ-m.bz:-60);b.g.visible=!!m.bz;t.p.inv=9};
          const p=t.p;window.PZ=m.run?15:4;for(let k=0;k<90;k++){p.pos.set(0,0,PZ);p.v.set(0,0,0);far();t.step(1/60);t.cam(1)}p.yaw=Math.PI;if(m.win)t.b.hp=1;
          if(m.run){key('KeyW',1);p.pos.z=17;for(let k=0;k<24;k++){far();t.step(1/60);t.cam(1)}}
          let cap=document.getElementById('cap');if(!cap){cap=document.createElement('div');cap.id='cap';document.body.append(cap)}cap.innerHTML=m.n+(m.t?'<small>'+m.t+'</small>':'');
          const a=Math.PI+m.a/57.3,D=m.d||4.4,H=m.h||1.35,c={x:p.pos.x,z:p.pos.z};window.__cv=(cam,p)=>{const k=m.run?1:.14;c.x+=(p.pos.x-c.x)*k;c.z+=(p.pos.z-c.z)*k;cam.position.set(c.x+Math.sin(a)*D,H,c.z+Math.cos(a)*D);cam.fov=38;cam.updateProjectionMatrix();cam.lookAt(c.x,.92,c.z);return true};
          window.SL=[];window.FT=0;window.GT=0;window.__sl=(n,v,r)=>SL.push([FT,n,v,r]);window.M=m;window.DN={}}''',m)
        N=int(m['s']*FPS)
        for f in range(N):
            g.evaluate('''()=>{const t=__t,m=M,p=t.p,n=m.r<.5?1:2,dt=m.r/30/n;for(let q=0;q<n;q++){GT+=dt;far();
              if(m.k)for(const [s,ci] of m.k)if(GT>=s&&!DN[s]){DN[s]=1;p.ci=ci;p.cw=.5;t.press('atk')}
              if(m.c&&GT>.2&&GT<1.55){t.press('atk')} if((m.dg||m.win||m.sk)&&GT>.25&&!DN.x){DN.x=1;if(m.sk==='form')p.gauge=100;t.press(m.sk||(m.dg?'dodge':'atk'))}
              t.step(dt);t.cam(1)}FT+=1/30;t.draw()}'''); g.screenshot(path=f'{out}/{f:04d}.jpg',type='jpeg',quality=92)
        sl=[e for e in g.evaluate('SL')]; sl=[[e[0],e[1],e[2],e[3]*(.45 if m['r']<.5 else 1)] for e in sl]
        json.dump(dict(sl=sl,n=N),open(f'{out}/a.json','w')); print(i,m['n'],N,flush=True)
