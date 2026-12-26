# アストラルとボスの振りを同じ瞬間でならべる → film/kenfuri_kurabe.png
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
C=[('k1','w1','s1',[.055,.150,.168,.23],[-.6,.095,.125,.25]),('k4','w3','s3',[.12,.255,.302,.40],[-.75,.064,.125,.30])]
S=300; I=Image.new('RGB',(8*S+130,4*S),'#15121c'); D=ImageDraw.Draw(I)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for row,(nm,bi,fm) in enumerate((('アストラル',4,-1),('骸骨王',3,1),('闇の騎士\n第1',4,0),('闇の騎士\n第2',4,1))):
        g=b.new_page(viewport=dict(width=480,height=480)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=120000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
        g.evaluate('''async([i,FM])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(FM>0)t.form(1);window.HE=FM<0;window.F0=()=>{const b=t.b,A=HE?18:-3,B=HE?-3:18;b.wait=99;b.gen=null;b.hp=b.max;b.yaw=0;b.pos.set(0,0,HE?-14:-3);t.p.pos.set(0,0,HE?0:14);t.p.inv=9;t.p.v.set(0,0,0)};
          for(let k=0;k<90;k++){F0();t.step(1/60)}F0();window.__cv=(cam)=>{const o=HE?t.p.rig.k.root.parent.position:t.b.pos,d=HE?5.6:19,x=34/57.3;cam.position.set(o.x+Math.sin(x)*d,HE?1.2:4,o.z+Math.cos(x)*d);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(o.x,HE?.85:2.9,o.z);return true}}''',[bi,fm])
        for c,(k,w,s,TA,TB) in enumerate(C):
            for j in range(4):
                if fm<0: g.evaluate('''([k,q])=>{const R=__t.p.rig,G=R.k.root.parent;G.position.set(0,0,0);G.rotation.set(0,0,0);R.pose('idle',99);for(let i=0;i<60;i++)R.update(1/120,{look:0,ground:true});R.pose(k,20);for(let i=0;i<Math.round(q*240);i++)R.update(1/240,{look:0,ground:true});__t.cam(1);__t.draw()}''',[k,TA[j]])
                else: g.evaluate('''([w,s,q])=>{const r=__t.b.rig;r.pose('idle',99);for(let i=0;i<40;i++)r.update(1/60,{});r.pose(w,20);for(let i=0;i<(q<0?-q:.75)*120;i++)r.update(1/120,{});if(q>0){r.pose(s,20);for(let i=0;i<Math.round(q*240);i++)r.update(1/240,{})}F0();__t.b.g.position.copy(__t.b.pos);__t.b.g.rotation.y=0;__t.cam(1);__t.draw()}''',[w,s,TB[j]])
                g.screenshot(path='/tmp/_n.jpg',type='jpeg',quality=92); I.paste(Image.open('/tmp/_n.jpg').convert('RGB').resize((S,S)),(130+(c*4+j)*S,row*S))
        D.multiline_text((8,row*S+120),nm,font=ft,fill='white'); g.close()
I.save('film/kenfuri_kurabe.png')
