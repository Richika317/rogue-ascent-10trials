# マルチ: 仲間の数字・光が全部届くか, 空中の敵へのF: python3 mfx.py ポート [層]
import sys,time,json
from playwright.sync_api import sync_playwright as P
port=sys.argv[1] if len(sys.argv)>1 else '8123'; L=int(sys.argv[2]) if len(sys.argv)>2 else 8
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A); c=b.new_context(viewport=dict(width=960,height=540)); c.add_init_script(path='mock.js'); G=[]
    c.add_init_script("if(!localStorage.tounotou1)localStorage.setItem('tounotou1',JSON.stringify({floor:9,top:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    for i in range(2):
        g=c.new_page(); g.on('pageerror',lambda e,i=i:print('ERR',i,str(e)[:300])); g.on('console',lambda m,i=i:m.type in('error','warning') and 'GL Driver' not in m.text and '404' not in m.text and 'ERR_' not in m.text and print('CON',i,m.text[:250])); g.goto(f'http://localhost:{port}/'); g.wait_for_function('window.__ready',timeout=120000); G.append(g)
    H,Q=G
    Q.evaluate("document.querySelector('#chars [data-c=elfin]').click()")
    for g in G: g.evaluate("t_mul.click()"); g.wait_for_function("!m_new.disabled",timeout=20000)
    H.evaluate("m_new.click()"); H.wait_for_function("!room.hidden"); Q.wait_for_function("document.querySelector('#m_list button')",timeout=20000); Q.evaluate("document.querySelector('#m_list button').click()"); Q.wait_for_function("!room.hidden",timeout=20000); time.sleep(1)
    H.evaluate("l=>__t.net.setLb({l})",L); time.sleep(.5)
    for g in G: g.evaluate("__t.hold(true)")
    H.evaluate("rm_go.click()")
    for g in G: g.wait_for_function("__t.s.mode=='intro'",timeout=120000)
    def go(sec,js=None):
        for k in range(int(sec*20)):
            for g in G: g.evaluate("()=>{for(let i=0;i<3;i++){__t.b.wait=99;if(window.FREE!==1){__t.b.axw=99;__t.b.ax=[]}__t.p.inv=Math.max(__t.p.inv,window.NOINV?0:.1);__t.step(1/60)}}")
            time.sleep(.055)
    for k in range(110):
        for g in G: g.evaluate("()=>{for(let i=0;i<3;i++)__t.step(1/60)}")
        time.sleep(.03)
    # 送った物・受け取った物を数える
    for g in G: g.evaluate("""()=>{const n=__t.net,e=n.emit.bind(n),G=n.G,v=G.event.bind(G);window.OUT={};window.IN={};window.ON=[];window.IV=[];const key=(n,a)=>n==='fx'?'fx.'+a[0]:n;
      n.emit=(k,...a)=>{const q=key(k,a);OUT[q]=(OUT[q]||0)+1;if(k==='n')for(let i=0;i<a.length;i+=5)ON.push(a[i]);return e(k,...a)};G.event=(p,h,k,a)=>{const q=key(k,a);IN[q]=(IN[q]||0)+1;if(k==='n')for(let i=0;i<a.length;i+=5)IV.push(a[i]);return v(p,h,k,a)}}""")
    def ck(n,f,t):  # f が t に見えたか
        o,i,on,iv=f.evaluate("[OUT,0,ON,0]")[0],t.evaluate("IN"),f.evaluate("ON"),t.evaluate("IV")
        lost={k:[v,i.get(k,0)] for k,v in o.items() if i.get(k,0)<v}; ok=sorted(on)==sorted(iv)
        print(('○ ' if ok and not lost else '× ')+n,'数字',len(on),'→',len(iv),'合計',sum(on),'光',{k:v for k,v in o.items() if k!='n'},'届かない' if lost else '',lost or '')
        for g in G: g.evaluate("()=>{OUT={};IN={};ON=[];IV=[]}")
    near="()=>{const p=__t.p,b=__t.b;b.gen=null;b.pos.set(0,0,0);p.pos.set(%s,0,b.radius+1.4);p.v.set(0,0,0);p.yaw=Math.PI;__t.net.d}"
    who=[('部屋主アストラル',H,Q,-1),('仲間エルフィン',Q,H,1)]
    for n,f,t,x in who:
        f.evaluate(near%x); go(.4)
        for g in G: g.evaluate("()=>{OUT={};IN={};ON=[];IV=[]}")
        for k in range(8): f.evaluate("__t.press('atk')"); go(.3)
        go(.9); ck(n+' 通常攻撃',f,t)
        f.evaluate("__t.press('jump')"); go(.2); f.evaluate("__t.press('dodge')"); go(1.2); ck(n+' ジャンプ・空中ダッシュ',f,t)
        f.evaluate("()=>{const p=__t.p;p.pos.set(2,0,8);p.st='move';p.inv=0;__t.press('guard');__t.step(1/60);p.inv=0;__t.hurt(20)}"); go(1.2); ck(n+' ジャストガード',f,t)
        f.evaluate("()=>{const p=__t.p;p.st='move';p.inv=0;__t.hurt(20)}"); go(1.4); ck(n+' ダメージを受ける',f,t)
        f.evaluate("()=>{const p=__t.p;p.hp=30;p.mp=100;__t.press('heal')}"); go(1.8); ck(n+' 回復',f,t)
        for k in ('skA','skB'):
            f.evaluate(near%x); f.evaluate("k=>{const p=__t.p;p.cdA=p.cdB=0;p.st='move';__t.press(k)}",k); go(3.6); ck(n+' '+k,f,t)
        f.evaluate(near%x); f.evaluate("()=>{const p=__t.p;p.gauge=100;p.formT=0;p.st='move';__t.press('form')}"); go(5.5); ck(n+' 大技C',f,t)
        # F: 空中の敵
        H.evaluate("()=>{const b=__t.b;b.stun=0;b.broken=0;b.hp=b.max;b.post=b.pmax;b.gen=null;b.lp=null;b.om=null;b.pos.set(0,7,0);b.wait=99}"); f.evaluate("()=>{const p=__t.p;p.pos.set(3,0,7);p.v.set(0,0,0);p.st='move'}")
        for k in range(8): H.evaluate("()=>{const b=__t.b;b.pos.set(0,7,0);b.fateT=2;b.fateK='air'}"); go(.05)
        f.evaluate("__t.press('fate')"); Y=[[],[]]; N=[]
        for k in range(50):
            H.evaluate("()=>{}"); go(.05); [Y[i].append(round(g.evaluate("__t.b.pos.y"),1)) for i,g in enumerate(G)]
            if k in (3,6,9,14,22,30): t.bring_to_front(); t.evaluate("__t.cam(60);__t.draw()"); t.screenshot(path=f'/tmp/mf_{0 if f is H else 1}_{len(N)}.png'); N.append(k)
        print('  敵の高さ(部屋主)',Y[0][:16]); print('  敵の高さ(仲間)  ',Y[1][:16]); go(2.5); ck(n+' F(空中の敵)',f,t)
    for g in G: g.evaluate("()=>{OUT={};IN={};ON=[];IV=[];__t.p.st='move';__t.bot(.95);window.NOINV=1}")
    H.evaluate("()=>{const b=__t.b;b.wait=0;b.axw=1;b.stun=0;b.hp=b.max}")
    for k in range(400):
        for g in G: g.evaluate("()=>{for(let i=0;i<3;i++){__t.p.hp=Math.max(__t.p.hp,60);__t.b.hp=Math.max(__t.b.hp,__t.b.max*.3);__t.step(1/60)}}")
        time.sleep(.05)
    for g in G: g.evaluate("__t.nobot()")
    go(1.5)
    for n,f,t in (('部屋主→仲間',H,Q),('仲間→部屋主',Q,H)):
        o,i,on,iv=f.evaluate("OUT"),t.evaluate("IN"),f.evaluate("ON"),t.evaluate("IV"); a=sum(v for k,v in o.items() if k.startswith('fx.')); b2=sum(v for k,v in i.items() if k.startswith('fx.'))
        print(('○ ' if sorted(on)==sorted(iv) and b2>=a*.98 else '× ')+'20秒の混戦 '+n,'数字',len(on),'→',len(iv),'自分の光',a,'→',b2,'ボスの光',o.get('bfx',0),'→',i.get('bfx',0))
    print('大きさ',[g.evaluate("[window.__mx,window.__over||0]") for g in G])
    # 空中のまま体幹崩し, 勝利, 部屋に戻る, 退出
    H.evaluate("()=>{const b=__t.b;b.stun=0;b.broken=0;b.gen=null;b.lp=null;b.dr=null;b.pos.set(4,6,0);b.wait=99;b.hp=b.max;b.post=1;const p=__t.p;p.st='move';p.pos.set(4,3,b.radius+1);p.air=true;__t.press('atk')}"); Y=[]
    for k in range(16): go(.05); Y.append([round(g.evaluate("__t.b.pos.y"),1) for g in G])
    print('体幹崩し 高さ',Y,H.evaluate("__t.b.broken>0"))
    H.evaluate("__t.b.hp=0;__t.win()"); go(1); print('勝利',[g.evaluate("__t.s.mode") for g in G]); go(4); H.evaluate("r_next.click()"); time.sleep(1.5); print('部屋へ',[g.evaluate("[!room.hidden,__t.net&&__t.net.al.size]") for g in G]); Q.evaluate("rm_x.click()"); time.sleep(1.5); print('退出',Q.evaluate("!__t.net"),H.evaluate("rm_l.innerText.replace(/\\n+/g,' ')"))
