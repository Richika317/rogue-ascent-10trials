# 関節のつぶれを測る: 各関節のまわりの皮(重みが2本の骨に分かれた所)の, 骨の軸からの距離が 休みの形の何%になったか。python3 hojo_hakaru.py キャラ 港
import sys,json
from playwright.sync_api import sync_playwright as P
CH=sys.argv[1];PORT=sys.argv[2] if len(sys.argv)>2 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',e))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,q:1,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html'+(sys.argv[3] if len(sys.argv)>3 else ''));g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    R=g.evaluate('''async()=>{const t=__t,T=await import('three');t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,N=p.rig.k.nodes,root=p.rig.k.root;
const J={'右ひじ':['armR','foreR','handR'],'左ひじ':['armL','foreL','handL'],'右手首':['foreR','handR','palmR'],'左手首':['foreL','handL','palmL'],'右肩':['up','armR','foreR'],'左肩':['up','armL','foreL'],'右ひざ':['legR','shinR','footR'],'左ひざ':['legL','shinL','footL'],'右もも':['hips','legR','shinR'],'左もも':['hips','legL','shinL']};
const inv=new T.Matrix4(),v=new T.Vector3(),VS={};const fam=(n)=>n.replace(/^hj\\d?_?/,'').replace(/_.*$/,'');
// 休みの形(bind)の頂点: geometry の position。骨の休み位置 = boneInverse の逆
const M=[];root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.skinIndex&&!M.some(m=>m.geometry===o.geometry))M.push(o)});
const rest=(S,n)=>{const i=S.bones.findIndex(b=>b.name===n);return new T.Vector3().setFromMatrixPosition(S.boneInverses[i].clone().invert())};
for(const k in J){const [a,c,e]=J[k];VS[k]=[];for(const m of M){const S=m.skeleton,G=m.geometry.attributes,ic=S.bones.findIndex(b=>b.name===c);if(ic<0||S.bones.findIndex(b=>b.name===a)<0)continue;const A=rest(S,c),E=S.bones.some(b=>b.name===e)?rest(S,e):null;if(!E)continue;const P0=rest(S,a),ax=E.clone().sub(A),L=ax.length();ax.normalize();const ax0=A.clone().sub(P0);if(ax0.length()<.03)ax0.copy(ax);ax0.normalize();const bi=ax.clone().add(ax0).normalize();
 for(let i=0;i<G.position.count;i++){v.fromBufferAttribute(G.position,i).applyMatrix4(m.bindMatrix).sub(A);const s=v.dot(bi);if(Math.abs(s)>.022)continue;const r=v.clone().addScaledVector(bi,-s).length();if(r<.012||r>(/もも|肩/.test(k)?.12:.075))continue;let w=0,u=0;for(let q=0;q<4;q++){const n=S.bones[G.skinIndex.getComponent(i,q)].name,W=G.skinWeight.getComponent(i,q);if(!W)continue;if(n.includes(a))w+=W;if(n.includes(c))u+=W}if(w+u<.97)continue;VS[k].push([m,i,r])}}}
const out={};for(const k in J)out[k]={n:VS[k].length,mn:9,at:'',lo:0,c:0};
const meas=(tag)=>{root.updateWorldMatrix(true,true);for(const m of M)m.skeleton.update();for(const k in J){const L=VS[k];if(L.length<12)continue;const C=N[J[k][1]].getWorldPosition(new T.Vector3()),sc=root.getWorldScale(new T.Vector3()).x;let q=[];const st=Math.max(1,L.length/160|0);for(let i=0;i<L.length;i+=st){const [m,ix,r]=L[i];v.fromBufferAttribute(m.geometry.attributes.position,ix);m.applyBoneTransform(ix,v);v.applyMatrix4(m.matrixWorld);q.push(v.distanceTo(C)/sc/r)}q.sort((a,b)=>a-b);const d=q[q.length*.15|0];const o=out[k];o.c++;if(d<.75)o.lo++;if(d<o.mn){o.mn=d;o.at=tag}}};
const G=()=>{const b=t.b;b.wait=99;b.gen=null;b.pos.set(0,0,60);p.inv=9;p.mp=100;t.step(1/60)};for(let i=0;i<40;i++)G();meas('立ち');
const run=(nm,n,ev,pre)=>{for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.yaw=0;pre&&pre();for(let i=0;i<n;i++){ev[i]&&ev[i]();G();if(i%2)meas(nm+i)}};const A=()=>t.press('atk'),key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));
run('連続攻撃',120,{0:A,14:A,40:A,62:A});run('反撃',70,{0:A},()=>p.ctr=1.2);run('走り',60,{0:()=>key('w',1),58:()=>key('w',0)});run('よける',50,{0:()=>t.press('dodge')});run('ガード',60,{0:()=>key('k',1),50:()=>key('k',0)});run('スキルA',90,{0:()=>t.press('skA')});run('スキルB',90,{0:()=>t.press('skB')});run('癒し',90,{0:()=>t.press('heal')},()=>p.hp=30);
return out}''')
    print('関節      点の数  一番細い時(休み=100%)  いつ   75%より細いコマ');[print(f"{k}  {v['n']:5d}  {v['mn']*100:5.0f}%  {v['at']}  {v['lo']}/{v['c']}") for k,v in R.items()];b.close()
