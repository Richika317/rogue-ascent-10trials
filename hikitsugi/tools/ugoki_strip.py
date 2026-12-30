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
    RW=[]
    if os.environ.get('GC'): g.evaluate('()=>{window.__cv=undefined}')
    if os.environ.get('DS'): g.evaluate('(a)=>{window.DS=a}',float(os.environ['DS']))
    if os.environ.get('CA'): g.evaluate('(a)=>{window.CA=a*Math.PI/180}',float(os.environ['CA']))
    for nm,run,ev,N,show in SC:
        g.evaluate('(z)=>{window.BZ=z}',1 if nm in('シールドバッシュ','盾でジャストガード') else 0)
        g.keyboard.up('KeyW');g.evaluate('()=>{const p=__t.p;for(let i=0;i<90;i++)F();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)F()}')
        if run: g.keyboard.down('KeyW');g.evaluate('()=>{for(let i=0;i<50;i++)F()}')
        if os.environ.get('GC'): g.evaluate('()=>{for(let i=0;i<150;i++){F();__t.cam(1/60)}}')
        D=[];im=[]
        for f in range(N):
            for at,a in ev:
                if at==f:
                    if a=='stop': g.keyboard.up('KeyW')
                    elif a=='hurt': g.evaluate('()=>{__t.p.inv=0;__t.hurt(20)}')
                    elif a[0]=='+': g.keyboard.down(K)
                    elif a[0]=='-': g.keyboard.up(K)
                    else: g.evaluate('(a)=>__t.press(a)',a)
            D.append(g.evaluate('()=>F()'))
            if VID or f in show: g.evaluate('()=>{__t.cam(1);__t.draw()}');im.append((f,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
        J=[]
        for n in D[0]['L']:
            q=np.array([d['L'][n] for d in D]);w=np.degrees(2*np.arccos(np.abs((q[1:]*q[:-1]).sum(1)).clip(0,1)));a=np.abs(np.diff(w));i=int(a.argmax());J.append((round(float(a.max())),n,i+1,round(float(w.max()))))
        SL=[]
        for q in('footR','footL'):
            a=np.array([d['f'][q] for d in D]);on=np.array([not d['air'] for d in D])&(a[:,1]<.15);m=on[1:]&on[:-1];v=np.linalg.norm(np.diff(a[:,[0,2]],axis=0),axis=1);SL.append((q,round(float((v*m).sum()*100)),'最大/コマ',round(float((v*m).max()*100)) if m.any() else 0,'両足浮き',int(sum((not d['air']) and d['f']['footR'][1]>.2 and d['f']['footL'][1]>.2 for d in D))))
        T=[];p0=None
        for i,d in enumerate(D):
            if d['n']!=p0:T.append(f"{i}:{d['n']}");p0=d['n']
        print('  時刻',' '.join(T),'| 床の足のすべりcm',SL)
        J.sort(reverse=True);print(nm,'| カクつき',J[:5],'| 形',' '.join(dict.fromkeys(d['n'] for d in D)),flush=True);RW.append((nm,im));RES[nm]=J[:6]
    b.close()
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18)
if VID:
    import pickle;pickle.dump([(n,[i.tobytes() for _,i in im]) for n,im in RW],open(OUT,'wb'))
else:
    W=Image.new('RGB',(S*10,S*sum(-(-len(x[1])//10) for x in RW)));d=ImageDraw.Draw(W)
    j0=0
    for j,(nm,im) in enumerate(RW):
        for i,(f,x) in enumerate(im): W.paste(x,(S*(i%10),S*(j0+i//10)));d.text((S*(i%10)+4,S*(j0+i//10)+2),(nm+' ' if i==0 else '')+str(f),font=ft,fill='white',stroke_width=2,stroke_fill='black')
        j0+=-(-len(im)//10)
    W.save(OUT)
