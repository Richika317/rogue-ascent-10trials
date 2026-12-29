# F(空中の敵)を1コマずつ: python3 ffilm.py キャラ ボス番号 高さ 出力 [x z]
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
NF=30; ch,lv,H,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; KIND=sys.argv[7] if len(sys.argv)>7 else 'air'; X,Z=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (0,0)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=640,height=360)); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate("""async([lv,H,X,Z])=>{const t=__t;t.hold(true);await t.begin(lv);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const b=t.b,p=t.p;for(let k=0;k<30;k++){b.gen=null;b.wait=99;b.axw=99;b.ax=[];b.pos.set(X,H,Z);p.inv=9;p.pos.set(2,0,8);t.step(1/60)}t.cam(60);b.fateT=1;b.fateK=window.FK||'air';t.press('fate');window.YY=[];window.PP=[]}""".replace('const t=__t;',"window.FK='"+KIND+"';const t=__t;"),[lv,H,X,Z])
    I=[]
    for k in range(NF):
        g.evaluate("()=>{for(let i=0;i<4;i++){__t.b.axw=99;__t.step(1/60);__t.cam(1);PP.push([+__t.p.pos.x.toFixed(2),+__t.p.pos.y.toFixed(2),+__t.p.pos.z.toFixed(2)]);YY.push([+__t.b.pos.x.toFixed(1),+__t.b.pos.y.toFixed(1),+__t.b.pos.z.toFixed(1)])}__t.draw()}"); g.screenshot(path='/tmp/_f.png'); I.append(Image.open('/tmp/_f.png').convert('RGB').resize((400,225)))
    Y=g.evaluate("YY"); m=max(((a[0]-c[0])**2+(a[1]-c[1])**2+(a[2]-c[2])**2)**.5 for a,c in zip(Y,Y[1:])); print(ch,'1コマの最大移動',round(m,2),Y[:30:3])
    W=Image.new('RGB',(2400,1125)); [W.paste(q,(k%6*400,k//6*225)) for k,q in enumerate(I)]; W.save(out)
    P2=g.evaluate('PP'); print('  主人公の横の動き',round(max(((a[0]-P2[0][0])**2+(a[2]-P2[0][2])**2)**.5 for a in P2),2),'高さ',max(a[1] for a in P2),'状態',g.evaluate('[__t.p.st,+__t.b.hp/__t.b.max]'))
