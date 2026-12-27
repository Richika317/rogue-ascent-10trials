# 走っている時/空中/ふつう に勝った時, ポーズ中の足の動きを測る + 絵
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
C=Image.new('RGB',(2100,1200)); row=0
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin','iya','tempesta'):
        for how in ('走り','ジャンプ','立ち'):
            g=b.new_page(viewport=dict(width=300,height=300)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
            r=g.evaluate('''async how=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const calm=()=>{const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];t.p.inv=9};
              if(how!=='立ち')dispatchEvent(new KeyboardEvent('keydown',{code:'KeyD'}));for(let i=0;i<50;i++){calm();t.step(1/60)}if(how==='ジャンプ'){t.press('jump');for(let i=0;i<14;i++){calm();t.step(1/60)}}
              const s0=t.p.sp.toFixed(1)+t.p.rig.name;window.__cv=c=>{const q=t.p.pos,y=t.p.yaw+.5;c.position.set(q.x+Math.sin(y)*3.6,1.2,q.z+Math.cos(y)*3.6);c.fov=36;c.updateProjectionMatrix();c.lookAt(q.x,.8,q.z);return true};
              t.b.hp=1;t.hit?.(9e5);if(t.s.mode==='fight')(t.win||(()=>{}))();return[s0,t.s.mode]}''',how)
            if r[1]!='win': print('勝てない',r,g.evaluate('Object.keys(__t).join()')); sys.exit()
            m=g.evaluate('''()=>{const t=__t,n=t.p.rig.k.nodes,o=[],V=t.p.pos.constructor;let l=null,mv=0,names=[];window.step1=()=>{t.step(1/60)};for(let i=0;i<0;i++);window.meas=k=>{let s=0;for(let i=0;i<k;i++){t.step(1/60);const a=['footR','footL'].map(f=>n[f].getWorldPosition(new V()));if(l)s+=a[0].distanceTo(l[0])+a[1].distanceTo(l[1]);l=a;if(names.at(-1)!==t.p.rig.name)names.push(t.p.rig.name)}t.cam(1);t.draw();return[+(s/k*60).toFixed(2),t.p.sp.toFixed(1),names.join('>')]}}''')
            out=[]
            for i,k in enumerate((6,14,30,40,30,30,20)):
                out.append(g.evaluate('k=>meas(k)',k))
                if ch in('astral','elfin') and how!='立ち': C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(i*300,row*300))
            if ch in('astral','elfin') and how!='立ち': row+=1
            print(ch,how,r[0],'足の速さ m/秒',[o[0] for o in out],out[-1][1:]); g.close()
C.save(sys.argv[1])
