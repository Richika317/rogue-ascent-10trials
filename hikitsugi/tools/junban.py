# 力の伝わる順番を測る: 腰→胸→上腕→ひじ→手首→剣先 の「一番速い時刻」と、体重の移動。 python3 junban.py [PORT] [技,…]   技= k1 k2 k3 k4 ct imC
from playwright.sync_api import sync_playwright as P
import sys,numpy as np,json,os
PORT=sys.argv[1] if len(sys.argv)>1 else '8123';WZ=(sys.argv[2] if len(sys.argv)>2 else 'k1,k2,k3,k4,ct').split(',')
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
    window.SM=(ms)=>{const b=t.b,p=t.p,V=p.pos.constructor,R=p.rig,Q=R.n.hips.quaternion.constructor;const G=dt=>{b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,window.BZ??60);t.step(dt)};window.G=G;const w=n=>R.n[n].getWorldPosition(new V()).toArray(),q=n=>R.n[n].getWorldQuaternion(new Q()).toArray();const o=[];for(let i=0;i<ms*240/1000;i++){if(window.PR&&window.PR.length&&i/240>=window.PR[0]){t.press('atk');window.PR.shift()}G(1/240);R.k.root.parent.updateMatrixWorld(true);o.push([i/240,R.name,p.pos.toArray(),q('hips'),q('up'),w('hips'),w('armR'),w('foreR'),w('handR'),R.n.weaponR.localToWorld(new V(0,0,.8)).toArray(),R.n.weaponR.getWorldPosition(new V()).toArray(),w('footR'),w('footL'),w('head')])}return o}}''')
    def go(js,ms): 
        g.evaluate("()=>{const p=__t.p;window.PR=[];if(!window.G)SM(10);for(let i=0;i<120;i++)G(1/60);p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G(1/60)}");g.evaluate(js);return g.evaluate(f'()=>SM({ms})')
    D={}
    if 'ct' in WZ: D['ct']=go("()=>{window.BZ=0;__t.p.pos.set(0,0,-7);__t.p.ctr=1.2;__t.press('atk')}",600)
    if any(k!='ct' for k in WZ): D['re']=go("()=>{window.BZ=60;window.PR=[0,.233,.667,1.033]}",2300)
    b.close()
from scipy.spatial.transform import Rotation as R
from scipy.ndimage import gaussian_filter1d as gf
def fwd(q): v=R.from_quat(q).apply([0,0,1]);return np.degrees(np.unwrap(np.arctan2(v[:,0],v[:,2])))
U=lambda a:a/np.linalg.norm(a,axis=1,keepdims=True)
an=lambda a,b:np.degrees(np.arccos((U(a)*U(b)).sum(1).clip(-1,1)))
dirsp=lambda a:np.r_[0,np.degrees(np.arccos((U(a)[1:]*U(a)[:-1]).sum(1).clip(-1,1)))*240]
for k in WZ:
    r=D['ct'] if k=='ct' else D['re'];I=[i for i,x in enumerate(r) if x[1]==k]
    if not I: print(k,'出ていない',sorted({x[1] for x in r}));continue
    r=r[I[0]:I[-1]+1];t=np.arange(len(r))/240;c=lambda j:np.array([x[j] for x in r])
    hy,cy=fwd(c(3)),fwd(c(4));S,E,H,TP,GP=c(6),c(7),c(8),c(9),c(10);ch=R.from_quat(c(4)).inv()
    el=180-an(E-S,H-E);up=ch.apply(E-S);bl=TP-GP;fo=H-E;lag=an(bl,fo)
    sp=np.r_[0,np.linalg.norm(np.diff(TP,axis=0),axis=1)*240];sp=gf(sp,1.5);pk=int(sp[14:].argmax())+14;a,z=max(0,pk-36),min(len(t)-1,pk+36);w=slice(a,z+1)
    def pt(v): v=np.abs(gf(v,1.5));i=a+int(v[w].argmax());return (t[i]-t[pk])*1000,v[i]
    P_=[('腰の回り',*pt(np.gradient(hy)*240)),('胸の回り',*pt(np.gradient(cy)*240)),('胸の中での上腕',*pt(dirsp(up))),('ひじの伸び',*pt(np.gradient(el)*240)),('前腕と剣の角',*pt(np.gradient(lag)*240))]
    ft=(c(11)+c(12))/2;fw=(c(5)-ft)[:,2];rel=c(5)[:,2]-c(5)[a,2]
    print(f'{k} 剣先 最高{sp[pk]:.0f}m/秒 (始まって{t[pk]:.3f}秒)');print('   一番速い時刻(剣先より ms, −=先):',' / '.join(f'{n} {ms:+.0f}ms {v:.0f}度/秒' for n,ms,v in P_))
    q=[max(0,pk-int(x*.24)) for x in (120,80,50,30,15,0)]+[min(len(t)-1,pk+int(x*.24)) for x in (20,50,120)]
    for nm,v,f in(('腰の向き',hy-hy[0],0),('胸-腰',cy-hy-(cy-hy)[0],0),('ひじの角',el,0),('前腕と剣',lag,0),('剣先 m/秒',sp,0),('腰の前後cm(足の真ん中から)',fw*100,0),('腰の高さcm',c(5)[:,1]*100,0),('前へ進む cm',rel*100,0)): print('   %-14s'%nm,' '.join('%5.0f'%v[i] for i in q))
print('   (並び: 剣先が一番速い時の 120 80 50 30 15 0ms前 | 20 50 120ms後)')
