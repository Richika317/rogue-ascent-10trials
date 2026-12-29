# 全ボスの歩きのチェック: python3 boss_check.py PORT [番号,…] → 足のすべり・関節のカクつき・ループ
import sys,json,math,numpy as np
from playwright.sync_api import sync_playwright as P
PORT=sys.argv[1]; IDS=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else list(range(10)); OUT=sys.argv[3] if len(sys.argv)>3 else '/tmp/boss_check.json'
JS='''async([lv,form])=>{const t=__t;t.hold(true);await t.begin(lv);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const THREE=await import('three');if(form&&t.b.forms&&t.b.forms[form-1])t.form(form);
const b=t.b,p=t.p,R=b.rig,N=b.k.nodes,Q=()=>new THREE.Quaternion(),V=()=>new THREE.Vector3();const bones=Object.keys(N).filter(n=>N[n]&&N[n].isObject3D&&N[n].parent);
const F=[];b.gen=null;b.ax=[];b.pos.set(0,0,-17);for(let k=0;k<200;k++){b.gen=null;b.wait=99;b.axw=99;b.ax=[];b.nextUlt=false;b.ultT=0;b.stun=0;b.broken=0;p.inv=9;p.pos.set(0,0,b.pos.z+b.radius+9.3);p.v.set(0,0,0);b.yaw=0;if(b.pos.z>16)b.pos.z=16;t.step(1/60);if(k<50)continue;
 b.g.updateMatrixWorld(true);const o={z:b.pos.z,sp:b.speed,W:{},L:{}};for(const n of bones){const v=V();N[n].getWorldPosition(v);o.W[n]=v.toArray().map(x=>+x.toFixed(4));o.L[n]=N[n].quaternion.toArray().map(x=>+x.toFixed(5))}F.push(o)}
return {name:b.def.name,id:b.k.id,forms:(b.forms||[]).length,hov:!!R.set?.hov,F}}'''
def ang(a): return np.degrees(2*np.arccos(np.abs((a[1:]*a[:-1]).sum(1)).clip(0,1)))
RES={}
with P() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for lv in IDS:
        form=0
        while True:
            g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
            g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
            g.goto(f'http://localhost:{PORT}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); r=g.evaluate(JS,[lv,form]); g.close(); F=r['F']; key=f"{lv}{'abc'[form]}"
            W={n:np.array([x['W'][n] for x in F]) for n in F[0]['W']}; L={n:np.array([x['L'][n] for x in F]) for n in F[0]['L']}
            feet=[n for n in W if n.lower().startswith(('foot','ankle','paw','toe','hoof'))] ; sl={}
            for n in feet:
                a=W[n]; lo=a[:,1].min(); on=a[:,1]<lo+max(.03,.12*np.ptp(a[:,1])); d=np.linalg.norm(np.diff(a[:,[0,2]],axis=0),axis=1); m=on[1:]&on[:-1]; R=[];c=0
                for i in range(len(d)):
                    if m[i]: c+=d[i]
                    elif c: R.append(c);c=0
                sl[n]=[round(float(np.mean(R) if R else (c or 0))*100,1),round(float(on.mean()*100)),round(float(np.ptp(a[:,1])*100))]
            jk=sorted(((n,round(float(np.abs(np.diff(ang(q))).max()),1),round(float(ang(q).max()),1)) for n,q in L.items()),key=lambda e:-e[1])[:5]
            RES[key]=dict(name=r['name'],speed=round(float(np.mean([x['sp'] for x in F])),2),hov=r['hov'],slip=sl,jerk=jk)
            print(key,r['name'],'速さ',RES[key]['speed'],'浮く' if r['hov'] else '','| すべりcm,接地%,上下cm',sl,'| カクつき',jk,'| forms',r['forms'],flush=True)
            json.dump(F,open(f'/tmp/bw_{key}.json','w'))
            form+=1
            if form>r['forms']: break
    b.close()
json.dump(RES,open(OUT,'w'),ensure_ascii=False)
