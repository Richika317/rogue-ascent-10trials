# 技(スペシャルA・反撃・大技)を コマ送りで見る: CA=60 ST=3 F0=0 python3 waza_strip.py astral 出力.png 8123 スペシャルA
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
('マント',0,[(0,'atk'),(14,'atk'),(40,'atk'),(62,'atk')],124,(43,44,45,46,47,48,49,50,51,52,53,54,56,58,60,64,68,70,72,76)),
('4段目',0,[(0,'atk'),(14,'atk'),(40,'atk'),(62,'atk')],124,(62,65,66,67,68,70,72,74,76,77,78,79,80,81,82,83,84,86,90,96)),
('4段目の終わり',0,[(0,'atk'),(14,'atk'),(40,'atk'),(62,'atk')],150,(96,98,100,102,104,106,108,110,112,113,114,115,116,118,120,124,128,132,140,148)),
('2段目',0,[(0,'atk'),(14,'atk'),(40,'atk')],62,(18,20,21,22,23,24,25,26,27,28,29,30,32,36,40,41,42,44,46,50)),
('2段で止める',0,[(0,'atk'),(14,'atk')],80,(20,24,28,32,40,44,48,50,52,54,56,58,60,62,64,66,68,70,74,78)),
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
    window.C=null;window.__cv=(cam,p)=>{const x=p.pos.x,z=p.pos.z;cam.position.set(x+4.6,1.35+p.pos.y*.75,z+1.6);cam.fov=33;cam.updateProjectionMatrix();cam.lookAt(x,.85+p.pos.y*.8,z);if(window.GC)return false;if(window.CA!==undefined){const q=window.DS||1;cam.position.set(x+Math.sin(CA)*3.6*q,1.1+p.pos.y*(q>1?.5:1),z+Math.cos(CA)*3.6*q);cam.lookAt(x,(q>1?.95:.72)+p.pos.y*(q>1?.5:1),z)}return true}}''')

    # 技: 敵を その場に固定(消す)して 技を出す。カメラは キャラを追う
    WZ={'空中4段目':("press('jump')",75),'スペシャルA':("p.cdA=0;press('skA')",int(os.environ.get('N','110'))),'反撃':("p.ctr=1.2;press('atk')",60),'大技':("p.gauge=100;p.formT=0;press('form')",int(os.environ.get('N','330')))}
    W=WZ[sys.argv[4]];NF=W[1]
    g.evaluate("""async([ca,ds,hide])=>{const T=await import('three'),t=__t,p=t.p,b=t.b;window.__cv=undefined;window.G=()=>{b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,0);b.bst=0;t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-7);p.yaw=0;p.v.set(0,0,0);for(let i=0;i<10;i++)G();window.BR=b.rig.k?.root||b.root;const s=[];
    window.__cv=(cam,q)=>{if(window.TE){const h=p.rig.n[window.TH||'handR'].getWorldPosition(new T.Vector3()),a=q.yaw+ca,k=window.TD||1;cam.position.set(h.x+Math.sin(a)*1.25*k,h.y+(window.TY??.28)*k,h.z+Math.cos(a)*1.25*k);cam.fov=36;cam.near=.03;cam.updateProjectionMatrix();cam.lookAt(h);if(window.BR)window.BR.visible=!hide}if(window.TE&&!window.NOFX)return true;const x=q.pos.x,y=q.pos.y,z=q.pos.z,a=q.yaw+ca,d=3.6*ds;if(!window.TE){cam.position.set(x+Math.sin(a)*d,1.05+y,z+Math.cos(a)*d);cam.fov=33;cam.near=.05;cam.updateProjectionMatrix();cam.lookAt(x,.85+y,z)}if(window.BR)window.BR.visible=!hide;if(window.NOFX){const r=p.rig.k.root;let top=r;while(top.parent)top=top.parent;top.traverse(o=>{if(o.material&&(o.material.transparent||o.isInstancedMesh)&&!o.userData._h){let u=o,me=0;while(u){if(u===r)me=1;u=u.parent}if(!me){o.userData._h=1;Object.defineProperty(o,'visible',{get:()=>false,set(){},configurable:true})}}})}return true}}""",[float(os.environ.get('CA','60'))*np.pi/180,float(os.environ.get('DS','1.3')),int(os.environ.get('HIDE','1'))])
    g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+W[0]+"}")
    if os.environ.get('TE'): g.evaluate('(a)=>{window.TE=1;window.TD=a[0];window.TY=a[1]}',[float(os.environ.get('TD','1')),float(os.environ.get('TY','.28'))])
    if os.environ.get('TH'): g.evaluate('(a)=>{window.TH=a}',os.environ['TH'])
    if os.environ.get('NOFX'): g.evaluate('()=>{window.NOFX=1}')
    D=[];im=[];st=int(os.environ.get('ST','3'));f0=int(os.environ.get('F0','0'))
    for f in range(NF):
        if sys.argv[4]=='空中4段目' and f in(12,24,46): g.evaluate("()=>__t.press('atk')")
        D.append(g.evaluate("""()=>{G();const R=__t.p.rig,V=__t.p.pos.constructor,q=a=>R.n[a].getWorldPosition(new V()),o={n:R.name,st:__t.p.st,y:__t.p.pos.y,L:{}};R.k.root.parent.updateMatrixWorld(true);{const w=R.n.weaponR,h=R.n.handR,Q=h.quaternion.constructor,W=q('weaponR'),d=w.localToWorld(new V(0,0,.7));o.tip=d.toArray();const r=(R.k.roll||w),e0=r.getWorldPosition(new V());o.ax=[[1,0,0],[0,1,0]].map(a=>r.localToWorld(new V(...a)).sub(e0).normalize().toArray());o.d=d.clone().sub(W).normalize().toArray();const f=q('handR').sub(q('foreR')).normalize(),y=h.position.clone().normalize().applyQuaternion(h.getWorldQuaternion(new Q()));o.wr=y.angleTo(f)*57.3;o.fb=f.angleTo(d.clone().sub(W))*57.3;{const u=q('foreR').sub(q('armR')).normalize(),fl=u.clone().addScaledVector(f,-u.dot(f)).negate().normalize(),bb=d.clone().sub(W).normalize();bb.addScaledVector(f,-bb.dot(f)).normalize();o.hn=fl.angleTo(bb)*57.3;const hx=new V(1,0,0).applyQuaternion(h.getWorldQuaternion(new Q())),ax=u.clone().cross(f).normalize();hx.addScaledVector(f,-hx.dot(f)).normalize();o.kai=Math.atan2(ax.clone().cross(hx).dot(f),ax.dot(hx))*57.3}{const t=q('fgR11').sub(q('fgR41')).normalize();o.th=t.angleTo(d.clone().sub(W))*57.3}{const u=q('foreL').sub(q('armL')).normalize(),f2=q('handL').sub(q('foreL')).normalize(),C=R.n.up.getWorldQuaternion(new Q()).invert();const hl=R.n.handL,yl=hl.position.clone().normalize().applyQuaternion(hl.getWorldQuaternion(new Q()));o.LA=[180-u.angleTo(f2)*57.3,yl.angleTo(f2)*57.3,...u.clone().applyQuaternion(C).toArray(),...f2.clone().applyQuaternion(C).toArray()]}o.el=180-q('foreR').sub(q('armR')).normalize().angleTo(f)*57.3}for(const n of ['hips','chest','up','head','armR','foreR','handR','armL','foreL','handL','legR','shinR','legL','shinL'])o.L[n]=R.n[n].quaternion.toArray();return o}"""))
        if VID or (f>=f0 and (f-f0)%st==0 and len(im)<40): g.evaluate('()=>{__t.draw()}');im.append((f,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
    b.close()
T=[];q0=None
for i,d in enumerate(D):
    if (d['n'],d['st'])!=q0:T.append(f"{i}:{d['n']}/{d['st']}");q0=(d['n'],d['st'])
J=[]
for n in D[0]['L']:
    q=np.array([d['L'][n] for d in D]);w=np.degrees(2*np.arccos(np.abs((q[1:]*q[:-1]).sum(1)).clip(0,1)));a=np.abs(np.diff(w));i=int(a.argmax());J.append((round(float(a.max())),n,i+1))
tip=np.array([d['tip'] for d in D]);v=np.zeros_like(tip);v[1:-1]=(tip[2:]-tip[:-2])*30;dd=np.array([d['d'] for d in D]);vp=v-(v*dd).sum(1,keepdims=True)*dd;sp=np.linalg.norm(vp,axis=1);AX=np.array([d['ax'] for d in D])
if os.environ.get('SU'):
    k=int(os.environ['SU']);a,b_=[int(x) for x in os.environ.get('R','0,60').split(',')]
    for f in range(a,min(b_,len(D)),k): print(f,D[f]['n'],'剣先%.0fm/秒 刃のずれ%.0f度 手首%.0f ひじ%.0f 前腕と刃%.0f 人さし指側と刃%.0f 腕のひねり%.0f 手のひらの回り%.0f'%(sp[f],np.degrees(np.arccos(min(1,abs(vp[f]@AX[f][int(os.environ.get('AXI','0'))])/max(sp[f],1e-6)))),D[f]['wr'],D[f]['el'],D[f]['fb'],D[f]['th'],D[f]['hn'],D[f]['kai']))
if os.environ.get('LL'):
    for f in range(0,min(40,len(D))): x=D[f]['LA'];print(f,'左 ひじ%.0f 手首%.0f 上腕(胸から見て 左%.2f 上%.2f 前%.2f) 前腕(左%.2f 上%.2f 前%.2f)'%tuple(x))
J.sort(reverse=True);print('時刻',' '.join(T));print('カクつき',J[:6])
if VID:
    import pickle;pickle.dump([(sys.argv[4],[i.tobytes() for _,i in im])],open(OUT,'wb'))
else:
    ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18);W_=Image.new('RGB',(S*10,S*-(-len(im)//10)));d=ImageDraw.Draw(W_)
    for i,(f,x) in enumerate(im): W_.paste(x,(S*(i%10),S*(i//10)));d.text((S*(i%10)+4,S*(i//10)+2),str(f),font=ft,fill='white',stroke_width=2,stroke_fill='black')
    W_.save(OUT)
