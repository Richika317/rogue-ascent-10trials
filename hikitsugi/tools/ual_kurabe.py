# 手本(Quaternius CC0)・アストラルに仮で当てはめ・今のアストラル を 横に並べた動画。python3 ual_kurabe.py 出力.mp4 "手本ファイル/動き/今の動き/角度;.." [絵だけ=コマ番号,..]
import sys,io,re,subprocess,os
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
O,L=sys.argv[1:3];PIC=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None;S=480
src=open('/home/claude/kata_dump.py').read();exec(re.search(r'^N=.*$',src,re.M).group(0));exec(src[src.index("W={'立ち'"):src.index("if len(sys.argv)>4")]);FO=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',21)
SETUP='''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);window.CA=0;const scn=(()=>{let r=t.p.rig.k.root;while(r.parent)r=r.parent;return r})();const BS=new Set(scn.children);window.__cv=(c,p)=>{for(const o of scn.children)if(!BS.has(o))o.visible=false;{let r=t.b.rig?.k.root||t.b.k.root;while(r.parent&&r.parent!==scn)r=r.parent;r.visible=false}const a=p.yaw+CA*Math.PI/180,DD=3.5;c.fov=38;c.updateProjectionMatrix();c.position.set(p.pos.x+Math.sin(a)*DD,p.pos.y*.8+1.3,p.pos.z+Math.cos(a)*DD);c.lookAt(p.pos.x,p.pos.y*.8+.85,p.pos.z);return true};
window.key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));window.HU=(z,n)=>{const p=t.p;p.inv=0;p.koT=n>20?0:9;p.sh=0;window.SAFE=0;t.hurt(n,{x:0,z:p.pos.z+z})};
window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,window.BZ??60);if(window.SAFE)t.p.inv=9;t.p.hp=Math.max(30,t.p.hp);t.step(1/60)};
window.M=await import('./out_ual.js');const T=await import('three');window.RF={};for(const f of ['ual1','ual2'])RF[f]=await M.ref(f);window.SU={ual1:await M.setup(RF.ual1),ual2:await M.setup(RF.ual2)};
const cp=t.p.rig.k.cape,o=cp.step;window.AP=null;cp.step=function(...a){if(AP){const r=RF[AP.f];r.at(AP.n,AP.t);M.put(r,SU[AP.f],t.p)}return o.apply(this,a)};
// 人形
const rr=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}),sc=new T.Scene();rr.setSize(480,480);rr.shadowMap.enabled=true;rr.domElement.style.cssText='position:fixed;left:0;top:0;z-index:99999;display:none';document.body.append(rr.domElement);sc.background=new T.Color('#6f86a8');sc.add(new T.HemisphereLight('#ffffff','#667',2.2));const dl=new T.DirectionalLight('#fff',2.4);dl.position.set(2,5,3);dl.castShadow=true;sc.add(dl,dl.target);const fl=new T.Mesh(new T.PlaneGeometry(60,60).rotateX(-Math.PI/2),new T.MeshStandardMaterial({color:'#8b9a7c'}));fl.receiveShadow=true;sc.add(fl,new T.GridHelper(60,60,'#5c6b50','#74845f'));
const cm=new T.PerspectiveCamera(38,1,.1,90),sw=new T.Mesh(new T.BoxGeometry(.05,1.0,.014).translate(0,.52,0),new T.MeshStandardMaterial({color:'#dfe8ff',metalness:.3,roughness:.4})),gd=new T.Mesh(new T.BoxGeometry(.2,.03,.04).translate(0,.06,0),new T.MeshStandardMaterial({color:'#c9a24a'}));sw.add(gd);sw.castShadow=true;sc.add(sw);
for(const f in RF){RF[f].s.traverse(o=>{if(o.isMesh)o.castShadow=true})}
window.ningyo=(f,n,t,ca)=>{for(const g in RF)sc.remove(RF[g].s);const r=RF[f];sc.add(r.s);r.at(n,t);const w=k=>r.n[k].getWorldPosition(new T.Vector3()),i=w('index_01_r'),p=w('pinky_01_r'),h=w('hand_r'),m=w('middle_01_r');sw.position.copy(h).lerp(m,.9);sw.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),i.sub(p).normalize());
 const q=w('root'),k=1/SU[f].sc,a=ca*Math.PI/180,D=3.5*k;cm.position.set(q.x+Math.sin(a)*D,1.3*k,q.z+Math.cos(a)*D);cm.lookAt(q.x,.85*k,q.z);dl.target.position.copy(q);dl.position.set(q.x+2,5,q.z+3);sw.visible=/Sword/.test(n);rr.render(sc,cm);rr.domElement.style.display='block'};window.ningyoOff=()=>rr.domElement.style.display='none'}'''
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("globalThis.HITO=1;globalThis.ME=1;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt{display:none!important}');g.evaluate(SETUP)
    def shot(): return Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).convert('RGB')
    ff=None if PIC else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{S*3+8}x{S}','-r','30','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',O],stdin=subprocess.PIPE);ROW=[]
    RESET="a=>{const t=__t,p=t.p;AP=null;CA=a;for(const k of 'wasdk')key(k,0);window.BZ=60;window.SAFE=1;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}"
    for q in L.split(';'):
        f,n,w,a=q.split('/')[:4];r0=int(q.split('/')[4]) if q.count('/')>3 else 0;a=int(a);D=g.evaluate("([f,n])=>RF[f].A[n].duration",[f,n]);NF=int(D*60)+10;_,N2,ev=W[w];N2=min(N2-r0,int(NF*1.0)) if r0 else N2;T=max(NF,min(N2,NF+40));FR=range(0,T,2) if not PIC else PIC;C=[[],[],[]]
        for t in FR: g.evaluate("([f,n,t,a])=>ningyo(f,n,t,a)",[f,n,min(t,NF)/60,a]);C[0].append(shot())
        g.evaluate("()=>ningyoOff()");g.evaluate(RESET,a);g.evaluate("([f,n])=>{AP={f,n,t:0};for(let i=0;i<20;i++)G()}",[f,n]);FS=set(FR)
        for t in range(max(FR)+1):
            g.evaluate("t=>{AP.t=t/60;const r=RF[AP.f];r.at(AP.n,AP.t);__t.p.pos.z=-16+r.n.root.getWorldPosition(__t.p.pos.clone()).z*SU[AP.f].sc;__t.p.v.set(0,0,0);__t.p.yaw=0;G()}",min(t,NF))
            if t in FS: g.evaluate("()=>__t.draw()");C[1].append(shot())
        g.evaluate(RESET,a)
        for t in range(max(FR)+1+r0):
            if t in ev: g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+ev[t]+"}")
            g.evaluate("()=>G()")
            if t-r0 in FS: g.evaluate("()=>__t.draw()");C[2].append(shot())
        fr=[]
        for i in range(len(C[0])):
            o=Image.new('RGB',(S*3+8,S),'white')
            for k,l in enumerate(('手本の人形: '+n,'アストラルに仮で当てはめ','今のアストラル: '+w)): o.paste(C[k][i],(k*(S+4),0));ImageDraw.Draw(o).text((k*(S+4)+8,6),l,font=FO,fill='#fff',stroke_width=3,stroke_fill='#000')
            fr.append(o)
        if PIC: ROW+=fr
        else:
            for o in fr: ff.stdin.write(o.tobytes())
            for o in fr:                         # もう1回 半分の速さで
                ff.stdin.write(o.tobytes());ff.stdin.write(o.tobytes())
        print(q,len(fr),flush=True)
    b.close()
if PIC:
    o=Image.new('RGB',(ROW[0].width,S*len(ROW)));[o.paste(x,(0,i*S)) for i,x in enumerate(ROW)];o.save(O)
else: ff.stdin.close();ff.wait()
