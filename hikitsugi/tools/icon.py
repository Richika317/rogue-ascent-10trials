# ゲームのアイコン: アストラルの3Dモデルの顔を ゲームと同じ描き方で写す: python3 icon.py [向き(度)] → /tmp/icon_raw.png
import sys,os
from playwright.sync_api import sync_playwright as P
YAW=float(sys.argv[1]) if len(sys.argv)>1 else 22; OUT=sys.argv[2] if len(sys.argv)>2 else '/tmp/icon_raw.png'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=1536,height=1536));g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+os.environ.get('CH','astral')+"',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:'+os.environ.get('PORT','8123')+'/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='body>*:not(canvas):not(:has(canvas)){display:none!important}#hud,#res,#banner,#pop{display:none!important}')
    r=g.evaluate('''async(YAW)=>{const FULL=%FULL%,FV=FULL?46:13.6;const THREE=await import('three');const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,R=p.rig;
    for(let i=0;i<150;i++){const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);p.fkT=0;t.step(1/60)}
    const root=R.k.root.parent;let sc=root;while(sc.parent)sc=sc.parent;const L=new Set();root.traverse(o=>L.add(o));let a=root;while(a){L.add(a);a=a.parent}
    sc.traverse(o=>{if((o.isMesh||o.isPoints||o.isSprite||o.isLine)&&!L.has(o))o.visible=false});sc.fog=null;
    const H=new THREE.Vector3();R.n.head.getWorldPosition(H);const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d');let q=x.createRadialGradient(512,470,40,512,512,720);q.addColorStop(0,'#5a8fe0');q.addColorStop(.38,'#1f3f92');q.addColorStop(1,'#070b26');x.fillStyle=q;x.fillRect(0,0,1024,1024);
    x.translate(512,470);x.globalAlpha=.16;x.fillStyle='#ffd98a';for(let i=0;i<16;i++){x.rotate(Math.PI/8);x.beginPath();x.moveTo(0,0);x.lineTo(-38,-1100);x.lineTo(38,-1100);x.fill()}x.globalAlpha=1;
    const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:tx,toneMapped:false,fog:false,depthWrite:false}));m.renderOrder=-99;sc.add(m);
    window.__cv=(cam)=>{const A=(p.yaw+YAW*Math.PI/180),d=2.15,y=H.y+(FULL?-.55:.115);cam.position.set(H.x+Math.sin(A)*d,y+.02,H.z+Math.cos(A)*d);cam.fov=FV;cam.updateProjectionMatrix();const sx=.03;cam.position.x+=Math.cos(A)*sx;cam.position.z-=Math.sin(A)*sx;cam.lookAt(H.x+Math.cos(A)*sx,y,H.z-Math.sin(A)*sx);m.position.set(H.x-Math.sin(A)*1.6,y,H.z-Math.cos(A)*1.6);m.quaternion.copy(cam.quaternion);const s=2*(d+1.6)*Math.tan(FV*Math.PI/360)*1.06;m.scale.set(s,s,1);return true};
    if(%CLAY%){sc.add(new THREE.HemisphereLight('#ffffff','#5a5560',1.1));const dl=new THREE.DirectionalLight('#ffffff',2.6);dl.position.set(H.x+Math.sin(p.yaw-.7)*4,H.y+3,H.z+Math.cos(p.yaw-.7)*4);dl.target.position.copy(H);sc.add(dl,dl.target);const cm=new THREE.MeshStandardMaterial({color:'#b9b2ac',roughness:.75,side:THREE.DoubleSide});root.traverse(o=>{if(!o.isMesh)return;const k=o.material.userData&&o.material.userData.kind;if(k)o.material=cm;else o.visible=false})}
    t.cam(1);t.draw();t.draw();return [H.toArray(),Object.keys(R.k.mood||{}).join()]}'''.replace('%FULL%',os.environ.get('FULL','0')).replace('%CLAY%',os.environ.get('CLAY','0')),YAW);print(r);g.screenshot(path=OUT);b.close()
