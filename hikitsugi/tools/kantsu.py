# 貫通を数で測る: python3 kantsu.py キャラ [ポート] [名前,..] → 布の点が 体(腕・足・胴)の中に入った割合と深さ。体の太さは 本当の頂点から 骨ごとに (長さ8×向き16) の表にする
import sys,json,os
from playwright.sync_api import sync_playwright as P
CH=sys.argv[1];PORT=sys.argv[2] if len(sys.argv)>2 else '8123';ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
SC=[('立ち',0,[],40),('走り',1,[],50),('走りジャンプ',1,[(0,'jump')],52),('回避',0,[(0,'dodge')],40),('エアダッシュ',0,[(0,'jump'),(14,'dodge')],58),('ガード',0,[(0,'+guard'),(30,'-guard')],46),('止まる',1,[(0,'stop')],46),('連続攻撃',0,[(0,'atk'),(14,'atk'),(40,'atk'),(62,'atk')],124),('シールドバッシュ',0,[(0,'skB')],72),('空中攻撃',0,[(0,'jump'),(12,'atk'),(24,'atk'),(46,'atk')],100)]
if ONLY:SC=[s for s in SC if s[0] in ONLY]
JS='''async()=>{const THREE=await import('three');const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);t.step(1/60)};for(let i=0;i<60;i++)F();
const root=t.p.rig.k.root.parent,SEG=[['armL','foreL'],['foreL','handL'],['armR','foreR'],['foreR','handR'],['legL','shinL'],['shinL','footL'],['legR','shinR'],['shinR','footR'],['hips','chest'],['chest','head']],NT=8,NA=16,ms=[],B={};root.traverse(o=>{if(o.isSkinnedMesh&&o.material.userData.kind&&!/line|face|hair/.test(o.material.userData.kind))ms.push(o)});root.traverse(o=>{if(o.isBone&&!B[o.name])B[o.name]=o});
const CL=[],V=new THREE.Vector3(),M=new THREE.Matrix4();const S=SEG.map(([a,b])=>({n:a,a:B[a],R:Array.from({length:NT*NA},()=>[]),ax:null,b}));const inv={};
for(const m of ms){const sk=m.skeleton,J=m.geometry.attributes.skinIndex,W=m.geometry.attributes.skinWeight,P=m.geometry.attributes.position;sk.bones.forEach((b,i)=>{if(!(b.name in inv))inv[b.name]=sk.boneInverses[i].clone()});
 for(const s of S)if(!s.ax&&inv[s.n]&&inv[s.b]){const e=new THREE.Vector3().setFromMatrixPosition(inv[s.b].clone().invert()).applyMatrix4(inv[s.n]);s.L=e.length();s.ax=e.normalize();s.u=new THREE.Vector3(0,0,1);s.u.addScaledVector(s.ax,-s.u.dot(s.ax)).normalize();s.w=new THREE.Vector3().crossVectors(s.ax,s.u)}
 const used=new Uint8Array(P.count),I=m.geometry.index;for(let i=0;i<I.count;i++)used[I.getX(i)]=1;
 for(let i=0;i<P.count;i++){if(!used[i])continue;let c=0,k=-1,best=0,bi=0;for(let e=0;e<4;e++){const n=sk.bones[J.getComponent(i,e)].name,w=W.getComponent(i,e),q=n.match(/^cp(\\d)_/);if(q){c+=w;k=+q[1]}if(w>best){best=w;bi=J.getComponent(i,e)}}
  if(c>.6){if(i%3===0)CL.push([m,i,k]);continue}if(c>.05)continue;const n=sk.bones[bi].name;for(const s of S){if(s.n!==n||best<.45)continue;V.fromBufferAttribute(P,i).applyMatrix4(m.bindMatrix).applyMatrix4(inv[n]);const h=V.dot(s.ax)/s.L;if(h<0||h>=1)continue;V.addScaledVector(s.ax,-h*s.L);const a=Math.floor((Math.atan2(V.dot(s.w),V.dot(s.u))/Math.PI/2+1)%1*NA);s.R[Math.floor(h*NT)*NA+a].push(V.length())}}}
for(const s of S)s.R=s.R.map(l=>{if(l.length<2)return 0;l.sort((a,b)=>a-b);return l[Math.floor(l.length*.7)]});const CAP={leg:.080,shin:.062,arm:.075,for:.060};for(const s of S){const c=CAP[s.n.slice(0,3)==='shi'?'shin':s.n.slice(0,3)==='for'?'for':s.n.slice(0,3)];if(c)s.R=s.R.map(r=>Math.min(r,c))}
const OFF=new Set();window.BASE=()=>{window.MEAS(1)};window.NC=CL.length;window.MEAS=(base)=>{root.updateMatrixWorld(true);const o={};for(const s of S)s.I=s.a.matrixWorld.clone().invert(),s.sc=1;const sc=new THREE.Vector3().setFromMatrixScale(B.hips.matrixWorld).x;for(const m of ms)m.skeleton.update();
 for(let ci=0;ci<CL.length;ci++){const [m,i,k]=CL[ci];const p=m.getVertexPosition(i,new THREE.Vector3()).applyMatrix4(m.matrixWorld);for(const s of S){if(OFF.has(ci+s.n))continue;V.copy(p).applyMatrix4(s.I);const h=V.dot(s.ax)/s.L;if(h<.04||h>.96)continue;V.addScaledVector(s.ax,-h*s.L);const r=V.length(),a=Math.floor((Math.atan2(V.dot(s.w),V.dot(s.u))/Math.PI/2+1)%1*NA),R=s.R[Math.floor(h*NT)*NA+a];if(r<R-.004){if(base){OFF.add(ci+s.n);continue}const q=o[k+s.n]||(o[k+s.n]=[0,0]);q[0]++;q[1]=Math.max(q[1],R-r);if(window.WH){const g=m.geometry.attributes.position;WH.push([s.n,k,+g.getX(i).toFixed(2),+g.getY(i).toFixed(2),+g.getZ(i).toFixed(2)])}}}}return o};return [CL.length,S.map(s=>[s.n,Math.max(...s.R).toFixed(3)])]}'''
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=160,height=160));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH);g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    print(g.evaluate(JS));g.evaluate('()=>{for(let i=0;i<40;i++){F();if(i%8===0)BASE()}}');nc=g.evaluate('()=>NC');TOT={};fr=0
    if os.environ.get('WH'):g.evaluate('()=>{window.WH=[]}')
    for nm,run,ev,N in SC:
        g.keyboard.up('KeyW');g.evaluate('()=>{const p=__t.p;for(let i=0;i<90;i++)F();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)F()}')
        if run:g.keyboard.down('KeyW');g.evaluate('()=>{for(let i=0;i<50;i++)F()}')
        D={};c=0
        for f in range(N):
            for at,a in ev:
                if at==f:
                    if a=='stop':g.keyboard.up('KeyW')
                    elif a[0]=='+':g.keyboard.down('KeyK')
                    elif a[0]=='-':g.keyboard.up('KeyK')
                    else:g.evaluate('(a)=>__t.press(a)',a)
            g.evaluate('()=>F()')
            if f%2==0:
                c+=1
                for k,(n,d) in g.evaluate('()=>MEAS()').items():q=D.setdefault(k,[0,0]);q[0]+=n;q[1]=max(q[1],d)
        fr+=c;tot=sum(v[0] for v in D.values())/c/nc*100
        for k,v in D.items():q=TOT.setdefault(k,[0,0]);q[0]+=v[0];q[1]=max(q[1],v[1])
        print(f'{nm:9s} 中に入った点 {tot:5.2f}%  ',' '.join(f'{k}:{v[0]/c/nc*100:.2f}%/{v[1]*100:.1f}cm' for k,v in sorted(D.items(),key=lambda q:-q[1][0])[:6]),flush=True)
    if os.environ.get('WH'):
        from collections import Counter
        for k,v in Counter((r[0],r[1],round(r[2]*10)/10,round(r[3]*10)/10,round(r[4]*10)/10) for r in g.evaluate('()=>WH')).most_common(16):print(k,v)
    print('全部の平均 %.2f%%'%(sum(v[0] for v in TOT.values())/fr/nc*100),' '.join(f'{k}:{v[0]/fr/nc*100:.2f}%/{v[1]*100:.1f}cm' for k,v in sorted(TOT.items(),key=lambda q:-q[1][0])[:10]));b.close()
