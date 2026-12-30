# 攻撃を ものさしで測る(切るまで/切るコマ/止め/頭の高さ/足の幅): python3 kougeki_hakaru.py astral x 8123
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

    r=g.evaluate("""()=>{const p=__t.p,V=p.pos.constructor;for(let i=0;i<90;i++)F();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)F();const o=[];const q=n=>p.rig.n[n].getWorldPosition(new V()).toArray();for(let f=0;f<124;f++){if([0,14,40,62].includes(f))__t.press('atk');F();const R=p.rig;R.k.root.parent.updateMatrixWorld(true);o.push([R.name,R.clip?R.clip.t:-1,q('head'),q('hips'),q('footR'),q('footL'),R.n.weaponR.localToWorld(new V(0,0,.8)).toArray(),q('handL'),q('chest')])}return o}""");b.close()
A=[np.array([x[k] for x in r]) for k in range(2,9)];hd,hp,fr,fl,tp,hl,ch=A;v=np.r_[0,np.linalg.norm(np.diff(tp-hp,axis=0),axis=1)*60];nm=[x[0] for x in r];h0=hd[0,1];print('立ちの頭の高さ',h0.round(3))
for k in('k1','k2','k3','k4'):
    I=[i for i,n in enumerate(nm) if n==k];a,z=I[0],I[-1];pk=a+int(v[a:z+1].argmax());fast=[i for i in I if v[i]>v[pk]*.4 and abs(i-pk)<8];he=hd[a:z+1,1];st=np.hypot(*(fr-fl)[a:z+1][:,[0,2]].T)
    lo=[i for i in range(fast[-1]+1,z+1) if v[i]<6]
    print(k,'コマ数',len(I),'| 切るまで',fast[0]-a,'| 切るコマ',len(fast),'最高',v[pk].round(),'m/秒 | 止めて見せる',len(lo),'| 頭の高さ 最高%.0f%% 最低%.0f%% 切った後%.0f%%'%(he.max()/h0*100,he.min()/h0*100,hd[min(z,fast[-1]+3),1]/h0*100),'| 足の幅 最大%.2fm 切った時%.2fm'%(st.max(),st[fast[-1]-a]),'| 前へ %.2fm'%np.hypot(*(hp[z]-hp[a])[[0,2]]))
