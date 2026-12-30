# 動きを 本当のキー操作で出して コマ送りで見る: python3 ugoki_strip.py キャラ 出力.png [PORT] [名前,…]  環境変数 VID=1 で動画用に全コマ保存
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
import sys,io,os,json,shutil,numpy as np
CH,OUT=sys.argv[1],sys.argv[2];PORT=sys.argv[3] if len(sys.argv)>3 else '8123'
# 名前, 走りながらか, [(コマ,操作)], 全部のコマ, 見せるコマ
SC=[('ジャンプ',0,[(0,'jump')],64,(1,4,8,16,28,38,44,47,50,58)),('2段ジャンプ',0,[(0,'jump'),(16,'jump')],66,(12,17,20,24,28,34,42,50,56,62)),
('走りジャンプ',1,[(0,'jump')],52,(0,3,7,13,20,28,34,37,42,50)),('回避(前転)',0,[(0,'dodge')],40,(1,4,7,10,13,17,21,25,30,37)),('エアダッシュ',0,[(0,'jump'),(14,'dodge')],58,(13,15,17,20,24,29,34,39,45,54)),
('ガード',0,[(0,'+guard'),(30,'-guard')],46,(1,3,5,8,12,20,29,32,36,44)),('空中ガード',0,[(0,'jump'),(14,'+guard'),(48,'-guard')],62,(13,15,17,20,24,28,33,40,50,60)),('止まる',1,[(0,'stop')],46,(0,3,5,8,11,14,18,22,28,38))]
SC+=[('連続攻撃1-2',0,[(0,'atk'),(14,'atk')],54,(2,6,10,12,15,20,26,32,36,44)),('連続攻撃3-4',0,[(0,'atk'),(14,'atk'),(40,'atk'),(62,'atk')],150,(50,56,60,64,72,80,88,94,102,120)),
('剣1から4',0,[(0,'atk'),(14,'atk'),(40,'atk'),(62,'atk')],124,(2,6,9,11,13,18,22,25,27,29,33,38,42,45,48,50,52,56,60,64,68,74,78,80,82,86,92,100,110,120)),
('回転斬り',0,[(0,'atk'),(14,'atk'),(40,'atk')],92,(41,43,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,62,64,66,68,72,76,80,84,88,89,90,91,91)),
('盾でジャストガード',0,[(0,'skB'),(14,'hurt')],84,(8,13,15,17,20,24,28,32,36,42)),
('シールドバッシュ',0,[(0,'skB')],72,(3,8,14,20,26,30,33,36,42,52)),
('空中攻撃',0,[(0,'jump'),(12,'atk'),(24,'atk'),(46,'atk')],100,(14,18,22,28,34,40,48,56,62,76))]
if len(sys.argv)>4: SC=[s for s in SC if s[0] in sys.argv[4].split(',')]
VID=os.environ.get('VID');K='KeyK';RES={};S=int(os.environ.get('S','320' if VID else '190'))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async()=>{const THREE=await import('three');const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
    window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,window.BZ?t.p.pos.z+b.radius+4:60);t.step(1/60);const R=t.p.rig,o={n:R.name,st:t.p.st,L:{},f:{},px:t.p.pos.toArray(),y:t.p.pos.y,air:t.p.air};t.p.rig.k.root.parent.updateMatrixWorld(true);for(const n of ['hips','chest','up','head','armR','foreR','handR','armL','foreL','handL','legR','shinR','footR','legL','shinL','footL'])o.L[n]=R.n[n].quaternion.toArray();for(const n of ['footR','footL']){const v=new THREE.Vector3();R.n[n].getWorldPosition(v);o.f[n]=v.toArray()}return o};
    window.C=null;window.__cv=(cam,p)=>{const x=p.pos.x,z=p.pos.z;cam.position.set(x+4.6,1.35+p.pos.y*.75,z+1.6);cam.fov=33;cam.updateProjectionMatrix();cam.lookAt(x,.85+p.pos.y*.8,z);if(window.GC)return false;if(window.CA!==undefined){cam.position.set(x+Math.sin(CA)*3.6,1.1+p.pos.y,z+Math.cos(CA)*3.6);cam.lookAt(x,.72+p.pos.y,z)}return true}}''')

    import json as J
    r=g.evaluate("""async()=>{const T=await import('three'),t=__t,p=t.p;for(let i=0;i<60;i++)F();const R=p.rig,n=R.n,V=T.Vector3;const S=R.k.roll||n.weaponR;R.k.root.parent.updateMatrixWorld(true);const h=n.handR,ih=h.matrixWorld.clone().invert(),L=(x)=>n[x].getWorldPosition(new V()).applyMatrix4(ih).toArray().map(v=>+v.toFixed(4)),o={};for(const x of ['foreR','palmR','fgR01','fgR02','fgR11','fgR12','fgR13','fgR21','fgR31','fgR41','fgR43'])if(n[x])o[x]=L(x);o.blade=S.localToWorld(new V(0,0,1)).applyMatrix4(ih).toArray();o.grip=S.localToWorld(new V(0,0,0)).applyMatrix4(ih).toArray();o.hq=h.quaternion.toArray();o.he=[h.rotation.x,h.rotation.y,h.rotation.z].map(v=>v*57.3);o.he0=R.k.rest?1:0;o.par=n.handR.parent.name;o.edge=S.localToWorld(new V(0,1,0)).applyMatrix4(ih).toArray();return o}""")
    for a,c in r.items():print(a,c)
    # 手だけ 大きく
    g.set_viewport_size(dict(width=700,height=700))
    for nm,ev,fr in(('k',[(0,'atk'),(14,'atk'),(40,'atk')],(0,12,30,38,49,52,58,66)),):
        g.evaluate('()=>{const p=__t.p;for(let i=0;i<90;i++)F();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)F();window.__cv=(cam,p)=>{const h=p.rig.n.handR.getWorldPosition(new p.pos.constructor()),y=p.yaw+(p.rig.spinA||0),a=window.HA||0;cam.position.set(h.x+Math.sin(a)*.9,h.y+.25,h.z+Math.cos(a)*.9);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(h.x,h.y,h.z);return true}}')
        W=[]
        for f in range(max(fr)+1):
            for at,a in ev:
                if at==f:g.evaluate('(a)=>__t.press(a)',a)
            g.evaluate('()=>{F()}')
            if f in fr:
                c=[]
                for ha in(-1.2,.6,2.2):
                    g.evaluate('(a)=>{window.HA=a;__t.cam(1);__t.draw()}',ha);c.append(np.asarray(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((420,420))))
                W.append(np.concatenate(c,0))
        Image.fromarray(np.concatenate(W,1)).save('/tmp/te.png')
    b.close()
