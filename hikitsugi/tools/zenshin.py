# 全身の関節を 人の動ける範囲と くらべる: python3 zenshin.py [PORT] [技,…] [-v コマごと]   技= re(連続攻撃1〜4) ct(反撃) sa(トリプル) im(大技) kuchu(空中)
from playwright.sync_api import sync_playwright as P
import sys,numpy as np
PORT=sys.argv[1] if len(sys.argv)>1 else '8123';WZ=(sys.argv[2] if len(sys.argv)>2 else 're,ct,sa,im').split(',');V=sys.argv[3] if len(sys.argv)>3 else ''
B=['hips','chest','up','head','armR','foreR','handR','armL','foreL','handL','legR','shinR','footR','legL','shinL','footL']
JS={'re':("window.BZ=60;window.PR=[0,14,40,62]",125),'ct':("window.BZ=0;p.pos.set(0,0,-7);p.ctr=1.2;press('atk')",56),'sa':("window.BZ=0;p.pos.set(0,0,-7);p.cdA=0;press('skA')",110),'im':("window.BZ=0;p.pos.set(0,0,-7);p.gauge=100;p.formT=0;press('form')",330),'kuchu':("window.BZ=60;window.PR=[12,24,46];press('jump')",80)}
D={}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async(B)=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,window.BZ??60);t.step(1/60)};
    window.SM=n=>{const p=t.p,V=p.pos.constructor,R=p.rig,Q=R.n.hips.quaternion.constructor,o=[];for(let i=0;i<n;i++){if(window.PR&&window.PR.includes(i))t.press('atk');G();R.k.root.parent.updateMatrixWorld(true);o.push([R.name,p.st,p.yaw,B.map(n=>R.n[n].quaternion.toArray()),B.map(n=>R.n[n].getWorldPosition(new V()).toArray()),B.map(n=>R.n[n].getWorldQuaternion(new Q()).toArray()),p.pos.y])}return o}}''',B)
    for w in WZ:
        g.evaluate("()=>{const p=__t.p;window.PR=[];window.BZ=60;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}")
        g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+JS[w][0]+"}");D[w]=g.evaluate(f'()=>SM({JS[w][1]})')
    b.close()
from scipy.spatial.transform import Rotation as R
N=lambda v:v/max(np.linalg.norm(v),1e-9);deg=np.degrees
def tw(q,ax):   # 軸まわりの ひねり
    v=q.as_quat();return (2*deg(np.arctan2(v[:3]@ax,v[3]))+180)%360-180
YL=np.array([0,-1.,0]);X=np.array([1.,0,0]);Y=np.array([0,1.,0]);Z=np.array([0,0,1.])
# 名前: (下, 上)  physio-pedia / wikem / MIT の表。体操ではなく 剣なので 端より少し内がわ
ASHI=14 # 足の骨は 足首→つま先で 少し下向き
LIM={'首 左右':(-75,75),'首 前後(+前)':(-60,50),'胴 ひねり(腰→胸)':(-50,50),'胴 前後(+前)':(-25,50),'胴 横':(-28,28),'右肩 後ろへ':(-999,45),'左肩 後ろへ':(-999,45),'右上腕 ひねり(+内)':(-95,90),'左上腕 ひねり(+内)':(-95,90),'右ひじ':(0,145),'左ひじ':(0,145),'右手首':(0,62),'左手首':(0,62),'左前腕 ひねり':(-85,85),
 '右もも 前後(+前)':(-32,125),'左もも 前後(+前)':(-32,125),'右もも 横へ':(-22,50),'左もも 横へ':(-22,50),'右もも ひねり':(-48,52),'左もも ひねり':(-48,52),'右ひざ':(-2,150),'左ひざ':(-2,150),'右足首(+つま先下)':(-32,52),'左足首(+つま先下)':(-32,52)}
def mm(a):
    o=[];
    for i in a:
        if o and o[-1][1]==i-1: o[-1][1]=i
        else: o.append([i,i])
    return 'コマ'+','.join(str(x) if x==y else f'{x}〜{y}' for x,y in o)
def ana(f):
    L=dict(zip(B,[R.from_quat(q) for q in f[3]]));FX=R.from_euler('X',180,degrees=True);W={n:R.from_quat(q)*(FX if n[:3] in('arm','for','han','leg','shi') else R.identity()) for n,q in zip(B,f[5])};Pp=dict(zip(B,map(np.array,f[4])));o={}
    T=W['hips'].inv()*W['up'];z=T.apply(Z);o['胴 ひねり(腰→胸)']=tw(T,Y);yv=T.apply(Y);o['胴 前後(+前)']=deg(np.arctan2(yv[2],yv[1]));o['胴 横']=deg(np.arctan2(yv[0],yv[1]))
    H=W['up'].inv()*W['head'];z=H.apply(Z);o['首 左右']=tw(H,Y);yv=H.apply(Y);o['首 前後(+前)']=deg(np.arctan2(yv[2],yv[1]));o['_顔の向き']=(deg(np.arctan2(*(W['head'].apply(Z)[[0,2]])))-deg(f[2])+180)%360-180
    for S,s,j in(('R',-1,'右'),('L',1,'左')):
        A=W['up'].inv()*W['arm'+S];d=N(W['up'].inv().apply(Pp['fore'+S]-Pp['arm'+S]));f_=N(W['up'].inv().apply(Pp['hand'+S]-Pp['fore'+S]))
        o[j+'肩 後ろへ']=deg(np.arctan2(-d[2],np.hypot(d[0],d[1])));o['_'+j+'腕の高さ']=deg(np.arcsin(np.clip(d[1],-1,1)))
        sw=R.align_vectors([d],[YL])[0] if d[1]<.999 else R.identity();c=np.cross(YL,d);k=np.linalg.norm(c);sw=R.from_rotvec(c/k*np.arctan2(k,YL@d)) if k>1e-6 else R.identity()
        fx=f_-f_@d*d;el=deg(np.arccos(np.clip(d@f_,-1,1)));o[j+'ひじ']=el
        if el>32: r=sw.inv().apply(N(fx));o[j+'上腕 ひねり(+内)']=deg(np.arctan2(r[0]*-s,r[2]))
        o[j+'手首']=deg(np.arccos(np.clip(W['hand'+S].apply(YL)@N(Pp['hand'+S]-Pp['fore'+S]),-1,1)))
        if S=='L': # 手のひらの回り: ひじの曲がる軸と 手の横軸。0=親指が上(ひじの曲がる方)
            if el>32:   # のびた腕は ひじの向きが 決まらないので 測らない
                u=N(Pp['foreL']-Pp['armL']);f1=N(Pp['handL']-Pp['foreL']);h=N(np.cross(u,f1));hx=W['handL'].apply(X);hx=N(hx-hx@f1*f1);o['左前腕 ひねり']=deg(np.arctan2(np.cross(-h,hx)@f1,-h@hx))
        t=N(W['hips'].inv().apply(Pp['shin'+S]-Pp['leg'+S]));o[j+'もも 前後(+前)']=deg(np.arctan2(t[2],-t[1]));o[j+'もも 横へ']=deg(np.arcsin(np.clip(t[0]*s,-1,1)))
        sh=N(W['hips'].inv().apply(Pp['foot'+S]-Pp['shin'+S]));kn=deg(np.arccos(np.clip(t@sh,-1,1)));o[j+'ひざ']=kn
        if kn>32: c=np.cross(YL,t);k=np.linalg.norm(c);sw=R.from_rotvec(c/k*np.arctan2(k,YL@t)) if k>1e-6 else R.identity();r=sw.inv().apply(N(sh-sh@t*t));o[j+'もも ひねり']=deg(np.arctan2(r[0]*s,-r[2]))
        fd=W['foot'+S].apply(Y);sd=N(Pp['foot'+S]-Pp['shin'+S]);o[j+'足首(+つま先下)']=90-deg(np.arccos(np.clip(fd@sd,-1,1)))-ASHI
    return o
for w in WZ:
    rows=[ana(f) for f in D[w]];nm=[f[0] for f in D[w]];print(f'==== {w}')
    for c in dict.fromkeys(nm):
        I=[i for i,n in enumerate(nm) if n==c];bad=[]
        for k,(a,z) in LIM.items():
            v=[(rows[i][k],i) for i in I if k in rows[i]]
            if not v: continue
            hi=max(v);lo=min(v)
            if hi[0]>z: bad.append(f"{k} {hi[0]:.0f}度(まで{z}) {mm([i for x,i in v if x>z])}")
            if lo[0]<a: bad.append(f"{k} {lo[0]:.0f}度(まで{a}) {mm([i for x,i in v if x<a])}")
        def sp(n): j=B.index(n);q=np.array([D[w][i][3][j] for i in I]);return 2*deg(np.arccos(np.abs((q[1:]*q[:-1]).sum(1)).clip(0,1))) if len(I)>1 else np.zeros(1)
        print(f'[{c}] コマ{I[0]}〜{I[-1]}','顔の向き(敵から) %.0f〜%.0f度'%(min(rows[i]['_顔の向き'] for i in I),max(rows[i]['_顔の向き'] for i in I)),'| 左腕の動き %.0f度/コマまで'%sp('armL').max(),'| 右 %.0f'%sp('armR').max());[print('   ×',x) for x in bad]
    if V:
        for i,o in enumerate(rows): print(i,nm[i],' '.join(f'{k}:{v:.0f}' for k,v in o.items() if k!='_h' and any(s in k for s in V.split('+'))))
