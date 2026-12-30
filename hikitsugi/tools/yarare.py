# やられ・吹き飛び・癒し・倒れる を 本当の流れで見る: python3 yarare.py 出力(png/pkl) PORT キャラ 種類(hurt hurtb blow heal down) コマ,…  環境 CAS=角度,… H=高さ補正 S=大きさ FAR=遠さ
import sys,os,io,pickle
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
OUT,PORT,CH,W=sys.argv[1:5];K=[int(x) for x in sys.argv[5].split(',')];CAS=[float(x) for x in os.environ.get('CAS','-90').split(',')];S=int(os.environ.get('S','320'));FAR=float(os.environ.get('FAR','3.6'))
GO={'hurt':"t.p.inv=0;t.p.koT=9;t.p.sh=0;t.hurt(8,{x:0,z:t.p.pos.z+4})",'hurtb':"t.p.inv=0;t.p.koT=9;t.p.sh=0;t.hurt(8,{x:0,z:t.p.pos.z-4})",'blow':"t.p.inv=0;t.p.koT=0;t.p.sh=0;t.hurt(60,{x:0,z:t.p.pos.z+4})",'heal':"t.p.hp=30;t.p.mp=100;t.press('heal')",'down':"t.p.inv=0;t.kill()"}[W]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop,#hurt{display:none!important}')
    g.evaluate('''async([S0,FAR])=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,60);t.step(1/60)};window.BR=t.b.rig.k?.root;
    for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.v.set(0,0,0);p.yaw=0;p.hp=p.max;for(let i=0;i<40;i++)G();window.Y0=p.yaw;
    window.__cv=(cam,q)=>{t.p.rig.k.root.parent.visible=true;if(window.FXO)0;const a=Y0+(window.CA||0);cam.position.set(q.pos.x+Math.sin(a)*FAR,1.15+(window.HH||0),q.pos.z+Math.cos(a)*FAR);cam.fov=34;cam.near=.03;cam.updateProjectionMatrix();cam.position.y+=q.pos.y*.8;cam.lookAt(q.pos.x,(+(window.LY||0)||.62)+q.pos.y*.8,q.pos.z);if(window.BR)BR.visible=false;return true}}''',[S,FAR])
    g.evaluate("()=>{const t=__t;"+GO+"}");im=[];N=[];pk=OUT.endswith('.pkl')
    KY=os.environ.get('KY','');n=['','','']   # KY=KeyW: 起き上がりの途中で走り出す  KY=atk
    for f in range(max(K)+1):
        if KY and n[1]=='rise': g.evaluate("k=>k.startsWith('Key')?dispatchEvent(new KeyboardEvent('keydown',{code:k,key:'w'})):__t.press(k)",KY)
        n=g.evaluate("()=>{G();return [__t.p.st,__t.p.rig.name,+__t.p.pos.y.toFixed(2)]}");N.append(n)
        if f in K or pk:
            for c,a in enumerate(CAS):
                g.evaluate('a=>{window.CA=a*Math.PI/180;__t.draw();}',a);im.append((f,c,n,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
    b.close()
if KY: N=N
last=None
for i,n in enumerate(N):
    if n[:2]!=last: print(i,n);last=n[:2]
if pk: pickle.dump(([x[3].tobytes() for x in im],S),open(OUT,'wb'))
else:
    nc=int(os.environ.get('NC','8'));ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',16);R=len(CAS);rows=-(-len(K)//nc)*R;Z=Image.new('RGB',(S*nc,S*rows))
    for f,c,n,x in im:
        i=K.index(f);ImageDraw.Draw(x).text((5,3),f'{f} {n[1]}',font=ft,fill='white',stroke_width=2,stroke_fill='black');Z.paste(x,(i%nc*S,(i//nc*R+c)*S))
    Z.save(OUT)
