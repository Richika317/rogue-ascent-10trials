# 本当のゲームの 回転斬りで 刃が進む向きを向いているか(0=斬れる,90=腹) と ひじ: python3 yaiba.py astral x 8123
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

    g.keyboard.up('KeyW')
    r=g.evaluate("""async()=>{const T=await import('three'),t=__t,p=t.p;for(let i=0;i<90;i++)F();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)F();const R=p.rig,S=R.k.roll||R.n.weaponR,o=[];
    for(let f=0;f<112;f++){if([0,14,40,62].includes(f))t.press('atk');F();R.k.root.parent.updateMatrixWorld(true);const w=(n,v)=>n.localToWorld(new T.Vector3(...v)).toArray(),q=n=>R.n[n].getWorldPosition(new T.Vector3()).toArray();const O=w(S,[0,0,0]);o.push([R.name,O,w(S,[1,0,0]),w(S,[0,1,0]),w(S,[0,0,1]),q('armR'),q('foreR'),q('handR')])}
    const w=R.n.weaponR,H=[1e9,1e9,1e9],G=[-1e9,-1e9,-1e9];w.traverse(m=>{if(m.isMesh&&!m.userData.line){const a=m.geometry.attributes.position,v=new T.Vector3();for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i);m.localToWorld(v);S.worldToLocal(v);[v.x,v.y,v.z].forEach((c,k)=>{H[k]=Math.min(H[k],c);G[k]=Math.max(G[k],c)})}}});return {o,H,G}}""")
    b.close()
print('剣の大きさ(ローカル)',np.round(r['H'],2),np.round(r['G'],2));e=np.array(r['G'])-np.array(r['H']);L=int(e.argmax());th=int(e.argmin());ed=3-L-th;sg=1 if abs(r['G'][L])>abs(r['H'][L]) else -1
nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
O=np.array([x[1] for x in r['o']]);AX=[nz(np.array([x[2+i] for x in r['o']])-O) for i in range(3)];tip=O+AX[L]*sg*max(abs(r['G'][L]),abs(r['H'][L]))*.7;v=np.gradient(tip,1/60,axis=0);d=AX[L];vp=v-(v*d).sum(1,keepdims=True)*d;sp=np.linalg.norm(vp,axis=1);an=np.degrees(np.arccos(np.abs((nz(vp)*AX[ed]).sum(1)).clip(0,1)))
S_,E_,H_=[np.array([x[k] for x in r['o']]) for k in(5,6,7)];hi=180-np.degrees(np.arccos((nz(E_-S_)*nz(H_-E_)).sum(1).clip(-1,1)));line=np.degrees(np.arccos((nz(H_-E_)*d*sg).sum(1).clip(-1,1)))
for f in range(76,92):print(f,r['o'][f][0],'剣先 %.0fm/秒 刃のずれ %.0f度 ひじ %.0f度'%(sp[f],an[f],hi[f]))
