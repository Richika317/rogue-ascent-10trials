# 動きを 本当のキー操作で出して コマ送りで見る: python3 ugoki_strip.py キャラ 出力.png [PORT] [名前,…]  環境変数 VID=1 で動画用に全コマ保存
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
import sys,io,os,json,shutil,numpy as np
CH,OUT=sys.argv[1],sys.argv[2];PORT=sys.argv[3] if len(sys.argv)>3 else '8123'
# 名前, 走りながらか, [(コマ,操作)], 全部のコマ, 見せるコマ
SC=[('ジャンプ',0,[(0,'jump')],64,(1,4,8,16,28,38,44,47,50,58)),('2段ジャンプ',0,[(0,'jump'),(16,'jump')],66,(12,17,20,24,28,34,42,50,56,62)),
('走りジャンプ',1,[(0,'jump')],52,(0,3,7,13,20,28,34,37,42,50)),('回避(前転)',0,[(0,'dodge')],40,(1,4,7,10,13,17,21,25,30,37)),('エアダッシュ',0,[(0,'jump'),(14,'dodge')],58,(13,15,17,20,24,29,34,39,45,54)),
('ガード',0,[(0,'+guard'),(30,'-guard')],46,(1,3,5,8,12,20,29,32,36,44)),('空中ガード',0,[(0,'jump'),(14,'+guard'),(48,'-guard')],62,(13,15,17,20,24,28,33,40,50,60)),('止まる',1,[(0,'stop')],46,(0,3,5,8,11,14,18,22,28,38))]
if len(sys.argv)>4: SC=[s for s in SC if s[0] in sys.argv[4].split(',')]
VID=os.environ.get('VID');K='KeyK';RES={};S=320 if VID else 190
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async()=>{const THREE=await import('three');const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
    window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);t.step(1/60);const R=t.p.rig,o={n:R.name,L:{},f:{},y:t.p.pos.y,air:t.p.air};t.p.rig.k.root.parent.updateMatrixWorld(true);for(const n of ['hips','chest','up','head','armR','foreR','handR','armL','foreL','handL','legR','shinR','footR','legL','shinL','footL'])o.L[n]=R.n[n].quaternion.toArray();for(const n of ['footR','footL']){const v=new THREE.Vector3();R.n[n].getWorldPosition(v);o.f[n]=v.toArray()}return o};
    window.C=null;window.__cv=(cam,p)=>{const x=p.pos.x,z=p.pos.z;cam.position.set(x+4.6,1.35+p.pos.y*.75,z+1.6);cam.fov=33;cam.updateProjectionMatrix();cam.lookAt(x,.85+p.pos.y*.8,z);if(window.CA!==undefined){cam.position.set(x+Math.sin(CA)*3.6,1.1+p.pos.y,z+Math.cos(CA)*3.6);cam.lookAt(x,.72+p.pos.y,z)}return true}}''')
    RW=[]
    if os.environ.get('CA'): g.evaluate('(a)=>{window.CA=a*Math.PI/180}',float(os.environ['CA']))
    for nm,run,ev,N,show in SC:
        g.keyboard.up('KeyW');g.evaluate('()=>{const p=__t.p;for(let i=0;i<90;i++)F();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)F()}')
        if run: g.keyboard.down('KeyW');g.evaluate('()=>{for(let i=0;i<50;i++)F()}')
        D=[];im=[]
        for f in range(N):
            for at,a in ev:
                if at==f:
                    if a=='stop': g.keyboard.up('KeyW')
                    elif a[0]=='+': g.keyboard.down(K)
                    elif a[0]=='-': g.keyboard.up(K)
                    else: g.evaluate('(a)=>__t.press(a)',a)
            D.append(g.evaluate('()=>F()'))
            if VID or f in show: g.evaluate('()=>{__t.cam(1);__t.draw()}');im.append((f,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
        J=[]
        for n in D[0]['L']:
            q=np.array([d['L'][n] for d in D]);w=np.degrees(2*np.arccos(np.abs((q[1:]*q[:-1]).sum(1)).clip(0,1)));a=np.abs(np.diff(w));i=int(a.argmax());J.append((round(float(a.max())),n,i+1,round(float(w.max()))))
        J.sort(reverse=True);print(nm,'| カクつき',J[:5],'| 形',' '.join(dict.fromkeys(d['n'] for d in D)),flush=True);RW.append((nm,im));RES[nm]=J[:6]
    b.close()
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18)
if VID:
    import pickle;pickle.dump([(n,[i.tobytes() for _,i in im]) for n,im in RW],open(OUT,'wb'))
else:
    W=Image.new('RGB',(S*10,S*len(RW)));d=ImageDraw.Draw(W)
    for j,(nm,im) in enumerate(RW):
        for i,(f,x) in enumerate(im): W.paste(x,(S*i,S*j));d.text((S*i+4,S*j+2),(nm+' ' if i==0 else '')+str(f),font=ft,fill='white',stroke_width=2,stroke_fill='black')
    W.save(OUT)
