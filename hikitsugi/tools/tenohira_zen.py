# 右の手のひらの向きと 手首の返り。python3 tenohira.py 港 [絵.png]
# 手のひら: 上=+(上向き) 内=+(自分の左=内側)  こぶし先=こぶしの骨が剣の進む向きを向く(+1=先に進む)
# 曲げ: +は手のひら側(内側)へ曲がる  -は甲側へ反る   小指側: +は小指側へ倒れる(振りぬき)  親指側=-
import sys,io
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
PORT=sys.argv[1];OUT=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else None;K1=len(sys.argv)>3;PIC=[3,7,8,9,10,11,13,17, 22,24,26,30, 46,48,50,54, 84,86,88,92];S=300
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',e))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,q:1,tut:1}))");g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt,#tips{display:none!important}')
    g.evaluate('''async()=>{const t=__t,T=await import('three');t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,N=p.rig.k.nodes;let SC=p.rig.k.root;while(SC.parent)SC=SC.parent;const KP=new Set(SC.children);for(const o of SC.children)if(o.isPoints||o.geometry?.attributes?.iP||o.geometry?.attributes?.w)o.material.visible=false;
const G=()=>{t.b.wait=99;t.b.gen=null;t.b.pos.set(0,0,60);p.inv=9;t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.yaw=0;for(let i=0;i<60;i++)G();const W=n=>N[n].getWorldPosition(new T.Vector3());let lt=null;
window.M=i=>{const e=(window.EV||{})[i];if(e){p.mp=100;p.cd&&Object.keys(p.cd).forEach(k=>p.cd[k]=0);if(e==='ctr'){p.ctr=1.2;t.press('atk')}else t.press(e)}G();p.rig.k.root.updateWorldMatrix(true,true);const d=(a,b)=>W(b).sub(W(a)),F=d('handR','fgR21').normalize(),I=d('fgR11','fgR41').normalize();let n=F.clone().cross(I).normalize();const c=d('fgR21','fgR23');if(c.dot(n)<0)n.negate();const fo=d('foreR','handR').normalize();I.addScaledVector(F,-I.dot(F)).normalize();
 const tip=N.weaponR.localToWorld(new T.Vector3(0,0,1.1)),bl=tip.clone().sub(N.weaponR.localToWorld(new T.Vector3(0,0,.1))).normalize(),v=lt?tip.clone().sub(lt):new T.Vector3();lt=tip.clone();v.addScaledVector(bl,-v.dot(bl));const sp=v.length()*60;if(sp>1)v.normalize();const K=d('palmR','fgR22').normalize(),D=57.3,y=p.yaw,L=new T.Vector3(Math.cos(y),0,-Math.sin(y));
 const q=N.foreR.getWorldQuaternion(new T.Quaternion()).invert().multiply(N.handR.getWorldQuaternion(new T.Quaternion())),wq=window.Q0?Math.round(Q0.angleTo(q)*D):0;window.Q0=q;const pf=N.palmR.getWorldQuaternion(new T.Quaternion()),pr=window.P0?Math.round(P0.angleTo(pf)*D):0;window.P0=pf;const hp=W('palmR'),hv=window.H0?hp.clone().sub(H0):new T.Vector3();window.H0=hp;const hs=hv.length()*60;if(hs>0.5)hv.normalize();const pk=hs>1.2?+(I.dot(hv)).toFixed(2):null,mk=hs>1.2?+(K.dot(hv)).toFixed(2):null;return{pk,mk,wq,pr,i,nm:p.rig.name,up:+n.y.toFixed(2),inn:+n.dot(L).toFixed(2),fw:+n.dot(new T.Vector3(Math.sin(y),0,Math.cos(y))).toFixed(2),kn:sp>8?+K.dot(v).toFixed(2):null,fl:Math.round(Math.atan2(-fo.dot(n),fo.dot(F))*D),ul:Math.round(Math.atan2(-fo.dot(I),fo.dot(F))*D),th:+(-I.dot(bl)).toFixed(2),sp:Math.round(sp)}};
window.C=(a)=>{for(const o of SC.children)if(!KP.has(o))o.visible=false;const c=t.cm,o=W('handR');a*=Math.PI/180;c.fov=24;c.near=.05;c.updateProjectionMatrix();c.position.set(o.x+Math.sin(p.yaw+a)*1.9,o.y+.5,o.z+Math.cos(p.yaw+a)*1.9);c.lookAt(o);c.updateMatrixWorld(true);t.rd()}}''')
    import json
    for w,n,ev in (('連続攻撃',100,{0:'atk',14:'atk',40:'atk',62:'atk'}),('反撃',45,{0:'ctr'}),('空中攻撃',70,{0:'jump',12:'atk',30:'atk',46:'atk'}),('スキルA',80,{0:'skA'}),('スキルB',80,{0:'skB'})):
        g.evaluate("([ev])=>{const t=__t,p=t.p;window.EV={};for(let i=0;i<130;i++)M(-1);p.pos.set(0,0,-10);p.v.set(0,0,0);p.yaw=0;M(-1);window.EV=ev;window.H0=null}",[{str(k):v for k,v in ev.items()}])
        R=[g.evaluate('i=>M(i)',i) for i in range(n)];print('==',w)
        for nm in dict.fromkeys(r['nm'] for r in R):
            F=[r for r in R if r['nm']==nm and r['sp']>55 and r['kn'] is not None]
            if F: print(f"  {nm:6s} コマ{[r['i'] for r in F]} こぶし先{[r['kn'] for r in F]} 小指{[r['pk'] for r in F]}")
    b.close()
