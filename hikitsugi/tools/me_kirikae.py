# 目の 前(いまの貼り絵)と あと(3枚重ね)を 同じ瞬間で 切りかえて撮る。python3 me_kirikae.py 出力 キャラ [港] [前に入れる式] [表情] [目線x,目線y,閉じ具合]  上の段=前 下の段=あと。正面の差も出す
import sys,io
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright as P
O,CH=sys.argv[1:3];PORT=sys.argv[3] if len(sys.argv)>3 else '8123';FL=sys.argv[4] if len(sys.argv)>4 else '';MD=sys.argv[5] if len(sys.argv)>5 else '';S=640;HH=300;AN=[(0,0),(20,0),(40,0),(-40,0),(0,22),(28,20),(0,-18)];G=[float(x) for x in (sys.argv[6] if len(sys.argv)>6 else '0,0,0').split(',')]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=S,height=HH));g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('C',m.text[:600]) if m.type=='error' and 'THREE' in m.text else None)
    g.add_init_script(FL+";localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,q:0,tut:1}))"%CH);g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt,#tips{display:none!important}')
    g.evaluate('''async(md)=>{const t=__t,T=await import('three');t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,N=p.rig.k.nodes;const G=()=>{t.b.wait=99;t.b.gen=null;t.b.pos.set(0,0,60);p.inv=9;t.step(1/60)};p.pos.set(0,0,-10);p.yaw=0;for(let i=0;i<70;i++)G();const e=p.rig.k.mood.eye;if(e)e.x=0;if(md)p.rig.k.mood(md);
window.C=(a,h)=>{const c=t.cm,H=N.head,q=H.getWorldQuaternion(new T.Quaternion()),F=p.rig.k.q.head,R=q.clone().multiply(F.q.clone().invert()),fc=(window.FC=window.FC||(()=>{let m;p.rig.k.root.traverse(o=>{if(o.isMesh&&o.material.userData?.kind==='face'&&o.visible)m=m||o});return m})());fc.geometry.boundingBox||fc.geometry.computeBoundingBox();const o=new T.Vector3();N.head.getWorldPosition(o);const f=new T.Vector3(0,0,1),hq=N.head.getWorldQuaternion(new T.Quaternion()).multiply(new T.Quaternion().setFromRotationMatrix(new T.Matrix4().extractRotation(fc.skeleton.boneInverses[fc.skeleton.bones.indexOf(N.head)])));const X=new T.Vector3(1,0,0).applyQuaternion(hq),Y=new T.Vector3(0,1,0).applyQuaternion(hq),Z=new T.Vector3(0,0,1).applyQuaternion(hq);o.addScaledVector(Y,window.DY||.055+(window.DE||0)).addScaledVector(Z,.06);a*=Math.PI/180;h*=Math.PI/180;c.fov=window.FV||5.4;c.near=.05;c.updateProjectionMatrix();c.position.copy(o).addScaledVector(Z,Math.cos(a)*Math.cos(h)*.75).addScaledVector(X,Math.sin(a)*Math.cos(h)*.75).addScaledVector(Y,Math.sin(h)*.75);c.lookAt(o);c.updateMatrixWorld(true);t.rd()}}''',MD)
    import numpy as np
    R=[[],[]];g.evaluate("(m)=>{let e;const p0=__t.p;p0.rig.k.root.traverse(o=>{if(o.isMesh&&o.material.userData?.eye)e=e||o.material.userData.eye});window.EY=e}",None)
    for a,h in AN:
        for j in(0,1):
            g.evaluate("([a,h,j,G])=>{EY.uEq.value.x=j;EY.uBk.value.set(G[2],G[0],G[1]);C(a,h)}",[a,h,j,G]);im=Image.open(io.BytesIO(g.screenshot())).convert('RGB')
            if (a,h)==(0,0): N0=np.asarray(im).astype(int) if j==0 else N0;  
            if (a,h)==(0,0) and j==1: d=np.abs(np.asarray(im)-N0).max(2);print(CH,'正面の差: 平均%.3f 最大%d 10をこえる画素 %d / %d'%(d.mean(),d.max(),(d>10).sum(),d.size))
            ImageDraw.Draw(im).text((6,4),f"{'NEW' if j else 'NOW'} yoko{a} tate{h}",fill='yellow',font_size=20);R[j].append(im)
    b.close()
L=[x for i in range(len(AN)) for x in(R[0][i],R[1][i])];o=Image.new('RGB',(S*4,HH*((len(L)+3)//4)));[o.paste(x,(i%4*S,i//4*HH)) for i,x in enumerate(L)];o.save(O)
