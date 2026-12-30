# 足(と手)の がくがくを測る: python3 gakugaku.py [PORT] [技,…] [-v]   1コマごとの 速さの変わり方(cm/コマ²)と ひざの曲がりの ぎざぎざ
from playwright.sync_api import sync_playwright as P
import sys,numpy as np
PORT=sys.argv[1] if len(sys.argv)>1 else '8123';WZ=(sys.argv[2] if len(sys.argv)>2 else 'idle,re,ct,sa,im,kuchu,hashi,guard').split(',');V=len(sys.argv)>3
B=['hips','up','legR','shinR','footR','legL','shinL','footL','handR','handL']
JS={'idle':("window.BZ=60",120),'re':("window.BZ=60;window.PR=[0,14,40,62]",140),'re1':("window.BZ=60;window.PR=[0]",70),'re2':("window.BZ=60;window.PR=[0,14]",80),'re3':("window.BZ=60;window.PR=[0,14,40]",110),'reb':("window.BZ=0;p.pos.set(0,0,-7);window.PR=[0,14,40,62]",140),'ct':("window.BZ=0;p.pos.set(0,0,-7);p.ctr=1.2;press('atk')",80),'sa':("window.BZ=0;p.pos.set(0,0,-7);p.cdA=0;press('skA')",120),'im':("window.BZ=0;p.pos.set(0,0,-7);p.gauge=100;p.formT=0;press('form')",330),'kuchu':("window.BZ=60;window.PR=[12,24,46];press('jump')",110)}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async(B)=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,window.BZ??60);t.step(1/60)};
    window.SM=n=>{const p=t.p,V=p.pos.constructor,R=p.rig,o=[];for(let i=0;i<n;i++){if(window.PR&&window.PR.includes(i))t.press('atk');G();R.k.root.parent.updateMatrixWorld(true);o.push([R.name,B.map(n=>R.n[n].getWorldPosition(new V()).toArray()),p.pos.toArray(),p.yaw])}return o}}''',B)
    import os
    g.evaluate(os.environ.get('JSX','0'))
    D={}
    for w in WZ:
        if w not in JS: continue
        g.evaluate("()=>{const p=__t.p;window.PR=[];window.BZ=60;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}")
        g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+JS[w][0]+"}");D[w]=g.evaluate(f'()=>SM({JS[w][1]})')
    b.close()
N=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
for w,d in D.items():
    X=np.array([f[1] for f in d])*100;nm=[f[0] for f in d];ix={n:i for i,n in enumerate(B)};print('====',w)
    for S,j in (('L','左'),('R','右')):
        kn=X[:,ix['shin'+S]];an=X[:,ix['foot'+S]];hp=X[:,ix['leg'+S]]
        be=np.degrees(np.arccos(np.clip((N(kn-hp)*N(an-kn)).sum(-1),-1,1)))
        out=[]
        for n,P_ in (('ひざ',kn),('足首',an)):
            v=np.diff(P_,axis=0);s=np.linalg.norm(v,axis=1)
            # がくがく= 続く2コマで 向きが 逆もどり(cos<-.2) して、どちらも 1.0cm より動く
            c=(N(v[1:])*N(v[:-1])).sum(-1);bad=[i+1 for i in range(len(c)) if c[i]<-.2 and s[i]>.8 and s[i+1]>.8];a=np.linalg.norm(np.diff(v,axis=0),axis=1);big=[i+1 for i in range(len(a)) if a[i]>14]
            out.append(f'{n}: 行ったり来たり {len(bad)}回 {bad} / 急に動く {[(i,nm[i],round(float(a[i-1]))) for i in big]}')
        db=np.diff(be);fl=[i+1 for i in range(len(db)-1) if db[i]*db[i+1]<0 and min(abs(db[i]),abs(db[i+1]))>3]
        print(j,' | '.join(out),'| ひざの曲がり ぎざぎざ',[(i,nm[i],round(float(db[i-1])),round(float(db[i]))) for i in fl])
        pop=[(i,nm[i],n,round(float(P_[i,1]-(P_[i-1,1]+P_[i+1,1])/2),1)) for n,P_ in(('ひざ',kn),('足首',an)) for i in range(1,len(d)-1) if abs(P_[i,1]-(P_[i-1,1]+P_[i+1,1])/2)>1.8 and (P_[i,1]-P_[i-1,1])*(P_[i+1,1]-P_[i,1])<0]
        zz=np.diff(an[:,[0,2]],axis=0);sv=np.linalg.norm(zz,axis=1);st=[i for i in range(1,len(sv)-1) if sv[i]<.35*min(sv[i-1],sv[i+1]) and min(sv[i-1],sv[i+1])>2]
        print(' ',j,'★1コマはね(上下cm)',pop,'★止まる・動くの くり返し',[(i,nm[i]) for i in st])
        if V:
            for i in range(len(d)): print(i,nm[i],j,'ひざ',*(X[i,ix['shin'+S]]).round(0).astype(int),'足首',*an[i].round(0).astype(int),'曲',int(be[i]),'腰',*X[i,0].round(0).astype(int),'体',*(np.array(d[i][2])*100).round(0).astype(int))
