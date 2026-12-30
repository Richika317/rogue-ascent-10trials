# 動きの つなぎ目で 体が1コマで とばないかを測る: python3 tobi.py PORT キャラ   (やられ・吹き飛び・起き上がり→走る/よける/切る, 癒し, 負け)。 1コマの動き(cm, 体の場所をのぞく)の大きいものを出す
import sys
from playwright.sync_api import sync_playwright as P
PORT,CH=sys.argv[1:3]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    print(g.evaluate('''async()=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,out=[];
    const G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,60);t.step(1/60)};const N=['hips','head','handL','handR','footL','footR','shinL','shinR'];
    const go=(nm,st,key,at,n)=>{for(let i=0;i<50;i++)G();p.pos.set(0,0,0);p.v.set(0,0,0);p.yaw=0;p.hp=p.max;p.mp=100;p.inv=0;p.koT=nm==='hurt'?9:0;p.sh=0;for(let i=0;i<20;i++)G();p.inv=0;st();let last=null,mx={},pr='',ymin=9;for(let f=0;f<n;f++){if(at&&at(f))key();G();const g=p.rig.k.root.parent;g.updateMatrixWorld(true);const c={};for(const k of N){const v=p.rig.n[k].getWorldPosition(new T.Vector3());ymin=Math.min(ymin,v.y);c[k]=v.sub(p.pos)}if(last)for(const k of N){const d=c[k].distanceTo(last[k])*100;if(d>(mx[k]?.[0]||0))mx[k]=[d,f,pr+'>'+p.rig.name]}last=c;pr=p.rig.name}out.push(nm+' 一番低い関節 '+(ymin*100).toFixed(1)+'cm  '+N.map(k=>k+' '+mx[k][0].toFixed(0)+'cm@'+mx[k][1]+'('+mx[k][2]+')').join('  '))};
    const H=(d,k)=>()=>{p.koT=k;t.hurt(d,{x:0,z:4})},no=()=>{};
    go('hurt',H(8,9),no,null,60);go('hurt',H(8,9),()=>t.press('dodge'),f=>f===16,60);go('blow',H(60,0),no,null,150);go('blow',H(60,0),()=>t.press('dodge'),f=>p.rig.name==='rise'||p.rig.name==='lie2'&&f%4===0,150);go('blow',H(60,0),()=>t.press('atk'),f=>p.rig.name==='lie2'||p.rig.name==='rise',150);
    go('heal',()=>{p.hp=30;t.press('heal')},no,null,80);return out.join('\\n')}'''))
    b.close()
