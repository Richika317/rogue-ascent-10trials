# 勝った時の動きを 本当のゲームで出して コマ送りで見る: python3 kati.py キャラ 出力.png [時刻(秒,..)] [横から見る角度] / VID=1 で全コマ(60fps)を pickle に。大きさ S, 足のすべりと カクつきも測る
import io,sys,os,pickle,numpy as np
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
CH,OUT=sys.argv[1:3];TS=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and sys.argv[3] else [i*.15 for i in range(24)];CA=float(sys.argv[4]) if len(sys.argv)>4 else 0;VID=os.environ.get('VID');S=int(os.environ.get('S','300'));PORT=os.environ.get('PORT','8123');END=float(os.environ.get('END','3.6'))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH);g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
    m=g.evaluate('''async ca=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);for(let i=0;i<60;i++){const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];t.p.inv=9;b.pos.set(0,0,30);t.step(1/60)}
      window.__cv=c=>{const q=t.p.pos,y=t.p.yaw+ca*Math.PI/180;c.position.set(q.x+Math.sin(y)*4.4,1.15,q.z+Math.cos(y)*4.4);c.fov=34;c.updateProjectionMatrix();c.lookAt(q.x,.92,q.z);return true};t.b.hp=1;t.hit?.(9e5);if(t.s.mode==='fight')(t.win||(()=>{}))();
      window.F=()=>{t.step(1/60);const R=t.p.rig,n=R.n,V=t.p.pos.constructor,o={n:R.name,t:R.clip?R.clip.t:0,L:{},f:{}};R.k.root.parent.updateMatrixWorld(true);for(const k of ['hips','chest','up','head','armR','foreR','handR','armL','foreL','handL','legR','shinR','footR','legL','shinL','footL'])if(n[k])o.L[k]=n[k].quaternion.toArray();for(const k of ['footR','footL','handR','handL','head','hips'])o.f[k]=n[k].getWorldPosition(new V()).toArray();return o};return t.s.mode}''',CA)
    print(m);D=[];im=[];w=set(int(round(t*60)) for t in TS);i=-1;T0=None
    while True:
        d=g.evaluate('F()');i+=1
        if T0 is None and d['n']=='win':T0=i
        if T0 is None:
            if i>200:break
            continue
        D.append(d);k=i-T0
        if VID or k in w:g.evaluate('()=>{__t.cam(1);__t.draw()}');im.append((k,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
        if k>=END*60:break
    b.close()
print('勝ってから ポーズ開始まで',T0,'コマ')
J=[]
for n in D[0]['L']:
    q=np.array([d['L'][n] for d in D]);v=np.degrees(2*np.arccos(np.abs((q[1:]*q[:-1]).sum(1)).clip(0,1)))*60;a=np.abs(np.diff(v));J.append((round(float(a.max())),n,int(a.argmax())+1,'最高 度/秒',round(float(v.max()))))
J.sort(reverse=True);print('カクつき',J[:6])
for k in('footR','footL','handR','handL','head','hips'):
    a=np.array([d['f'][k] for d in D]);v=np.linalg.norm(np.diff(a,axis=0),axis=1)*60;print(k,'動いた高さcm',(round(a[:,1].min()*100),round(a[:,1].max()*100)),'最高 m/秒',round(float(v.max()),1),'床ですべり cm',round(float((np.linalg.norm(np.diff(a[:,[0,2]],axis=0),axis=1)*(a[1:,1]<.10)).sum()*100)) if 'foot' in k else '')
if VID:pickle.dump([(k,x.tobytes(),x.size) for k,x in im],open(OUT,'wb'));sys.exit()
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18);c=6;W=Image.new('RGB',(c*S,-(-len(im)//c)*S))
for i,(k,x) in enumerate(im):ImageDraw.Draw(x).text((6,2),f'{k/60:.2f}秒',font=ft,fill='white',stroke_width=2,stroke_fill='black');W.paste(x,(i%c*S,i//c*S))
W.save(OUT);print(W.size)
