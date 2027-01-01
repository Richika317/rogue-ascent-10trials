# 一撃を 1/240秒きざみで測る: 手・剣先の場所(体から見た), 刃すじ(刃の向きと 動く向きの角度: 0=きれいに切れる 90=腹で たたく), 前腕のねじれ, 手首の曲がり, 剣先の速さ。python3 k1_hakaru.py 型 [港]
import sys,json
STEP=2
from playwright.sync_api import sync_playwright as P
N=sys.argv[1];PORT=sys.argv[2] if len(sys.argv)>2 else '8123';FL=sys.argv[3] if len(sys.argv)>3 else ''
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',e))
    g.add_init_script(FL+";globalThis.TKD=1;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,q:1,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    R=g.evaluate('''async()=>{const t=__t,T=await import('three');t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,N=p.rig.k.nodes,Q=p.rig.k.q;const G=d=>{t.b.wait=99;t.b.gen=null;t.b.pos.set(0,0,60);p.inv=9;t.step(d)};for(let i=0;i<60;i++)G(1/60);p.pos.set(0,0,-10);p.yaw=0;for(let i=0;i<60;i++)G(1/60);
const V=(n,x,y,z)=>N[n].localToWorld(new T.Vector3(x||0,y||0,z||0)),out=[];let lt=null;t.press('atk');for(let i=0;i<40*4;i++){G(1/240);N.weaponR.updateWorldMatrix(true,true);const o=p.pos,tip=V('weaponR',0,0,1.1).sub(o),gr=V('weaponR',0,0,.1).sub(o),W=N.weaponR.getWorldQuaternion(new T.Quaternion()),ex=new T.Vector3(1,0,0).applyQuaternion(W),ey=new T.Vector3(0,1,0).applyQuaternion(W);
 const S=V('armR').sub(o),E=V('foreR').sub(o),H=V('handR').sub(o),K=V('palmR').sub(o);const up=E.clone().sub(S).normalize(),fo=H.clone().sub(E).normalize(),ha=K.clone().sub(H).normalize();
 // 前腕の骨の ねじれ: 休みとの差の 軸まわり
 const q=Q.foreR.p?N.foreR.quaternion.clone():null,re=Q.foreR.p.clone().multiply(Q.foreR.q);let tw=0;{const d=re.clone().invert().multiply(N.foreR.quaternion),ax=N.handR.position.clone().normalize(),pr=ax.x*d.x+ax.y*d.y+ax.z*d.z;tw=2*Math.atan2(pr,d.w)*180/Math.PI;if(tw>180)tw-=360;if(tw<-180)tw+=360}
 const v=lt?tip.clone().sub(lt).multiplyScalar(240):new T.Vector3();lt=tip.clone();const bl=tip.clone().sub(gr).normalize(),vp=v.clone().addScaledVector(bl,-v.dot(bl));const f=x=>x.toArray().map(a=>+a.toFixed(2));
 const r=p.yaw;out.push({t:i/4,tip:f(tip),hand:f(H),el:f(E),sh:f(S),sp:+v.length().toFixed(1),x:vp.length()>1?+(Math.acos(Math.min(1,Math.abs(vp.clone().normalize().dot(ex))))*180/Math.PI).toFixed(0):-1,y:vp.length()>1?+(Math.acos(Math.min(1,Math.abs(vp.clone().normalize().dot(ey))))*180/Math.PI).toFixed(0):-1,tw:+tw.toFixed(0),eb:+(180-up.angleTo(fo)*180/Math.PI).toFixed(0),wr:+(fo.angleTo(ha)*180/Math.PI).toFixed(0),ph:p.rig._tkd?p.rig._tkd.map(a=>+a.toFixed(0)).join('/'):'',fa:p.rig._tk?+((p.rig._tk.fa||0)*57.3).toFixed(0):0,hi:p.rig._hi?+(p.rig._hi.R.a*57.3).toFixed(0):0,hr:(()=>{const a=N.foreR.getWorldQuaternion(new T.Quaternion()).invert().multiply(N.handR.getWorldQuaternion(new T.Quaternion()));const g=window.__h0||a;window.__h0=a;return +(g.angleTo(a)*180/Math.PI).toFixed(1)})(),ct:p.rig.clip?+p.rig.clip.t.toFixed(3):0,ba:+(fo.angleTo(bl)*180/Math.PI).toFixed(0)})}return out}''')
    print(' コマ  剣先(左右,高さ,前後)   手(左右,高さ,前後)   ひじ角 手首 前腕と剣 前腕ねじれ 速さ 刃すじx y')
    acc=0
    for r in R[0:64]:
        acc+=r['hr']
        for q_ in ('eb','wr','ba','tw','x','y'): r[q_]=int(r[q_])
        if (r['t']*4)%STEP==0:
            r['hr']=round(acc,1);acc=0;print(f"{r['t']:5.1f} {str(r['tip']):22s} {str(r['hand']):22s} {r['eb']:4d} {r['wr']:4d} {r['ba']:4d} {r['tw']:5d} {r['sp']:6.1f} {r['x']:4d} {r['y']:4d}  {r['ct']:.3f} 返し[手首元/元/al/ph/t]{r['ph']} 手首の動き{r['hr']} fa{r['fa']} hito{r['hi']}")
    b.close()
