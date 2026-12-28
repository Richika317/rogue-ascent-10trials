# 仲間の画面から見た動画: python3 mfilm.py → film/multi/0/*.jpg
import os,time,shutil
src=open('/home/claude/mfx.py').read(); i=src.index("    # 送った物"); shutil.rmtree('/home/claude/film/multi',ignore_errors=True); os.makedirs('/home/claude/film/multi/0')
src=src[:i]+'''
    V=[(H,Q,'仲間（アストラル）の通常攻撃'),(Q,H,'仲間（エルフィン）の魔法'),(H,Q,'仲間のスペシャル'),(H,Q,'仲間の F：空中の敵をたたき落とす'),(Q,H,'仲間の F（エルフィン）')]; n=0
    for g in G: g.evaluate("()=>{const d=document.createElement('div');d.id='CP';const y=document.createElement('style');y.textContent='.num{animation-duration:4.5s!important}';document.head.append(y);d.style='position:fixed;left:20px;bottom:18px;color:#fff;font:700 22px sans-serif;text-shadow:0 0 6px #000,0 0 3px #000;z-index:99';document.body.append(d);document.querySelector('#hud').style.zIndex=1}")
    for k,(f,t,cap) in enumerate(V):
        H.evaluate("()=>{const b=__t.b;b.stun=0;b.broken=0;b.gen=null;b.lp=null;b.om=null;b.dr=null;b.pos.set(0,0,0);b.wait=99;b.hp=b.max;b.post=b.pmax}")
        f.evaluate("()=>{const p=__t.p;p.st='move';p.cdA=0;p.air=false;p.v.set(0,0,0);p.pos.set(1.6,0,__t.b.radius+1.6)}"); t.evaluate("()=>{const p=__t.p;p.st='move';p.air=false;p.v.set(0,0,0);p.pos.set(-1.5,0,9)}"); go(1.2)
        for g in G: g.evaluate("c=>{CP.textContent=c}",'自分の画面で見た　'+cap)
        if k>=3:
            f.evaluate("()=>{__t.p.pos.set(3,0,7)}")
            for q in range(10): H.evaluate("()=>{const b=__t.b;b.pos.set(0,5,0);b.fateT=2;b.fateK='air'}"); go(.05)
        t.bring_to_front(); t.evaluate("__t.cam(60)")
        for q in range(72 if k<3 else 100):
            if k<2 and q%4==0 and q<50: f.evaluate("__t.press('atk')")
            if k==2 and q==4: f.evaluate("__t.press('skA')")
            if k>=3 and q==4: f.evaluate("__t.press('fate')")
            if k>=3 and q<4: H.evaluate("()=>{const b=__t.b;b.pos.set(0,5,0);b.fateT=2;b.fateK='air'}")
            for g in G: g.evaluate("()=>{for(let i=0;i<2;i++){__t.b.wait=99;__t.b.axw=99;__t.b.ax=[];__t.p.inv=9;__t.step(1/60)}}")
            time.sleep(.035); t.evaluate("()=>{__t.cam(2);__t.draw()}"); t.screenshot(path=f'/home/claude/film/multi/0/{n:04d}.jpg',type='jpeg',quality=90); n+=1
    print(n)
'''
exec(compile(src,'mfilm','exec'))
