// ローグアセント 10の試練 : ゲーム本体
import * as THREE from 'three';
import {EffectComposer} from '../lib/pp/EffectComposer.js';
import {RenderPass} from '../lib/pp/RenderPass.js';
import {UnrealBloomPass} from '../lib/pp/UnrealBloomPass.js';
import {OutputPass} from '../lib/pp/OutputPass.js';
import {loadGLB,dropGLB,dress} from './look.js';
import {free} from './karui.js';
import {Rig,BIPED,BEAST,BIRD,GOLEM,ORC} from './rig.js';
import {dressB} from './cel.js';import {BossRig,GOLEM2,ORC2,DRAGON2,SKEL1,SKEL2,DK1,DK2,IQ1,IQ2,RJ1,RJ2} from './brig.js';const BRIG={golem:GOLEM2,orc:ORC2,firedragon:DRAGON2,skelking:SKEL1,skelking2:SKEL2,dknight:DK1,dknight2:DK2,icequeen1:IQ1,icequeen2:IQ2,raiju1:RJ1,raiju2:RJ2};
import {FX,Trail,rnd} from './fx.js';
import {Net,connect,lobby,code,find,MAX} from './net.js';
import {makeGirl,GIRLS,loadGirl} from './girl.js';
import {SL,SETS,SWORD,STAFF} from './motion.js';
import {SP,circle} from './special.js';FX.prototype.mcircle=function(p,o){circle(this,p,o)};
import * as au from './audio.js';
import {BOSSES,CARDS} from './bosses.js';
import * as ctl from './input.js';
const $=i=>document.getElementById(i),V=(x,y,z)=>new THREE.Vector3(x,y,z),{sin,cos,PI,hypot,min,max,abs,exp}=Math;
const clamp=(v,a,b)=>max(a,min(b,v)),lerp=(a,b,t)=>a+(b-a)*t,wrap=a=>{while(a>PI)a-=2*PI;while(a<-PI)a+=2*PI;return a};
const ARENA=21,TOUCH=matchMedia('(pointer:coarse)').matches;
// ---- 描画 ----
const cv=$('cv'),R=new THREE.WebGLRenderer({canvas:cv,antialias:false,powerPreference:'high-performance'});
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NoToneMapping;
const S=new THREE.Scene(),cam=new THREE.PerspectiveCamera(56,1,.1,420);S.fog=new THREE.Fog('#445',40,150);
const hemi=new THREE.HemisphereLight('#fff','#554',1.35),sun=new THREE.DirectionalLight('#fff',2.4);sun.position.set(14,26,10);sun.castShadow=true;
sun.shadow.mapSize.set(TOUCH?1024:2048,TOUCH?1024:2048);Object.assign(sun.shadow.camera,{left:-24,right:24,top:24,bottom:-24,near:1,far:80});sun.shadow.bias=-.0006;sun.shadow.normalBias=.04;S.add(hemi,sun);
const sky=new THREE.Mesh(new THREE.SphereGeometry(300,32,24),new THREE.ShaderMaterial({side:1,depthWrite:false,fog:false,uniforms:{a:{value:new THREE.Color()},b:{value:new THREE.Color()},c:{value:new THREE.Color()},s:{value:new THREE.Color()},t:{value:0},star:{value:0}},
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec3 d;uniform vec3 a,b,c,s;uniform float t,star;
 float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 float F(vec2 p){float v=0.,k=.5;for(int i=0;i<4;i++){v+=k*n(p);p=p*2.1+3.;k*=.5;}return v;}
 void main(){vec3 q=normalize(d);float y=q.y;vec3 col=y>0.?mix(b,a,smoothstep(0.,.62,y)):b;col=mix(col,c,exp(-abs(y)*7.)*.85);
 float az=atan(q.x,q.z);vec2 cp=q.xz/(abs(y)+.22);float cl=F(cp*1.5+vec2(t*.01,-t*.006));if(y>-.02)col=mix(col,mix(c,s,.35),smoothstep(.5,.78,cl)*(1.-smoothstep(.03,.55,y))*.55);
 if(y<0.){vec2 p=q.xz/(-y+.04);float k=F(p*1.1+t*.02);col=mix(b*.75,mix(c,s,.5),smoothstep(.3,.8,k));col=mix(col,c,exp(y*9.)*.6);}
 vec3 L=normalize(vec3(.5,.32,-.8));float sd=dot(q,L);col+=s*(smoothstep(.9985,.9989,sd)*.7+pow(max(sd,0.),24.)*.25);
 if(y>.05){vec2 g=vec2(az*60.,y*110.);float r=h(floor(g));float f=length(fract(g)-.5);col+=star*step(.985,r)*(1.-smoothstep(0.,.28,f))*(.6+.4*sin(t*3.+r*90.))*smoothstep(.05,.4,y);}
 gl_FragColor=vec4(col,1.);}`}));sky.renderOrder=1;S.add(sky);   // 空は最後に描く(隠れる所は計算しない)
const comp=new EffectComposer(R,new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:TOUCH?0:4}));comp.addPass(new RenderPass(S,cam));
const bloom=new UnrealBloomPass(new THREE.Vector2(256,256),.55,.55,.82);comp.addPass(bloom);comp.addPass(new OutputPass());
// 画質の段: [細かさの上限, 線のなめらかさ, 影の細かさ, 光のにじみ]。自動は遅いときだけ1段ずつ下げる
const QL=[[1.5,4,2048,1],[1.25,4,2048,1],[1,4,2048,1],[1,2,1024,1],[.85,2,1024,1],[.75,0,1024,0],[.6,0,512,0]];let pr=1,ql=0;
function quality(l){ql=clamp(l,0,QL.length-1);const [a,m,s,g]=QL[ql],d=devicePixelRatio||1,ms=TOUCH?0:d*1>1.2&&a>1?min(m,2):m;pr=min(TOUCH?min(d,1.25):d,a);if(TOUCH&&a<1)pr=a;bloom.enabled=!!g;for(const t of [comp.renderTarget1,comp.renderTarget2])if(t.samples!==ms){t.samples=ms;t.dispose()}
  const z=TOUCH?min(s,1024):s;if(sun.shadow.mapSize.x!==z){sun.shadow.mapSize.set(z,z);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}size()}
// 何で描いているか: ブラウザの設定で GPU が使われていないと、とても重くなる
const GPU=(()=>{try{const g=R.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return String(g.getParameter(e?e.UNMASKED_RENDERER_WEBGL:g.RENDERER)||'')}catch{return''}})(),SOFT=/swiftshader|llvmpipe|softpipe|basic render|software/i.test(GPU);let fps=0;
const gpuN=()=>{const m=GPU.replace(/^ANGLE \((.*)\)$/,'$1').split(',').map(x=>x.trim());return (m.length>1?m[1]:m[0]).replace(/\s*\(0x.*?\)|Direct3D.*$|vs_\d.*$|OpenGL.*$/g,'').trim()||'不明'};
const perf=()=>{for(const e of document.querySelectorAll('.pf'))e.innerHTML=`描いている部品：<b></b><br>${fps?'1秒に '+fps+' コマ　':''}画面 ${cv.width}×${cv.height}　画質の段 ${ql+1}/${QL.length}${SOFT?'<br><em>GPUが使われていません。ブラウザの設定で「グラフィック アクセラレーション」をオンにして、ブラウザを開き直してください。</em>':''}`,e.querySelector('b').textContent=gpuN()};
const startQ=()=>quality(SOFT&&!save.q?5:save.q===1?0:save.q===2?4:max(0,(save.ql||0)-1));
function size(){const w=innerWidth,h=innerHeight;R.setPixelRatio(pr);R.setSize(w,h,false);comp.setPixelRatio(pr);comp.setSize(w,h);cam.aspect=w/h;cam.fov=w<h?72:56;cam.updateProjectionMatrix();fx.pm.uniforms.h.value=h*pr*.9}
const fx=new FX(S);addEventListener('resize',size);
// ---- 保存 ----
const KEY='tounotou1';let save={floor:0,best:[],cards:[],diff:1,char:'astral',vs:.8,vb:.6};try{Object.assign(save,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}save.top=Math.max(save.top||0,save.floor);   // floor: 今の冒険の層 / top: 行ったことのある一番上
const store=()=>{try{localStorage.setItem(KEY,JSON.stringify(save))}catch{}};au.vol.sfx=save.vs;au.vol.bgm=save.vb;
const DIFF=[{n:'やさしい',d:.6,w:1.2,win:.07},{n:'ふつう',d:1,w:1,win:0},{n:'むずかしい',d:1.4,w:.88,win:-.03}];
const stats=()=>{const s={atk:1,hp:100,heal:1,jg:.15,jd:.18,post:1,skA:1,skB:1,mp:1,def:1,form:18};for(const i of save.cards)CARDS[i]?.f(s);const w=DIFF[save.diff].win;s.jg+=w;s.jd+=w;return s};
// ---- 入力 ----
let net=null;const df=()=>net?net.lb.d:save.diff,guest=()=>net&&!net.host;   // net: マルチの部屋
const K={},I={mx:0,mz:0,buf:{},guard:false,jump:false,lx:0,ly:0};
const press=n=>{I.buf[n]=.24;if(mode==='intro'&&n!=='pause')skipIntro=true},take=n=>I.buf[n]>0?(I.buf[n]=0,true):false;
const held=n=>ctl.held(K,n);
addEventListener('keydown',e=>{if(e.repeat)return;if(e.target.tagName==='INPUT')return;K[e.code]=1;const L=ctl.keyAct(e.code);if(L.includes('pause')&&(mode==='fight'||mode==='pause'||net)){pause();return}if(mode!=='fight'&&mode!=='intro')return;for(const n of L){if(n==='lock')lock=!lock;else if(!['up','down','left','right','pause'].includes(n))press(n);e.preventDefault()}if(e.code.startsWith('Arrow'))e.preventDefault()});
addEventListener('keyup',e=>{K[e.code]=0});addEventListener('blur',()=>{for(const k in K)K[k]=0;mG=0});
let mG=0,lock=true,drag=null;
cv.addEventListener('mousedown',e=>{if(mode!=='fight'&&mode!=='intro')return;if(document.pointerLockElement!==cv)try{cv.requestPointerLock?.()?.catch?.(()=>{})}catch{}if(e.button===0)press('atk');if(e.button===2){press('guard');mG=1}if(e.button===1){lock=!lock;e.preventDefault()}});
addEventListener('mouseup',e=>{if(e.button===2)mG=0});addEventListener('contextmenu',e=>e.preventDefault());
addEventListener('mousemove',e=>{if(mode==='fight'&&(document.pointerLockElement===cv)){camOff(e.movementX*-.0026,e.movementY*.0018)}});
const camOff=(x,y)=>{cy+=x;cyHold=1.1;cp=clamp(cp+y,-.05,.9)};
const padPrev={};function pad(){const g=ctl.gp();if(!g)return null;for(let i=0;i<g.buttons.length;i++){const d=g.buttons[i].pressed;if(d&&!padPrev[i])for(const n of ctl.padAct(i)){if(n==='pause')pause();else if(n==='lock')lock=!lock;else if(n==='rev'){if(net?.near)press(n)}else if(n==='fate'&&net?.near&&!(b?.fateT>0));else press(n)}padPrev[i]=d}ctl.sync();return g}
const padHeld=(g,n)=>!!g?.buttons[ctl.C.p[n]]?.pressed;
let tS=null;
function initTouch(){$('touch').hidden=false;const st=$('stick'),kn=$('knob');
  st.addEventListener('pointerdown',e=>{tS=e.pointerId;st.setPointerCapture(e.pointerId);mv(e)});const mv=e=>{if(e.pointerId!==tS)return;const r=st.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*2-1,y=(e.clientY-r.top)/r.height*2-1,l=max(1,hypot(x,y));I.lx=x/l;I.ly=y/l;kn.style.transform=`translate(${I.lx*34}px,${I.ly*34}px)`};
  st.addEventListener('pointermove',mv);const up=()=>{tS=null;I.lx=I.ly=0;kn.style.transform=''};st.addEventListener('pointerup',up);st.addEventListener('pointercancel',up);
  document.querySelectorAll('#touch [data-k]').forEach(b=>{b.addEventListener('pointerdown',e=>{e.preventDefault();press(b.dataset.k);if(b.dataset.k==='guard')mG=1;if(b.dataset.k==='jump')K._tj=1});for(const n of ['pointerup','pointercancel','pointerleave'])b.addEventListener(n,()=>{if(b.dataset.k==='guard')mG=0;if(b.dataset.k==='jump')K._tj=0})});
  let q=null;cv.addEventListener('pointerdown',e=>q=[e.clientX,e.clientY,e.pointerId]);cv.addEventListener('pointermove',e=>{if(q&&q[2]===e.pointerId&&e.pointerType==='touch'){camOff((e.clientX-q[0])*-.006,(e.clientY-q[1])*.004);q[0]=e.clientX;q[1]=e.clientY}});cv.addEventListener('pointerup',()=>q=null)}
document.querySelectorAll('[data-sk]').forEach(b=>b.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'){e.preventDefault();press(b.dataset.sk)}}));
// ---- 状態 ----
let mode='load',p=null,b=null,st=stats(),teles=[],orbs=[],rings=[],beams=[],hz=[],ghosts=[],T=0,fightT=0,ts=1,slowT=0,stop=0,shk=0,skipIntro=false,cy=0,cp=.3,cyHold=0,hero,trail,arenaG=new THREE.Group(),propsSrc,floorMat,level=0,combo=0,comboT=0,cnt={},bot=null,introT=0,endT=0,fresh=false;S.add(arenaG);
const O={ring:null};
// ---- 闘技場 ----
function arena(i){const t=BOSSES[i].theme;arenaG.clear();const u=sky.material.uniforms;u.a.value.set(t.top);u.b.value.set(t.mid);u.c.value.set(t.bot);u.s.value.set(t.sun);u.star.value=clamp(i*.16,.15,1.2);
  S.fog.color.set(t.fog).lerp(new THREE.Color(t.bot),.35);hemi.color.set(t.hemi);hemi.groundColor.set(t.fog);sun.color.set(t.sun);
  const put=(n,x,y,z,ry=0,s=1,tilt=0)=>{const o=propsSrc.nodes[n].clone(true);o.visible=true;o.position.set(x,y,z);o.rotation.set(tilt,ry,tilt*.6);o.scale.setScalar(s);arenaG.add(o);return o};
  const f=put('floor',0,0,0);f.traverse(o=>{if(o.isMesh&&!o.userData.line){o.castShadow=false;o.receiveShadow=true}});
  propsSrc.mats.body.color.set(t.floor).lerp(new THREE.Color('#fff'),.25);propsSrc.mats.glow.color.set(t.accent).multiplyScalar(.5);
  let sd=i*77+5;const q=()=>(sd=(sd*16807)%2147483647)/2147483647;
  for(let k=0;k<16;k++){const a=k/16*2*PI+q()*.12,n=t.props[k%4],d=27+q()*4;const rock=n==='rock'||n==='tower';if(n==='tower'){if(k<8)put(n,sin(a)*90,-34,cos(a)*90,q()*6,1.1);continue}
    if(!rock)put('rock',sin(a)*d,-.6,cos(a)*d,q()*6,.9+q()*.4);put(n,sin(a)*d,rock?-1+q()*3:n==='gearp'?1.6:-.15,cos(a)*d,n==='gearp'?a:a+PI,.85+q()*.5,rock?0:(q()-.5)*.16)}
  for(let k=0;k<12;k++){const a=q()*6.28,d=45+q()*45;put('rock',sin(a)*d,-14+q()*26,cos(a)*d,q()*6,1+q()*2.4)}
  for(let k=0;k<3;k++){const a=.6+k*2.1+i;put('tower',sin(a)*130,-60-k*8+i*-4,cos(a)*130,k,1.6)}
  arenaG.traverse(o=>{if(o.isMesh)o.frustumCulled=true})}
// ---- 主人公 ----
function mkPlayer(){st=stats();if(!hero||hero.id!==save.char){if(hero)S.remove(hero.g);if(!girlK[save.char])save.char=Object.keys(girlK)[0];const k=girlK[save.char];hero={id:save.char,k,rig:new Rig(k,SETS[save.char]&&k.q?SETS[save.char]:BIPED),g:new THREE.Group(),girl:!!k.q};hero.mv=!k.q?{g:G1,air:A1}:save.char==='astral'?SWORD:STAFF;hero.fc=save.char==='iya'?'#b9f7d6':save.char==='elfin'?'#d9ffb0':'#ffe2a0';hero.sp=k.q?SP[save.char]:null;hero.g.add(k.root);S.add(hero.g);trail=trail||new Trail(S)}
  {const q=hero.sp,n=q?[q.A.s,q.B.s,q.C.s]:['千灯乱舞','流星五連','灯火解放'];['c_skA','c_skB','c_form'].forEach((e,i)=>{const t=$(e).querySelector('b');t.textContent=n[i];const L=n[i].length;t.style.fontSize=L>6?(L>8?'8.6px':'9.4px'):'';t.style.letterSpacing=L>6?'-.06em':'';t.style.whiteSpace='nowrap'})}
  hero.g.visible=true;hero.g.rotation.set(0,0,0);hero.rig.pose('idle',99);
  p={pos:V(0,0,13),v:V(0,0,0),yaw:PI,hp:st.hp,max:st.hp,dg:3,dr:0,mp:100,gauge:0,formT:0,st:'move',t:0,inv:0,air:false,jumps:0,cdA:0,cdB:0,ctr:0,ci:0,cw:0,gt:9,dt:9,rig:hero.rig,sp:0,atk:null}}
const girlK={},girlP={};const needGirl=i=>GIRLS[i]&&!girlK[i]?girlP[i]||(girlP[i]=makeGirl(i).then(k=>{girlK[i]=k},e=>console.error(e)).finally(()=>{delete girlP[i]})):Promise.resolve();   // 作っている途中なら同じものを待つ(2回作ると片方が空になる)
const fwd=y=>V(sin(y),0,cos(y)),flat=(a,c)=>hypot(a.x-c.x,a.z-c.z),toB=()=>Math.atan2(b.pos.x-p.pos.x,b.pos.z-p.pos.z);
const tg=()=>net?net.G.target():p;   // ボスがねらっている相手
const setSt=(s,pose,k=14)=>{p.st=s;p.t=0;p.rig.spin=0;if(pose)p.rig.pose(pose,k)};
// ---- ボス ----
async function mkBoss(i){const d=BOSSES[i];if(b){S.remove(b.g);free(b.g);dropGLB(['props',...[i,i+1].flatMap(j=>BOSSES[j]?[BOSSES[j].id,...(BOSSES[j].forms||[]).map(f=>f.id)]:[])])}const src=await loadGLB(d.id),k=d.skin?dressB(src,{line:.013}):dress(src,{outline:.014,rim:d.color});const set=d.set==='golem'?GOLEM:d.set==='orc'?ORC:d.set==='beast'?BEAST:d.set==='bird'?BIRD:BIPED;
  const g=new THREE.Group();g.add(k.root);k.root.scale.setScalar(d.scale);S.add(g);const rig=BRIG[d.set]?new BossRig(k,BRIG[d.set]):new Rig(k,set);rig.float=!!d.float;const fms=[];for(const f of d.forms||[]){const k2=dressB(await loadGLB(f.id),{line:.013});k2.root.scale.setScalar(f.scale||1);k2.root.visible=false;g.add(k2.root);fms.push({...f,k:k2,rig:new BossRig(k2,BRIG[f.set])})}
  const L=i/9,hpm=HP[i];b={def:d,L,k,g,rig,pos:V(0,0,-6),yaw:0,hp:hpm,max:hpm,bars:Math.ceil(hpm/10000),post:100,pmax:125+i*18,ph:1,forms:fms,form:0,gen:null,wait:1.4,rest:0,radius:d.radius,h:d.h,track:true,broken:0,stun:0,fateT:0,mv:null,lastM:null,moves:null,ult:0,hitT:9,fl:0,vx:0,speed:0};if(net){const n=net.lb.w.length;b.max=b.hp=hpm*n;b.bars=Math.ceil(b.max/10000);b.pmax*=1+.4*(n-1)}b.post=b.pmax;b.A=api(b);if(net)net.G.wrap(b);trail.m.material.uniforms.c.value.set('#ffd98a')}
export const HP=Array(10).fill(77500);
const EL={bone:(x,z,r)=>{fx.spikes({x,z},{r,n:9,h:2.6,c:'#d8d0dc'});fx.pillar({x,z},{r:r*.55,h:6,c:b.A.c});fx.burst(16,V(x,.4,z),{c:b.A.c,v:5,up:5,g:1,life:.8})},stone:(x,z,r)=>{fx.spikes({x,z},{r,n:9,h:1.5,c:'#b39a86'});fx.burst(20,V(x,.3,z),{c:'#ffc98a',v:8,up:4})},fire:(x,z,r)=>{fx.pillar({x,z},{r:r*.75,h:7,c:'#ff6a2a'});fx.burst(26,V(x,.4,z),{c:'#ff8a3a',v:6,up:6,g:3,life:.8})},
 ice:(x,z,r)=>{fx.spikes({x,z},{r,n:9,h:3,c:'#8fe3ff',ice:1});fx.burst(16,V(x,.5,z),{c:'#cdf3ff',v:6,up:4})},gear:(x,z,r)=>{fx.pillar({x,z},{r:r*.6,h:5,c:'#7df0d8'});fx.burst(20,V(x,.3,z),{c:'#ffd27a',v:9,up:5})},
 rose:(x,z,r)=>{fx.spikes({x,z},{r,n:11,h:3.2,c:'#8a2f63'});fx.burst(24,V(x,.6,z),{c:'#ff8fc0',v:6,up:3,g:-2,life:1.1})},storm:(x,z,r)=>{fx.bolt({x,z},{c:b.A.c});fx.flash(V(x,.5,z),{r:min(4,r*.7),c:b.A.c});fx.burst(16,V(x,.3,z),{c:b.A.c,v:10,up:4,life:.4})},
 rune:(x,z,r)=>{fx.pillar({x,z},{r:r*.7,h:11,c:'#4fe8b8'});fx.burst(16,V(x,.4,z),{c:'#9affdc',v:4,up:6,g:2})},shade:(x,z,r)=>{fx.pillar({x,z},{r:r*.6,h:8,c:'#6a60ff'});fx.burst(20,V(x,.4,z),{c:'#a9a4ff',v:8,up:3})},
 thread:(x,z,r)=>{fx.pillar({x,z},{r:r*.6,h:14,c:'#ff3d5a'});fx.pillar({x,z},{r:r*.25,h:16,c:'#ffe0a0'});fx.burst(18,V(x,.4,z),{c:'#ffd88a',v:8,up:4})}};
const RG=1.35,bfx=Object.create(fx);bfx.slash=(p,y,o={})=>fx.slash(p,y,{...o,r:min(ARENA*.8,(o.r||3)*RG*(b?.def.rgx||1)),ang:o.ang?min(2*PI,o.ang*1.18):o.ang});bfx.line=(a,c,o={})=>fx.line(a,c,{...o,w:(o.w||.3)*RG});
const MG=(k=1)=>(b?.def.rgx||1)**k;bfx.crescent=(p,y,o={})=>fx.crescent(p,y,{...o,s:(o.s||1)*MG(.7),spd:(o.spd||22)*MG(.4),len:min(38,(o.len||16)*MG())});bfx.icicle=(p,o={})=>fx.icicle(p,{...o,s:(o.s||1)*MG(.7)});bfx.fallsword=(p,o={})=>fx.fallsword(p,{...o,s:(o.s||1)*MG(.55)});bfx.snow=(p,y,o={})=>fx.snow(p,y,{...o,n:Math.round((o.n||16)*MG(.35)),len:min(34,(o.len||11)*MG())});bfx.pillar=(p,o={})=>fx.pillar(p,{...o,r:(o.r||1.2)>3?min(ARENA*.8,o.r*MG()):o.r||1.2});bfx.line=(a,c,o={})=>{const D=hypot(c.x-a.x,c.z-a.z)||1,k=min(MG(),max(1,ARENA*2/D));return fx.line(a,V(a.x+(c.x-a.x)*k,c.y,a.z+(c.z-a.z)*k),{...o,w:min(1.1,(o.w||.3)*RG*MG(.4))})};
bfx.flame=o=>{const w=o.sw||0,L=min(34,(o.len||10)*1.2*MG(.8)),t0=T;fx.flame(()=>{const n=b.k.nodes,j=n.jaw||n.head,y=b.yaw+sin((T-t0)*(o.sp||2.6))*w,A=j?j.localToWorld(V(...(b.def.maw||[0,0,1]))):b.A.at(2,b.h*.7);return[A,V(A.x+sin(y)*L,.5,A.z+cos(y)*L)]},o)};   // ボスの攻撃範囲の倍率
function api(b){const d=b.def,A={b,L:b.L,get h(){return b.h},get c(){return b.color||d.color},get form(){return b.form},es:d.es,fx:bfx,R:ARENA+.6,hint:k=>{b.hn=b.hn||{};if((b.hn[k]=(b.hn[k]||0)+1)<3)pop(k==='j'?'青い技はジャンプ！':'紫の技はジャスト！',k==='j'?'d':'s')},beast:d.set==='beast'||!!d.beast,rnd,get p(){return tg()},get ph(){return b.ph},get sp(){return (d.fq||1)*lerp(1.14,.67,b.L)*(b.ph>2?.92:1)*DIFF[df()].w},
  v:V,dir:()=>{const q=tg();return Math.atan2(q.pos.x-b.pos.x,q.pos.z-b.pos.z)},at:(f,y)=>V(b.pos.x+sin(b.yaw)*f,b.pos.y+y,b.pos.z+cos(b.yaw)*f),track:v=>b.track=v,pose:(n,k)=>{if(n==='spin'){b.rig.pose('spin',30);b.rig.spin=b.rig.set.spinV||-820;setTimeout(()=>0)}else{b.rig.spin=0;b.rig.pose(n,k)}},
  sfx:(n,o)=>au.sfx(n==='hit'?'crit':n,o),shake:v=>shk=max(shk,v),say:n=>banner(n,'ult'),fate:t=>{b.fateT=t+.15},rgx:d.rgx||1,burst:(x,z,r)=>{r=min(ARENA*.8,r*RG*(d.rgx||1));EL[d.el](x,z,r);fx.ring({x,y:0,z},{r:r*1.5,c:A.c})},
  tele(o){o={...o};const M=d.rgx||1;if(M>1&&!o.wide&&o.shape!=='donut'){if(o.w)o.w*=M;if(o.len)o.len=min(ARENA*2/1.2,o.len*M);if(!(o.r>=ARENA-2)&&o.shape!=='line')o.r=min(ARENA*.8/RG,(o.r||5)*M)}if(!o.wide&&!(o.r>=ARENA-2&&o.shape!=='donut')){if(o.shape==='donut')o.r0*=.82;else o.r=(o.r||5)*RG;if(o.w)o.w*=RG;if(o.len)o.len*=1.2;if(o.ang)o.ang=min(360,o.ang*1.18)}const q={t:0,yaw:b.yaw,r:5,lock:.2,x:b.pos.x,z:b.pos.z,...o,T:max(.3,o.T),dmg:o.dmg*lerp(1.8,3.7,b.L)*DIFF[df()].d,m:fx.tele()};const u=q.m.material.uniforms;u.S.value={circle:0,cone:1,line:2,donut:3}[q.shape];u.c.value.set(q.red?'#ff1f3a':q.low?'#22b8ff':q.wide?'#c050ff':'#ffc23a');u.A.value=(q.ang||90)/360*PI;u.r0.value=(q.r0||0)/q.r;if(q.shape==='cone'){q.r1=min(q.r*.8,b.radius+2.6);u.r1.value=q.r1/q.r}u.L.value=q.len||1;u.W.value=(q.w||1)/2;S.add(q.m);teles.push(q);place(q);return q},
  orb(o){o={...o,size:(o.size||.4)*1.4};const m=o.ice?fx.iceShot():o.fire?fx.fireball(o.red?'#ff2a40':b.color||d.color):new THREE.Mesh(fx.gS,new THREE.MeshBasicMaterial({color:new THREE.Color(o.red?'#ff2a40':b.color||d.color).multiplyScalar(1.6)}));const s=(o.size||.4);m.scale.setScalar(s);const h=new THREE.Mesh(fx.gS,new THREE.MeshBasicMaterial({color:'#fff'}));h.scale.setScalar(.55);const ol=new THREE.Mesh(fx.gS,new THREE.MeshBasicMaterial({color:o.red?'#ff0020':d.color,transparent:true,opacity:.28,blending:2,depthWrite:false}));ol.scale.setScalar(1.9);m.add(ol);if(o.fire||o.ice)m.remove(ol);if(o.ice){m.remove(h);m.rotation.y=o.a}else m.add(h);S.add(m);m.position.set(b.pos.x+sin(o.a)*(b.radius+.6),o.y||1.05,b.pos.z+cos(o.a)*(b.radius+.6));orbs.push({m,fire:o.fire,a:o.a,spd:o.spd,s,dmg:o.dmg*lerp(1.8,3.2,b.L)*DIFF[df()].d,homing:o.homing||0,red:o.red,t:0})},
  ring(o){const m=new THREE.Mesh(fx.gR,fx.mat(`void main(){float d=length(P.xz);float k=smoothstep(.86,.985,d)*step(d,1.);gl_FragColor=vec4(mix(c,vec3(1.),smoothstep(.96,1.,d))*2.,k);}`,{}));m.material.uniforms.c.value.set('#4cc8ff');m.position.set(o.x,.12,o.z);S.add(m);rings.push({m,x:o.x,z:o.z,r:1,spd:o.spd,dmg:o.dmg*lerp(1.8,3.2,b.L)*DIFF[df()].d,hit:false})},
  beam(o){o={...o,w:o.w*RG,len:o.len*1.15};const m=new THREE.Mesh(fx.gB,new THREE.MeshBasicMaterial({color:o.low?'#2fb8ff':d.color,transparent:true,blending:2,depthWrite:false})),c=new THREE.Mesh(fx.gB,new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.9,depthWrite:false}));c.scale.set(.45,.45,1);m.add(c);S.add(m);beams.push({...o,m,t:0,cd:0,dmg:o.dmg*lerp(1.8,3.2,b.L)*DIFF[df()].d})},
  haz(o){o={...o,r:o.r*RG};const G=new THREE.Group();if(o.kind==='gear'){const q=propsSrc.nodes.gearp.clone(true);q.visible=true;q.position.set(0,o.r,0);q.rotation.set(0,PI/2,0);q.scale.setScalar(o.r/3);G.add(q);G.userData.w=q}else for(let i=0;i<5;i++){const m=new THREE.Mesh(fx.gC,fx.mat('void main(){float k=.5+.5*sin(u.x*19.+t*22.+u.y*9.);gl_FragColor=vec4(c*k*1.3,k*.5*(1.-u.y*.5));}',{}));m.material.uniforms.c.value.set(d.color);m.scale.set((.4+i*.32)*RG,1.15,(.4+i*.32)*RG);m.position.y=i*.95;G.add(m)}
    G.position.set(b.pos.x+sin(o.a)*3,0,b.pos.z+cos(o.a)*3);S.add(G);hz.push({...o,G,t:0,cd:0,dmg:o.dmg*lerp(1.8,3.2,b.L)*DIFF[df()].d})},
  step(D,t,thru){b.mv={d:D,T:t,t:0,yaw:b.yaw,thru}},leap(q,t,h){b.lp={q,T:t,t:0,h,x:b.pos.x,z:b.pos.z}},
  blink(r){A.fx.burst(26,A.at(0,d.h*.5),{c:A.c,v:5,up:1,g:0});const a=rnd(2*PI),q=tg();let x=q.pos.x+sin(a)*r,z=q.pos.z+cos(a)*r;const l=hypot(x,z);if(l>ARENA-1){x*=(ARENA-1)/l;z*=(ARENA-1)/l}b.pos.set(x,0,z);b.yaw=A.dir();A.fx.burst(26,A.at(0,d.h*.5),{c:A.c,v:5,up:1,g:0});A.fx.flash(A.at(0,d.h*.5),{r:d.h*.5,c:A.c})},
  ghost(x,z,a){const k=dress(ghostSrc(d),{outline:0});k.root.scale.setScalar(d.scale);k.root.traverse(o=>{if(o.isMesh){o.material=gm(d.color);o.castShadow=false}});const r=new Rig(k,BIPED);r.pose('wT',99);const g=new THREE.Group();g.add(k.root);g.position.set(x,0,z);g.rotation.y=a;S.add(g);const o={g,r,t:0,v:0,a,go(D){o.v=D/.26;o.t=0;o.on=1;r.pose('dash',40)}};ghosts.push(o);fx.burst(14,V(x,1,z),{c:d.color,v:4,g:0});return o}};return A}
const gms={};const gm=c=>gms[c]||(gms[c]=new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.42,blending:2,depthWrite:false}));let bossSrc={};const ghostSrc=d=>bossSrc[d.id];
function place(q){const u=q.m.material.uniforms,k=clamp(q.t/q.T,0,1);u.k.value=k;u.H.value=!q.soft&&q.T-q.t<.2?(b?.def.rgx>1.3?.4:1):0;const f=q.f||0;
  if(q.follow==='boss'){const tr=q.t<q.T-q.lock;if(tr)q.yaw=b.yaw;q.x=b.pos.x+sin(q.yaw)*f;q.z=b.pos.z+cos(q.yaw)*f}else if(q.follow==='player'&&q.t<q.T-q.lock){const w=tg().pos;q.x=w.x;q.z=w.z}
  const m=q.m;m.rotation.y=q.yaw||0;if(q.shape==='line'){m.position.set(q.x+sin(q.yaw)*q.len/2,.06,q.z+cos(q.yaw)*q.len/2);m.scale.set(q.w/2,1,q.len/2)}else{m.position.set(q.x,.055,q.z);m.scale.set(q.r,1,q.r)}}
function inside(q,x,z,pad=0){const dx=x-q.x,dz=z-q.z,d=hypot(dx,dz);if(q.shape==='circle')return d<q.r+pad;if(q.shape==='donut')return d<q.r+pad&&d>q.r0-pad;const lx=dx*cos(q.yaw)-dz*sin(q.yaw),lz=dx*sin(q.yaw)+dz*cos(q.yaw);
  if(q.shape==='line')return abs(lx)<q.w/2+pad&&lz>-pad&&lz<q.len+pad;const an=abs(Math.atan2(lx,lz));return d<q.r+pad&&an<(q.ang||90)/360*PI+(pad>0?.25:0)||d<(q.r1||0)+pad&&an<max((q.ang||90)/360*PI,1.55)}   // 扇: 根もとは前がわ半分ぜんぶに当たる
const clearT=()=>{for(const q of teles)fx.kill(q);for(const a of [orbs,rings,beams])for(const q of a)S.remove(q.m);for(const q of hz)S.remove(q.G);for(const q of ghosts)S.remove(q.g);teles=[];orbs=[];rings=[];beams=[];hz=[];ghosts=[]};
// ---- 判定 ----
function num(pos,v,c=''){const e=nums[ni=(ni+1)%nums.length];const q=pos.clone().project(cam);if(q.z>1)return;e.textContent=v;e.className='num '+c;e.style.left=(q.x*.5+.5)*100+'%';e.style.top=(-q.y*.5+.5)*100+'%';e.style.animation='none';e.offsetWidth;e.style.animation=''}
const nums=[];let ni=0;for(let i=0;i<26;i++){const e=document.createElement('b');e.className='num';$('nums').append(e);nums.push(e)}
const mid=()=>V(b.pos.x,b.pos.y+b.h*.5,b.pos.z);
function dmgBoss(m,post,{c='',big=false,kind='hit'}={}){if(b.hp<=0||mode!=='fight')return;const br=b.broken>0,dm=Math.round(100*m*st.atk*(p.formT>0?1.35:1)*(br?1.6:1)*rnd(.94,1.06));if(guest())net.hit(dm,br?0:post*st.post*(p.formT>0?1.2:1));else b.hp=max(0,b.hp-dm);b.k.shared.flash.value=.28;cnt.dmg+=dm;
  if(!br&&!guest())bpost(post*st.post*(p.formT>0?1.2:1));
  const a=toB()+PI,q=V(b.pos.x+sin(a)*b.radius*.8+rnd(-.4,.4),clamp(p.pos.y+1.1,.6,b.pos.y+b.h*.9)+rnd(-.2,.5),b.pos.z+cos(a)*b.radius*.8+rnd(-.4,.4));
  fx.burst(big?26:9,q,{c:br?'#fff1a8':'#ffd98a',v:big?11:7,up:2,life:.4,size:big?.5:.34});fx.flash(q,{r:big?1.7:.8,c:'#fff3d0',life:.12});num(q,dm,(big?'big ':'')+(br?'brk ':'')+c);au.sfx(hero.mv.ranged?(big?'stb':'sth'):(big?'crit':'hit'),{v:big?.9:.8});
  combo++;comboT=2.2;cnt.max=max(cnt.max,combo);if(p.formT<=0)p.gauge=min(100,p.gauge+(big?2.05:.62));p.mp=min(100,p.mp+(big?.8:.24)*st.mp);stop=max(stop,big?(hero.mv.ranged?.085:.13):hero.mv.ranged?.028:.05);if(big)shk=max(shk,hero.mv.ranged?.35:.6);
  if(b.hp<=0&&!guest())win()}
function bpost(v){if(guest()){net.hit(0,v);return}b.post-=v;b.hitT=0;if(b.post<=0)breakB()}
function breakB(){if(net?.host)net.emit('break');if(b.frz>0)b.frz=.001;b.post=0;b.broken=10;b.gen=null;b.mv=b.lp=null;b.pos.y=0;b.fateT=0;clearT();b.rig.spin=0;b.rig.pose('broken',7);au.sfx('break');stop=.22;shk=.9;fx.ring(b.pos,{r:14,c:'#fff',life:.8,w:.3});fx.burst(90,mid(),{c:'#fff0b0',v:16,up:5,life:1,size:.6});fx.pillar(b.pos,{r:4,h:16,c:'#ffe6a0',life:.9});banner('体幹崩し','brk');cnt.brk++}
function good(kind,src){p.ctr=1.25;p.inv=max(p.inv,.4);p.mp=min(100,p.mp+7*st.mp);if(p.formT<=0)p.gauge=min(100,p.gauge+9.5);const q=V(p.pos.x,p.pos.y+1.1,p.pos.z);
  if(kind==='g'){cnt.jg++;p.dg=3;p.inv=max(p.inv,.55);{const h=min(p.max-p.hp,p.max*.05);if(h>=1){p.hp+=h;num(V(p.pos.x,p.pos.y+2,p.pos.z),'+'+Math.round(h),'heal')}}au.sfx('jguard',{rate:1});stop=.13;shk=max(shk,.45);fx.flash(q,{r:2.2,c:'#fff2b8',life:.22});fx.burst(46,q,{c:'#ffe08a',v:13,up:2,life:.5,size:.45});fx.ring(q,{r:4,c:'#ffe9a8',life:.35,y:0});pop('ジャストガード','g');if(b.broken<=0){b.k.shared.flash.value=.4;bpost((src==='orb'?6:15)*st.post)}}
  else{cnt.jd++;p.dg=min(3,p.dg+1);au.sfx('jdodge');slowT=1.5;fx.ring(q,{r:7,c:'#9fdcff',life:.6,y:0});fx.burst(30,q,{c:'#a8e4ff',v:6,up:1,g:0,life:.8});pop('ジャスト回避','d');if(b.broken<=0){bpost(7*st.post)}}}
function lowPass(){if(p.lpT>0)return;p.lpT=.3;if(p.jt<.5){cnt.jj=(cnt.jj||0)+1;p.ctr=max(p.ctr,1);p.mp=min(100,p.mp+5*st.mp);if(p.formT<=0)p.gauge=min(100,p.gauge+7);au.sfx('jj');fx.ring(V(p.pos.x,.1,p.pos.z),{r:4,c:'#7fd8ff',life:.4});pop('ジャスト跳躍','d');if(b.broken<=0){bpost(5*st.post)}}}
function hurt(dmg,{low=false,wide=false,red=false,src='',x=b.pos.x,z=b.pos.z}={}){
  if(mode!=='fight'||p.st==='dead')return'';if(p.st==='sp'&&p.gp>0&&!low){p.gp=0;p.gpHit=1;good('g',src);return'jg'}if(!low&&p.st==='dodge'&&p.t<st.jd&&!p.jdone){p.jdone=1;good('d',src);return'jd'}if(p.st==='sp'&&p.sp1==='C'||p.st==='form')return'inv';const AR=p.st==='sp'||p.st==='skA'||p.st==='skB';if(p.inv>0&&!(low&&p.st==='dodge')||bot==='god')return'inv';   // 超必殺=無敵 / Q・E=スーパーアーマー(のけぞらない・ダメージ半分)
  if(p.st==='guard'&&!red&&!low){if(p.t<st.jg){good('g',src);p.rig.pose(hero.girl?'parry':'s2',45);p.t=st.jg-.12;p.rec=.12;return'jg'}p.hp-=dmg*(wide?.45:.08)*st.def;p.dg=min(3,p.dg+.5);p.mp=min(100,p.mp+3*st.mp);if(p.formT<=0)p.gauge=min(100,p.gauge+2.5);if(b.broken<=0&&src!=='orb')bpost(3*st.post);au.sfx('guard');fx.burst(12,V(p.pos.x,1.1,p.pos.z),{c:'#c8d4ff',v:6});const a=Math.atan2(p.pos.x-x,p.pos.z-z);p.v.set(sin(a)*4,p.v.y,cos(a)*4);shk=max(shk,.2);if(p.hp<=0)die();return'g'}
  if(p.st==='rev'){setSt('move','idle',12);pop('蘇生が中断された','d')}
  let D=dmg*st.def*(p.formT>0?.8:1)*(AR?.5:1);if(p.sh>0){const q=min(p.sh,D);p.sh-=q;D-=q;num(V(p.pos.x,p.pos.y+2.2,p.pos.z),'盾 -'+Math.round(q),'heal');if(D<=0){au.sfx('guard');fx.flash(V(p.pos.x,p.pos.y+1,p.pos.z),{r:1.8,c:'#ffd9a0'});p.inv=.7;return'g'}}p.hp-=D;cnt.hit++;combo=0;au.sfx('hurt');stop=.11;shk=max(shk,.75);hero.k.shared.flash.value=.5;fx.burst(18,V(p.pos.x,p.pos.y+.95,p.pos.z),{c:'#ff8a7a',v:6,up:1.5,life:.35,size:.36});num(V(p.pos.x,p.pos.y+1.9,p.pos.z),Math.round(D),'me');$('hurt').classList.remove('on');$('hurt').offsetWidth;$('hurt').classList.add('on');
  if(AR&&p.hp>0){p.inv=.5;stop=.04;fx.ring(p.pos,{r:2.4,c:'#ffb45a',life:.3,y:p.pos.y+.9});fx.flash(V(p.pos.x,p.pos.y+1,p.pos.z),{r:1.5,c:'#ffb45a',life:.16});return'h'}const a=Math.atan2(p.pos.x-x,p.pos.z-z);p.v.set(sin(a)*8,p.air?3:0,cos(a)*8);p.inv=1;if(p.hp<=0)die();else if(!['skA','skB','fate','sp'].includes(p.st)){if(src!=='orb'&&!(p.koT>0)&&dmg>=KO*lerp(1.8,3.2,b.L)*DIFF[df()].d){p.v.set(sin(a)*14,6.2,cos(a)*14);p.air=true;p.jumps=2;p.pos.y=max(p.pos.y,.06);p.yaw=a+PI;p.koT=4;p.bl=0;p.inv=2;stop=.15;shk=max(shk,1);au.sfx('break',{v:.45,rate:1.2});fx.ring(p.pos,{r:3.6,c:'#ffd0b0',life:.35,y:p.pos.y+.8});setSt('blow','blow',30)}else setSt('hurt','hurt',40)}return'h'}
const KO=12;   // これ以上の強い技は 吹き飛んでダウン(4秒に1回まで, 起きるまで無敵)
function die(){p.hp=0;setSt('dead','down',7);if(net){p.sg=null;p.sh=0;p.formT=0;p.v.set(0,0,0);if(p.pos.y>0)p.air=true;au.sfx('lose',{v:.6});banner('倒れた　仲間の蘇生を待とう','lose');return}mode='lose';endT=0;ts=.35;au.sfx('lose');au.stopBgm(1.5);banner('灯、消ゆ','lose')}
function win(){ahead(level+1);if(net&&p.st==='dead'){p.hp=p.max*.3;setSt('move','idle',9)}if(b.frz>0){b.frz=0;b.k.shared.flashC.value.set('#ffffff')}cutT=0;mode='win';endT=0;b.gen=null;clearT();b.rig.spin=0;b.rig.pose('broken',4);slowT=0;stop=.25;au.stopBgm(.8);setTimeout(()=>mode==='win'&&au.bgm('victory'),1400);au.sfx('break');fx.pillar(b.pos,{r:6,h:22,c:b.def.color,life:1.6});fx.burst(120,mid(),{c:b.def.color,v:18,up:4,life:1.4,size:.7});p.inv=99}
// ---- 主人公の更新 ----
const G1=[{w:'w1',s:'s1',a:.08,T:.3,m:1,po:.9},{w:'s1',s:'s2',a:.07,T:.28,m:1,po:.9,f:1},{w:'w1',s:'s1',a:.08,T:.3,m:1.15,po:1.1},{w:'w3',s:'s3',a:.17,T:.52,m:2.4,po:3,big:1}],
 A1=[{w:'w1',s:'s1',a:.07,T:.26,m:.95,po:.9},{w:'s1',s:'s2',a:.07,T:.26,m:.95,po:.9,f:1},{w:'w3',s:'s3',a:.16,T:.5,m:2.2,po:3,big:1,slam:1}];
// エルフィンの通常攻撃: 火球→氷塊→雷撃→竜巻。飛んで行って当たった時にダメージ
const FAR=17,SPN=['fire','ice','thunder','fire'];
function castSpell(q){const B=b,w=hero.k.nodes.weaponR.localToWorld(V(0,0,1)),d=flat(p.pos,B.pos),ok=d<B.radius+FAR&&p.pos.y<B.pos.y+B.h+6,F2=p.formT>0?1.25:1,s=F2*(q.big?1.12:1);
  const at=()=>{const m=mid(),a=Math.atan2(p.pos.x-B.pos.x,p.pos.z-B.pos.z),r=B.radius*.55;return V(B.pos.x+sin(a)*r,min(m.y,B.pos.y+2.4),B.pos.z+cos(a)*r)},z=ok?at():V(p.pos.x+sin(p.yaw)*FAR,.6,p.pos.z+cos(p.yaw)*FAR),D=w.distanceTo(z),T=q.el===3?clamp(D/30,.1,.55):clamp(D/38,.07,.45);
  sfxs.spell(q.el,w,z,{T,s,at:ok?at:null,hit:(i,n)=>{if(i===0){if(q.el===3)au.sfx('spin',{v:.9,rate:.8});else au.sfx(SPN[q.el],{v:.6,rate:1.25})}if(ok&&b===B&&mode==='fight')dmgBoss(q.m/n*(p.formT>0?1.35:1),q.po/n,{big:q.big&&i===n-1})}});
  fx.burst(10,w,{c:['#ff9a4a','#bff0ff','#fff2a0','#c8ffe0'][q.el],v:3,up:.5,g:0,life:.35,size:.34});au.sfx('st',{v:.7})}
function swingFx(q,big){const y=p.yaw;if(hero.mv.ranged){const c=p.formT>0?'#ffb060':hero.fc,m=b?mid():V(0,1,0),w=hero.k.nodes.weaponR.localToWorld(V(0,0,1));const dim=new THREE.Color(c).multiplyScalar(.5);fx.burst(big?14:8,w,{c,v:big?4:2.5,up:.5,g:-1,life:.35,size:.26});if(flat(p.pos,b.pos)<b.radius+7){fx.line(w,V(m.x,min(m.y,2),m.z),{c:dim,w:big?.2:q.thrust?.17:.09,life:.2});fx.burst(big?26:12,V(m.x,min(m.y,2),m.z),{c,v:big?8:5,up:2,g:-1,life:.6,size:.32});if(big)fx.pillar({x:m.x,z:m.z},{r:b.radius+.5,h:6,c:dim,life:.45})}
  if(big){fx.ring(p.pos,{r:4.2,c:dim,life:.4,w:.12});fx.burst(16,V(p.pos.x+sin(y)*.6,.1,p.pos.z+cos(y)*.6),{c,v:5,up:3,life:.5,size:.3})}else if(q.turn)fx.slash(V(p.pos.x,p.pos.y+.95,p.pos.z),y,{r:2,ang:6,tilt:.05,flip:true,c,w:.2,life:.28});else if(!q.thrust)fx.slash(V(p.pos.x,p.pos.y+1.05,p.pos.z),y,{n:SL[q.w.slice(0,2)],r:1.9,c,w:.2});else for(let i=1;i<4;i++)fx.burst(3,V(w.x+sin(y)*i*.4,w.y,w.z+cos(y)*i*.4),{c,v:1.5,up:.5,g:0,life:.35,size:.28});au.sfx('st',{v:.8});return}fx.slash(V(p.pos.x,p.pos.y+1.05,p.pos.z),y,big?{n:q.clip&&SL.k4,r:3.1,ang:3,tilt:1.35,life:.28,c:p.formT>0?'#ffb060':'#ffe2a0',w:.5}:q.turn?{r:3,ang:6,tilt:.06,flip:true,life:.3,c:p.formT>0?'#ffb060':'#ffe2a0'}:{n:q.clip&&SL[q.w],r:q.r||2.5,tilt:q.tilt??(q.f?.35:-.4),flip:q.flip??!q.f,c:p.formT>0?'#ffb060':'#ffe2a0'});au.sfx(big?'heavy':q.turn?'spin':'swing',{v:.9})}
const reach=(r=2.7)=>flat(p.pos,b.pos)<b.radius+r+(hero.mv.ranged?3.4:0)&&p.pos.y<b.pos.y+b.h+1.4;
function startAtk(){const tb=A1.length;if(p.cw<=0)p.ci=0;const set=p.air?hero.mv.air:hero.mv.g;if(p.ci>=set.length)p.ci=0;const q=set[p.ci];p.atk={q,done:0};setSt('atk',q.w,40);const d=flat(p.pos,b.pos),gap=d-b.radius-1;if(hero.mv.ranged){if(d<b.radius+FAR+3||lock)p.yaw=toB();p.lunge=0;if(q.el!==undefined)sfxs.mcircle(V(p.pos.x,0,p.pos.z),{r:(q.big?2.1:1.5)*(p.formT>0?1.2:1),y:max(.07,p.pos.y+.03),life:q.T/(p.formT>0?1.22:1)+.28,spin:p.ci%2?-2.2:2.2});return}if(d<b.radius+9.5||lock)p.yaw=toB();p.lunge=gap>0&&gap<8.5?gap/.15:gap<=0?0:7;if(gap>3&&gap<8.5)fx.burst(8,V(p.pos.x,.6,p.pos.z),{c:'#ffd98a',v:3})}
function tryActs(can){
  if(take('fate')&&b.fateT>0&&flat(p.pos,b.pos)<15){startFate();return true}
  if(hero.sp&&b){if(p.gauge>=100&&p.formT<=0&&take('form')){p.gauge=0;startSp('C');return true}if(p.cdA<=0&&take('skA')){p.cdA=hero.sp.A.cd;startSp('A');return true}if(p.cdB<=0&&take('skB')){p.cdB=hero.sp.B.cd;startSp('B');return true}}
  if(!hero.sp&&p.gauge>=100&&p.formT<=0&&take('form')){p.gauge=0;p.formT=st.form;setSt('form','cast',20);p.inv=1.1;au.sfx('burst');fx.pillar(p.pos,{r:2.6,h:13,c:'#ffb050',life:1});fx.burst(80,V(p.pos.x,1,p.pos.z),{c:'#ffc870',v:11,up:5});fx.ring(p.pos,{r:9,c:'#ffc870',life:.7});shk=.5;banner('灯火解放','form');return true}
  if(!hero.sp&&p.cdA<=0&&take('skA')){p.cdA=6.7;setSt('skA','w1',30);p.n=0;p.y0=p.pos.y;au.sfx('burst',{v:.7,rate:1.2});banner('千灯乱舞','sk');return true}
  if(!hero.sp&&p.cdB<=0&&take('skB')){p.cdB=3.3;setSt('skB','dash',40);p.n=0;p.great=0;dashSet();banner('流星五連','sk');return true}
  if(can&&p.mp>=70&&p.hp<p.max&&take('heal')){setSt('heal',hero.girl?'heal':'cast',14);au.sfx('heal');return true}
  if(take('guard')||(I.guard&&p.st==='move'&&!p.air&&p.gcd<=0)){setSt('guard','guard',40);p.gcd=.12;p.rec=0;return true}
  if(I.buf.dodge>0&&p.dg<1){take('dodge');if(!(p.exh>0)){p.exh=.6;pop('息切れ！ ガードで受けよう','d');au.sfx('guard',{v:.35,rate:.6})}}
  if(take('dodge')){p.dg-=1;p.dr=.55;const l=hypot(I.mx,I.mz);p.dy=l>.2?Math.atan2(I.mx,I.mz):p.yaw+PI;p.jdone=0;setSt('dodge',hero.girl?'roll':'dodge',hero.girl?64:34);p.inv=[.13,.20,.3][min(2,Math.floor(p.dg+.01))];au.sfx('dodge',{v:.7});fx.burst(8,V(p.pos.x,p.pos.y+.4,p.pos.z),{c:'#bfe2ff',v:3,g:0});return true}
  if(net&&can&&!p.air&&net.near&&take('rev')){p.rv=net.near;setSt('rev','tend',12);au.sfx('cast',{v:.5});return true}
  return false}
// ---- 必殺技の実行 ----
let cutT=0;
const sfxs=Object.create(fx);for(const m of ['slash','ring','pillar','spikes','bolt','flash','line','spell','mcircle'])sfxs[m]=(...a)=>{if(net)net.emit('fx',m,a);return fx[m](...a)};
const spA={fx,get p(){return p},get b(){return b},get st(){return st},get hero(){return hero},toB:()=>toB(),mid:()=>mid(),dmg:(m,po,o)=>dmgBoss(m,po,o),sfx:(n,o)=>au.sfx(n,o),shake:v=>shk=max(shk,v),stop:v=>stop=max(stop,v),pose:(n,k)=>p.rig.pose(n,k),inv:t=>p.inv=max(p.inv,t),face:(k,t=9)=>{p.fk=k;p.fkT=t},pop:(t,c)=>pop(t,c),
  move:(x,y,z,T)=>{const l=hypot(x,z);if(l>ARENA-.5){x*=(ARENA-.5)/l;z*=(ARENA-.5)/l}p.mv={x0:p.pos.x,y0:p.pos.y,z0:p.pos.z,x,y,z,t:0,T}},
  stun:t=>{if(b.broken>0||b.hp<=0)return false;if(guest()){net.emit('stun',t);return true}b.gen=null;b.mv=b.lp=null;b.pos.y=0;b.fateT=0;b.stun=max(b.stun,t);b.rig.spin=0;b.rig.pose('hurt',14);clearT();if(net)net.emit('clear');return true},
  freeze:(t,q)=>{if(b.frz>0||b.fim>0){if(!q&&!(b.frz>0))pop('今は凍らない　あと'+Math.ceil(b.fim)+'秒','d');return false}if(guest()){if(b.broken>0||b.hp<=0)return false;net.emit('freeze',t);return true}if(!spA.stun(t))return false;b.frz=t;return true},push:(d,a=p.yaw)=>{if(guest()){net.emit('push',d,a);return}b.pos.x+=sin(a)*d;b.pos.z+=cos(a)*d;const l=hypot(b.pos.x,b.pos.z);if(l>ARENA-1){b.pos.x*=(ARENA-1)/l;b.pos.z*=(ARENA-1)/l}},
  form:()=>{p.formT=st.form},cut:function*(){cutin(hero.sp.C.n);cutT=bot||net?0:.95;yield net?.5:.06}};
function cutin(n){const e=$('cutin');if(!e)return;$('cutimg').style.backgroundImage=`url(img/${hero.sp.img}.webp)`;$('cutn').textContent='';const m=n.match(/^(超神聖..)(.+)$/);if(m){const s=document.createElement('span');s.textContent=m[1];$('cutn').append(s,document.createElement('br'),m[2])}else $('cutn').textContent=n;e.className='';e.offsetWidth;e.className='on '+hero.id;au.sfx('cutin')}
function startSp(k){const q=hero.sp[k];p.sp1=k;p.mv=null;p.gp=0;p.y0=p.pos.y;setSt('sp');p.wt=0;p.sg=q.f(spA);if(net)net.emit('sp',k);if(k!=='C')banner(q.n,'sk')}
function dashSet(){const a=toB()+(p.n?rnd(-.5,.5):0),d=flat(p.pos,b.pos)+b.radius+4.2;p.da=a;p.sx=p.pos.x;p.sy=p.pos.y;p.sz=p.pos.z;let x=p.pos.x+sin(a)*d,z=p.pos.z+cos(a)*d;const l=hypot(x,z);if(l>ARENA-.5){x*=(ARENA-.5)/l;z*=(ARENA-.5)/l}p.ex=x;p.ez=z;p.yaw=a;p.t=0;p.hitd=0;p.ok=0;I.buf.skB=I.buf.atk=0;au.sfx('dash')}
function fateB(){b.fateT=0;b.gen=null;b.mv=null;b.lp=null;b.stun=2.6;b.rig.spin=0;b.pos.y=0;b.rig.pose('hurt',12);clearT();if(net?.host)net.emit('clear')}
function startFate(){setSt('fate','jump',20);p.inv=3;p.n=0;if(guest()){b.fateT=0;net.emit('fate')}else fateB();p.sx=p.pos.x;p.sy=p.pos.y;p.sz=p.pos.z;au.sfx('jdodge');banner(b.def.fateName,'fate');cnt.fate++;slowT=0}
function updPlayer(dt){
  p.exh=max(0,(p.exh||0)-dt);p.dr=max(0,(p.dr||0)-dt);if(p.dr<=0&&p.st!=='dodge')p.dg=min(3,p.dg+dt/(p.st==='guard'?.9:1.3));
  p.koT=max(0,(p.koT||0)-dt);p.t+=dt;p.jt=(p.jt??9)+dt;p.lpT=max(0,(p.lpT||0)-dt);p.tj=max(0,(p.tj||0)-dt);if(hero.girl){hero.k.root.rotation.set(0,p.tj>0&&p.air?2*PI*(1-(p.tj/.42)**2):0,0);hero.k.root.position.set(0,0,0)}for(const k of ['inv','cdA','cdB','ctr','cw','formT'])p[k]=max(0,p[k]-dt);p.gcd=max(0,(p.gcd||0)-dt);p.mp=min(100,p.mp+dt*1.0*st.mp);if(p.formT>0){p.hp=min(p.max,p.hp+dt*.8);if(Math.random()<.5)fx.burst(1,V(p.pos.x,p.pos.y+1,p.pos.z),{c:'#ffb050',v:1.5,up:2.5,g:2,spread:.5,size:.3})}
  const F=p.formT>0?1.22:1,l=min(1,hypot(I.mx,I.mz));let ctl=false,grav=26,sw=false;p.sp=0;
  if(p.st==='move'||p.st==='rim0'){ctl=true;
    if(!tryActs(true)){if(p.ctr>0&&flat(p.pos,b.pos)<16&&take('atk')){p.ctr=0;setSt('ctr','wT',50);p.inv=.9;p.yaw=toB();p.lunge=max(0,flat(p.pos,b.pos)-b.radius-1)/.16;au.sfx('dash')}
      else if(take('atk'))startAtk();
      else if(take('jump')){const e=hypot(p.pos.x,p.pos.z);if(e>ARENA-2.4&&p.jumps===0){setSt('rim','dash',30);const a=Math.atan2(p.pos.x,p.pos.z);const s=I.mx*cos(a)-I.mz*sin(a);p.rs=s>=0?1:-1;p.inv=1.1;p.jumps=1;au.sfx('dash',{rate:.9});pop('縁駆け','s')}
        else if(p.jumps<2){const j2=p.jumps>0;p.v.y=j2?9.5:10.5;p.jumps++;p.air=true;p.jt=0;au.sfx('jump',{v:.7});p.rig.pose(j2&&hero.girl?'twirl':'jump',22);if(j2&&hero.girl)p.tj=.42;fx.ring(p.pos,{r:1.8,c:'#fff',life:.3,y:.03})}}}}
  if(p.st==='sp'){grav=0;p.v.set(0,0,0);sw=true;p.gp=max(0,(p.gp||0)-dt);if(p.mv){const q=p.mv;q.t+=dt;const k=min(1,q.t/q.T),e=k*k*(3-2*k);p.pos.set(lerp(q.x0,q.x,e),lerp(q.y0,q.y,e),lerp(q.z0,q.z,e));if(k>=1)p.mv=null}else if(p.pos.y>0&&p.sp1!=='C')p.pos.y=max(0,p.pos.y-dt*14);p.air=p.pos.y>.05;
    p.wt-=dt;let g=0;while(p.sg&&p.wt<=0&&g++<30){const r=p.sg.next();if(r.done){p.sg=null;p.fkT=0;p.inv=max(p.inv,.35);p.ci=0;p.jumps=p.air?1:0;setSt('move',p.air?'fall':'idle',10)}else p.wt+=max(.001,r.value||0)}}
  else if(p.st==='atk'){const q=p.atk.q,k=F;p.rig.cs=k;if(hero.girl){if(q.turn){const e=clamp(p.t*k/(q.T*.72),0,1);hero.k.root.rotation.y=-2*PI*e*e*(3-2*e)}if(q.hop&&!p.air&&p.t*k<q.a-.072)hero.k.root.position.y=sin(clamp(p.t*k/(q.a-.072),0,1)*PI)*.5}const l0=q.clip?max(0,q.a-.11):0,ln=q.clip&&!p.air?max(p.lunge,5):p.lunge;if(hero.mv.ranged)p.v.x=p.v.z=0;else if(p.t*k>=l0&&p.t*k<l0+.15&&ln){p.v.x=sin(p.yaw)*ln;p.v.z=cos(p.yaw)*ln}else{p.v.x*=.7;p.v.z*=.7}if(p.air){p.v.y=q.slam&&p.atk.done?-16:max(p.v.y,-.5)}
    if(!p.atk.done&&p.t*k>=(p.lunge>9?max(q.a,.155):q.a)){p.atk.done=1;if(!q.clip)p.rig.pose(q.s,55);if(q.el!==undefined)castSpell(q);else{swingFx(q,q.big);if(reach(p.air?3.1:2.8)){dmgBoss(q.m,q.po,{big:q.big});if(p.formT>0){fx.slash(mid(),p.yaw+rnd(-1,1),{r:3.4,c:'#ff9a4a',tilt:rnd(-1.4,1.4)});dmgBoss(q.m*.35,.5)}}}}
    sw=q.clip?p.t*k>q.a-.05&&p.t*k<q.a+.11:p.atk.done&&p.t*k<q.a+.14;if(p.atk.done&&(I.buf.guard>0||I.buf.dodge>0||I.buf.skA>0||I.buf.skB>0||I.buf.fate>0||I.buf.form>0)&&tryActs(false));else if(!p.atk.done&&(I.buf.dodge>0||I.buf.guard>0)&&tryActs(false));
    else if(q.clip&&!hero.mv.ranged&&p.atk.done&&p.t*k>q.a+(q.big?.34:.2)&&!(I.buf.atk>0)&&(I.mx||I.mz)){p.ci=0;setSt('move','run',16)}   // 振り終わりは移動で切り上げられる
    else if(p.t*k>=q.T||(p.atk.done&&p.t*k>q.T-.1&&I.buf.atk>0&&!q.big)){p.ci++;p.cw=.45;const set=p.air?hero.mv.air:hero.mv.g;if(p.ci>=set.length)p.ci=0;if(p.ctr<=0&&take('atk'))startAtk();else setSt('move','idle',11)}}
  else if(p.st==='ctr'){if(p.t<.16){p.v.x=sin(p.yaw)*p.lunge;p.v.z=cos(p.yaw)*p.lunge;p.v.y=max(p.v.y,0)}else p.v.multiplyScalar(.75);if(!p.hitc&&p.t>.17){p.hitc=1;p.rig.pose('sT',60);swingFx({},1);fx.line(V(p.pos.x,1.1,p.pos.z),mid(),{c:'#fff0b0',w:.5});if(reach(3.4)){dmgBoss(4.2,8,{big:true,c:'ctr'});pop('反撃','g')}}sw=p.t>.15&&p.t<.4;if(p.t>.48){p.hitc=0;p.ci=0;setSt('move','idle',11)}}
  else if(p.st==='guard'){p.v.x*=.8;p.v.z*=.8;if(p.rec)p.rec-=dt;p.yaw+=wrap(toB()-p.yaw)*min(1,dt*14);if(p.t>.16&&p.rig.name!=='guard'&&p.rig.name!=='parry')p.rig.pose('guard',24);
    if(p.ctr>0&&take('atk')){p.ctr=0;setSt('ctr','wT',50);p.inv=.9;p.yaw=toB();p.lunge=max(0,flat(p.pos,b.pos)-b.radius-1)/.16}else if(I.buf.guard>0&&p.t>.1){I.buf.guard=0;setSt('guard','guard',40)}else if(I.buf.dodge>0||I.buf.skA>0||I.buf.skB>0||I.buf.fate>0||I.buf.form>0)tryActs(false);else if(!I.guard&&p.t>.26)setSt('move','idle',14);p.gcd=.05}
  else if(p.st==='dodge'){ // どの向きでも、進む方向を向いて前転する
    const g=hero.girl,Te=g?.37:.32,v=p.t<.24?17*F:lerp(9,3,clamp((p.t-.24)/.13,0,1));p.v.x=sin(p.dy)*v;p.v.z=cos(p.dy)*v;p.rig.spin=0;p.yaw+=wrap(p.dy-p.yaw)*min(1,dt*30);
    const e=clamp(p.t/(g?.32:.29),0,1),th=2*PI*(e*.55+.45*e*e*(3-2*e)),tk=clamp(p.t/.08,0,1)*(1-clamp((p.t-.24)/.11,0,1)),pv=g?.70:.9,hc=lerp(pv,g?(hero.mv.ranged?.56:.48):.6,tk*tk*(3-2*tk));
    hero.k.root.rotation.set(e<1?th:0,0,0);hero.k.root.position.set(0,hc-pv*cos(th),-pv*sin(th));if(g&&p.t>.24&&p.rig.name==='roll')p.rig.pose('rollU',20);
    const end=()=>{hero.k.root.rotation.set(0,0,0);hero.k.root.position.set(0,0,0)};if(p.t>.22&&p.ctr>0&&I.buf.atk>0){end();p.yaw=toB();setSt('move')}else if(p.t>Te){end();p.fb=.45;setSt('move','idle',14)}}
  else if(p.st==='hurt'){p.v.x*=.92;p.v.z*=.92;if(p.t>.18&&I.buf.dodge>0){tryActs(false)}else if(p.t>.46)setSt('move','idle',12)}
  else if(p.st==='blow'){ // 吹き飛び → 1回はねる → あお向け → ボタンか移動ですぐ起きる(何もしなくても起きる)
    p.inv=max(p.inv,.2);p.jumps=2;const g=hero.girl?.70:.9;if(p.bl<2&&!p.air&&p.t>.1){p.bl++;fx.burst(p.bl<2?16:8,V(p.pos.x,.15,p.pos.z),{c:'#d8d4cc',v:4,up:1.2,g:3,life:.45,size:.5});shk=max(shk,.3);p.t=.1;if(p.bl<2){p.v.y=2.3;p.air=true;p.pos.y=.06;p.rig.pose('lie',16)}else p.rig.pose('lie',14)}
    if(!p.air){const f=exp(-7*dt);p.v.x*=f;p.v.z*=f}
    const want=I.buf.dodge>0||I.buf.jump>0||I.buf.atk>0||I.buf.guard>0||I.buf.skA>0||I.buf.skB>0||I.buf.form>0||l>.3;if(p.bl===2&&(p.t>.16&&want||p.t>.7)){p.bl=3;p.t=0;p.rig.pose('rise',26)}
    if(p.bl<3)p.lr=p.bl?-1.48+(((p.lr??0)+1.48)*exp(-16*dt)):-1.25*clamp(p.t/.3,0,1);
    const th=p.bl===3?p.lr*(1-clamp(p.t/.2,0,1))**1.6:p.lr,hc=lerp(g,.09,clamp(-th/1.48,0,1));hero.k.root.rotation.set(th,0,0);hero.k.root.position.set(0,hc-g*cos(th),-g*sin(th));
    if(p.bl===3&&(p.t>.08&&I.buf.dodge>0||p.t>.24)){hero.k.root.rotation.set(0,0,0);hero.k.root.position.set(0,0,0);p.jumps=0;p.lr=0;p.inv=.7;if(!tryActs(true)&&p.st==='blow')setSt('move','idle',12)}}
  else if(p.st==='heal'){p.v.x*=.8;p.v.z*=.8;if(!p.hd&&p.t>.5){p.hd=1;p.mp-=70;const h=p.max*.42*st.heal;p.hp=min(p.max,p.hp+h);cnt.heal++;num(V(p.pos.x,p.pos.y+2,p.pos.z),'+'+Math.round(h),'heal');fx.pillar(p.pos,{r:1.6,h:5,c:'#8affb0',life:.8});fx.burst(40,V(p.pos.x,.5,p.pos.z),{c:'#a8ffc0',v:3,up:4,g:1,life:1.1,spread:.7})}if(p.t>.68){p.hd=0;setSt('move','idle',10)}else if(I.buf.dodge>0&&tryActs(false))p.hd=0}
  else if(p.st==='form'){p.v.set(0,0,0);if(p.t>.65)setSt('move','idle',12)}
  else if(p.st==='skA'){ // 千灯乱舞: 16連撃+締め
    const N=16,iv=.115;grav=0;p.v.set(0,0,0);const n=min(N,Math.floor(p.t/iv));if(p.n<n&&n<=N){p.n=n;const a=n*2.399+b.yaw,rr=b.radius+1.2;p.pos.set(b.pos.x+sin(a)*rr,.2+b.h*.4*(.5+.5*sin(n*1.7)),b.pos.z+cos(a)*rr);p.air=true;p.yaw=toB();p.rig.pose(n%2?'s1':'s2',60);fx.slash(mid(),a,{r:b.radius+2.4,tilt:rnd(-1.3,1.3),c:n%3?'#ffd98a':'#ff9a5a',life:.3,flip:n%2});au.sfx('swing',{v:.4});dmgBoss(1.0*st.skA,.7);sw=true}
    if(p.t>N*iv+.12&&!p.fin){p.fin=1;p.rig.pose('w3',40);p.pos.set(b.pos.x+sin(b.yaw)*(b.radius+1),b.h+.6,b.pos.z+cos(b.yaw)*(b.radius+1));p.yaw=toB();fx.burst(40,p.pos,{c:'#ffd98a',v:6})}
    if(p.fin===1&&p.t>N*iv+.42){p.fin=2;p.pos.y=0;p.rig.pose('s3',60);fx.pillar(b.pos,{r:3.6,h:18,c:'#ffcf70',life:.9});fx.ring(b.pos,{r:11,c:'#ffd98a',life:.7,w:.3});for(let i=0;i<6;i++)fx.slash(mid(),i*1.05,{r:b.radius+3.4,tilt:rnd(-1.4,1.4),c:'#fff0c0',life:.4});dmgBoss(7*st.skA,9,{big:true});au.sfx('break',{v:.6,rate:1.2});stop=.14;shk=.9}
    sw=sw||p.fin===2;if(p.t>N*iv+.85){p.fin=0;p.inv=.4;setSt('move','idle',10)}}
  else if(p.st==='skB'){ // 流星五連: すれ違う瞬間に押すと威力上昇
    const Tq=.3;grav=0;p.v.set(0,0,0);const k=min(1,p.t/Tq),e=k*k*(3-2*k);p.pos.set(lerp(p.sx,p.ex,e),lerp(p.sy,.35,min(1,k*2)),lerp(p.sz,p.ez,e));p.air=false;sw=true;if(Math.random()<.8)fx.burst(3,V(p.pos.x,p.pos.y+1,p.pos.z),{c:'#ffe0a0',v:1.5,up:0,g:0,life:.5});
    if((take('skB')||take('atk'))&&!p.ok&&p.t>.05)p.ok=abs(p.t-Tq*.5)<.085?2:1;
    if(!p.hitd&&k>=.5){p.hitd=1;p.pend=1}if(p.pend&&(p.ok===2||k>=.8)){p.pend=0;const g=p.ok===2;if(g){p.great++;pop('GREAT ×'+p.great,'s')}fx.line(V(p.sx,1.1,p.sz),V(p.ex,1.1,p.ez),{c:g?'#fff':'#ffcf70',w:g?.55:.32,life:.5});dmgBoss((g?2.9:1.7)*st.skB,g?3:1.8,{big:g})}
    if(p.t>=Tq+.05){p.n++;if(p.n<5)dashSet();else{p.yaw=toB();if(p.great===5)pop('完全流星！','g');p.inv=.35;setSt('move','idle',12)}}}
  else if(p.st==='rim'){ // 縁駆け
    grav=0;const e=ARENA-.2,a=Math.atan2(p.pos.x,p.pos.z)+p.rs*dt*25/e;p.pos.set(sin(a)*e,min(1.7,p.t*8),cos(a)*e);p.yaw=a+p.rs*PI/2;p.sp=14;p.v.set(0,0,0);p.air=true;fx.burst(2,V(p.pos.x,p.pos.y+.2,p.pos.z),{c:'#ffd98a',v:2,g:0,size:.45});
    if(take('atk')){setSt('dive','dash',40);p.inv=.8;p.yaw=toB();p.sx=p.pos.x;p.sy=p.pos.y;p.sz=p.pos.z;au.sfx('dash')}else if(take('jump')||p.t>1.15){p.v.set(sin(a+PI)*7,10,cos(a+PI)*7);setSt('move','jump',16)}}
  else if(p.st==='dive'){grav=0;p.v.set(0,0,0);sw=true;const k=min(1,p.t/.34),a=toB()+PI,rr=b.radius+.9;p.pos.set(lerp(p.sx,b.pos.x+sin(a)*rr,k),lerp(p.sy,.2,k)+sin(k*PI)*3.4,lerp(p.sz,b.pos.z+cos(a)*rr,k));fx.burst(2,p.pos,{c:'#ffc870',v:2,g:0});if(k>=1){p.rig.pose('s3',60);swingFx({},1);dmgBoss(4,6,{big:true});fx.ring(p.pos,{r:6,c:'#ffd98a'});p.v.y=0;setSt('move','idle',7);p.gcd=.1}}
  else if(p.st==='fate'){ // 宿命アクション
    grav=0;p.v.set(0,0,0);const t=p.t;sw=true;if(t<.45){const k=t/.45;p.pos.set(lerp(p.sx,b.pos.x,k),lerp(p.sy,b.h+.4,k)+sin(k*PI)*2,lerp(p.sz,b.pos.z,k));p.yaw=toB()}
    else if(t<1.35){const a=t*13;p.pos.set(b.pos.x+sin(a)*(b.radius+.5),b.h*(.75+.25*cos(t*9)),b.pos.z+cos(a)*(b.radius+.5));p.yaw=a+PI/2;const n=Math.floor((t-.45)/.15);if(n>=p.n){p.n=n+1;p.rig.pose(n%2?'s1':'s2',60);fx.slash(mid(),a,{r:b.radius+2.4,tilt:rnd(-1.4,1.4),c:'#aef0ff',flip:n%2});dmgBoss(1.4,1,{c:'fate'})}}
    else if(t<1.75){p.pos.set(b.pos.x,b.h+2.5,b.pos.z+.1);p.rig.pose('w3',20)}
    else if(p.n<90){p.n=99;p.rig.pose('s3',60);const a=b.yaw;p.pos.set(b.pos.x+sin(a)*(b.radius+1.4),0,b.pos.z+cos(a)*(b.radius+1.4));p.yaw=a+PI;fx.pillar(b.pos,{r:4,h:20,c:'#9fe8ff',life:.9});fx.ring(b.pos,{r:12,c:'#cdf6ff',life:.8,w:.3});dmgBoss(9,16,{big:true,c:'fate'});shk=1;stop=.16}
    else if(t>2.15){p.inv=.6;setSt('move','idle',10)}}
  else if(p.st==='rev'){const a=net?.al.get(p.rv);p.v.set(0,0,0);if(!a||!a.dead||flat(a.pos,p.pos)>3)setSt('move','idle',12);else{p.yaw+=wrap(Math.atan2(a.pos.x-p.pos.x,a.pos.z-p.pos.z)-p.yaw)*min(1,dt*8);if(Math.random()<.3)fx.burst(1,V(a.pos.x+rnd(-.5,.5),.2,a.pos.z+rnd(-.5,.5)),{c:'#a8ffc0',v:.4,up:2.4,g:1,life:1});
    if(p.t>=10){net.emit('rev',p.rv);au.sfx('heal');fx.pillar(a.pos,{r:1.6,h:6,c:'#8affb0',life:.9});setSt('move','idle',10)}else if(I.buf.dodge>0||p.t>.4&&take('rev')){setSt('move','idle',12);tryActs(false)}}}
  else if(p.st==='dead'){p.v.x*=.9;p.v.z*=.9}
  if(ctl&&p.st==='move'){const v=(p.air?8.4:10.2)*F;const tx=I.mx*v,tz=I.mz*v,k=1-exp(-(p.air?5:14)*dt);p.v.x+=(tx-p.v.x)*k;p.v.z+=(tz-p.v.z)*k;p.fb=max(0,(p.fb||0)-dt);if(l>.15)p.yaw+=wrap(Math.atan2(I.mx,I.mz)-p.yaw)*min(1,dt*13);else if(p.fb>0)p.yaw+=wrap(toB()-p.yaw)*min(1,dt*9);
    p.sp=p.air?0:hypot(p.v.x,p.v.z);if(p.air&&I.jump&&p.v.y<-1.6&&p.jumps>0){p.v.y=-1.6;grav=0;if(p.rig.name!=='glide')p.rig.pose('glide',10);if(l>.1){p.v.x=lerp(p.v.x,I.mx*10.5,dt*4);p.v.z=lerp(p.v.z,I.mz*10.5,dt*4)}}
    else if(!p.air){const n=p.sp>1&&l>.1?'run':'idle',c=p.rig.name;if(hero.girl&&c==='run'&&n==='idle'&&p.sp>3)p.rig.pose('stop',17);else if(c!==n&&!(hero.girl&&n==='idle'&&['stop','land','fid1','fid2'].includes(c)))p.rig.pose(n,12);p.idl=n==='idle'?(p.idl||0)+dt:0;if(hero.girl&&p.idl>5){p.idl=0;p.rig.pose(rnd()<.5?'fid1':'fid2',7)}}else if(hero.girl?p.v.y<-2.5&&p.rig.name!=='fall'&&!(I.jump&&p.jumps>0)||p.rig.name==='glide':p.rig.name==='glide')p.rig.pose(hero.girl?'fall':'jump',9)}
  if(!['skB','skA','rim','dive','fate','sp'].includes(p.st)){p.v.y-=grav*dt*(p.st==='atk'&&p.air&&!p.atk.q.slam?.25:1);p.pos.addScaledVector(p.v,dt);if(p.pos.y<=0){if(p.air){au.sfx('land',{v:.8});fx.ring(p.pos,{r:1.6,c:'#fff',life:.25,y:.03});if(p.st==='atk'&&p.atk.q.slam&&p.atk.done){fx.ring(p.pos,{r:4,c:'#ffd98a'})}if(p.st==='move')p.rig.pose(hero.girl?'land':'idle',hero.girl?30:18)}p.pos.y=0;p.v.y=0;p.air=false;p.jumps=0}else if(p.pos.y>.05)p.air=true;
    const d=flat(p.pos,b.pos),mn=b.radius+.5;if(d<mn&&b.pos.y<p.pos.y+1.6&&!(b.mv&&b.mv.thru)){let a=d>.01?Math.atan2(p.pos.x-b.pos.x,p.pos.z-b.pos.z):0;if(p.st==='dodge'||p.air){const a0=Math.atan2(p.pos.x-p.v.x*dt-b.pos.x,p.pos.z-p.v.z*dt-b.pos.z);a=a0+wrap(a-a0)*.4}p.pos.x=b.pos.x+sin(a)*mn;p.pos.z=b.pos.z+cos(a)*mn}}
  const e=hypot(p.pos.x,p.pos.z);if(e>ARENA){p.pos.x*=ARENA/e;p.pos.z*=ARENA/e}
  p.sw=sw}
// ---- 変身: 光に包まれ, 次の姿に入れかわる ----
function formTo(b,i){const f=b.forms[i-1];if(!f||b.form===i)return;b.k.root.visible=false;b.k=f.k;b.rig=f.rig;b.k.root.visible=true;b.form=i;b.h=f.h;b.radius=f.radius;b.color=f.color;b.rig.pose('idle',99);b.rig.update(1/60,{});const c=f.color||b.def.color;fx.flash(V(b.pos.x,b.h*.5,b.pos.z),{r:b.h*1.3,c:'#ffffff',life:.5});fx.ring(b.pos,{r:18,c,life:.9,w:.4});fx.pillar(b.pos,{r:4,h:20,c,life:1.2});fx.burst(110,V(b.pos.x,b.h*.5,b.pos.z),{c,v:15,up:5,life:1.2,size:.7});if($('bn')){$('bn').textContent=f.name||b.def.name;$('bt').textContent=f.title||b.def.title}au.sfx('break',{v:.8});au.sfx('roar',{v:.8,rate:.8});shk=.9}
function* morph(A){const b=A.b,f=b.forms[b.form];A.track(false);clearT();if(net)net.emit('clear');A.say(f.say);A.pose('roarW',7);A.sfx('charge',{v:.8,rate:.6});for(let i=0;i<10;i++){A.fx.pillar(b.pos,{r:1.4+i*.22,h:12,c:f.color,life:.35});A.fx.burst(12,A.at(0,b.h*.5),{c:f.color,v:4,up:3,g:-2,life:.7,spread:1.6});b.k.shared.flashC.value.set(f.color);b.k.shared.flash.value=.12+i*.06;yield .13}b.k.shared.flashC.value.set('#ffffff');formTo(b,b.form+1);b.post=b.pmax;b.nextUlt=true;A.pose('roar',30);yield 1.5;A.pose('idle',6);yield .5}
// ---- ボスの更新 ----
function updBoss(dt){const d=b.def;b.k.shared.flash.value*=exp(-14*dt);b.fateT=max(0,b.fateT-dt);b.hitT+=dt;b.speed=0;
  if(mode!=='fight')return;
  if(guest()){net.G.mirror(dt);return}
  if(b.broken>0){b.broken-=dt;if(Math.random()<.3)fx.burst(1,V(b.pos.x+rnd(-1,1),b.h*.9,b.pos.z+rnd(-1,1)),{c:'#ffe88a',v:1,up:2,g:0,life:.9});if(b.broken<=0){b.broken=0;b.post=b.pmax;b.rig.pose('roar',9);au.sfx('roar',{v:.5});b.wait=1.2;fx.ring(b.pos,{r:9,c:d.color});b.stun=0}return}
  b.fim=max(0,(b.fim||0)-dt);   // とけてから20秒は凍らない
  if(b.frz>0){b.frz-=dt;b.k.shared.flashC.value.set('#8fdcff');b.k.shared.flash.value=max(b.k.shared.flash.value,.42);if(b.frz<=0){b.frz=0;b.fim=20;b.k.shared.flashC.value.set('#ffffff');au.sfx('shatter');fx.burst(80,mid(),{c:'#d8f6ff',v:12,up:4,life:.9});fx.ring(b.pos,{r:8,c:'#bfeeff',life:.5})}}
  if(b.stun>0){b.stun-=dt;if(b.stun<=0){b.rig.pose('idle',7);b.wait=.7}return}
  if(b.hitT>6)b.post=min(b.pmax,b.post+dt*1.2);
  const h=b.hp/b.max,ph=h<.3?3:h<.62?2:1;if(ph>b.ph){b.ph=ph;b.nextUlt=true}if(b.forms[b.form]&&h<b.forms[b.form].at&&!b.gen&&!b.lp){b.gen=morph(b.A);b.wait=0}
  if(b.rig.set.hov&&Math.random()<dt*9)fx.burst(1,V(b.pos.x+rnd(-.9,.9),.35,b.pos.z+rnd(-.9,.9)),{c:'#dff6ff',v:.8,up:-.3,g:0,life:1.1,size:.6});
  if(d.aux&&!b.lp){b.ax=b.ax||[];b.axw=(b.axw??1.5)-dt;if(b.axw<=0&&b.ax.length<7){b.ax.push({g:d.aux(b.A),w:0});b.axw=d.axT[b.form]*rnd(.8,1.2)*(df()===0?1.5:1)}for(let i=b.ax.length-1;i>=0;i--){const q=b.ax[i];q.w-=dt;let n=0;while(q.w<=0&&n++<20){const r=q.g.next();if(r.done){b.ax.splice(i,1);break}q.w+=max(.001,r.value||0)}}}   // 体の技と同時に出す魔法
  if(b.track){const a=wrap(b.A.dir()-b.yaw);b.yaw+=clamp(a,-dt*(3.2+b.L*3),dt*(3.2+b.L*3));b.rig.lag=clamp(-a,-1,1)}
  if(b.mv){const q=b.mv,k0=min(1,q.t/q.T);q.t+=dt;const k=min(1,q.t/q.T),D=q.d*(k-k0);if(q.thru||flat(tg().pos,b.pos)>b.radius+1.2){b.pos.x+=sin(q.yaw)*D;b.pos.z+=cos(q.yaw)*D}if(k>=1)b.mv=null}
  if(b.lp){const q=b.lp;q.t+=dt;const k=min(1,q.t/q.T);b.pos.x=lerp(q.x,q.q.x,k);b.pos.z=lerp(q.z,q.q.z,k);b.pos.y=sin(k*PI)*q.h;if(k>=1){b.lp=null;b.pos.y=0}}
  if(b.gen){b.wait-=dt;let g=0;while(b.wait<=0&&b.gen&&g++<20){const r=b.gen.next();if(r.done){b.gen=null;b.mv=null;b.track=true;b.rig.spin=0;b.rig.pose('idle',7);if(net)net.G.retarget();const pf=[1,.8,.66][b.ph-1],go=b.L*.75*[1,1.15,1.3][b.ph-1]*[.4,1,1.25][df()];   // 上の層ほど間が短く、続けて攻める(最大4連続)
      if((b.ch||0)<3&&Math.random()<go){b.ch=(b.ch||0)+1;b.wait=.05}else{b.ch=0;b.wait=lerp(1.7,.14,b.L)*pf*rnd(.8,1.2)*(df()===0?1.35:1)*(d.wt||1)}}else b.wait+=max(.001,r.value||0)}}
  else{b.wait-=dt;const D=flat(tg().pos,b.pos),want=b.radius+3.4;b.go=D>want+(b.go?0:1.1);if(b.go){const v=d.speed*(D>10?1.5:1);b.pos.x+=sin(b.yaw)*v*dt;b.pos.z+=cos(b.yaw)*v*dt;b.speed=v}else if(D<b.radius+2){b.pos.x-=sin(b.yaw)*1.2*dt;b.pos.z-=cos(b.yaw)*1.2*dt}
    if(b.wait<=0){if(b.nextUlt){b.nextUlt=false;b.gen=d.ult(b.A)}else{const ms=d.moves(b.A).filter(Boolean),far=D>b.radius+6.5;let W=ms.map((m,i)=>i===b.lastM?0:m.w*(m.range==='any'?1:(m.range==='far')===far?1.5:.12)),s=W.reduce((a,c)=>a+c,0)*Math.random(),i=0;while((s-=W[i])>0&&i<W.length-1)i++;b.lastM=i;b.gen=ms[i].f()}b.wait=0}}
  const e=hypot(b.pos.x,b.pos.z),mx=ARENA-b.radius*.6;if(e>mx){b.pos.x*=mx/e;b.pos.z*=mx/e}}
let threat=null;
function updThreats(dt){threat=null;const see=(eta,red,id,kd='')=>{if(eta>=-.02&&(!threat||eta<threat.eta))threat={eta,red,id,kd}};const px=p.pos.x,pz=p.pos.z;
  for(let i=teles.length-1;i>=0;i--){if(!teles[i])continue;const q=teles[i],r0=q.T-q.t;q.t+=dt;place(q);const r=q.T-q.t,on=q.wide||inside(q,px,pz,-.1);if(on)see(r/ts,q.red,q,q.low?'low':q.wide?'wide':'');
    if((q.wide?r<.75&&r0>=.75:r<.42&&r0>=.42)&&!q.quiet&&(q.wide||inside(q,px,pz,2))){au.sfx(q.red?'warnred':q.low?'warnlow':q.wide?'warnwide':'warn',{v:.9});if(q.follow==='boss'){const w=b.A.at(b.radius*.6,b.h*.72);fx.flash(w,{r:1.5,c:q.red?'#ff3048':'#fff0b0',life:.3});fx.burst(10,w,{c:q.red?'#ff3048':'#ffe9a0',v:4,g:0,life:.35})}}
    if(r<=0){fx.kill(q);teles.splice(i,1);q.fire?.(q);if(q.wide)hurt(q.dmg,{wide:true,src:'wide',x:q.x+.01,z:q.z});else if(q.low){if(inside(q,px,pz,-.1)){if(p.pos.y>.5)lowPass();else hurt(q.dmg,{low:true,x:b.pos.x,z:b.pos.z})}}else if(inside(q,px,pz,-.1))hurt(q.dmg*(q.shape==='cone'&&hypot(px-q.x,pz-q.z)<(q.r1||0)?1.2:1),{red:q.red,x:q.x,z:q.z})}}
  for(let i=orbs.length-1;i>=0;i--){const q=orbs[i];if(!q)continue;q.t+=dt;const m=q.m.position;if(q.homing&&!q.back&&q.t<2.2){const w=tg().pos;q.a+=clamp(wrap(Math.atan2(w.x-m.x,w.z-m.z)-q.a),-q.homing*dt,q.homing*dt)}if(q.back)q.a=Math.atan2(b.pos.x-m.x,b.pos.z-m.z);m.x+=sin(q.a)*q.spd*dt;m.z+=cos(q.a)*q.spd*dt;if(!q.back)m.y+=(p.pos.y+1.05-m.y)*min(1,dt*5);let dead=q.t>6||hypot(m.x,m.z)>ARENA+4;if(q.fire){q.m.material.uniforms&&(q.m.material.uniforms.t.value=q.t);q.m.rotation.y=q.a;if((q.k=(q.k||0)+1)%2===0)fx.burst(q.s>.9?3:1,V(m.x-sin(q.a)*q.s*.5,m.y,m.z-cos(q.a)*q.s*.5),{c:b.A.beast?(Math.random()<.5?'#ffb040':'#ff5a2a'):b.A.c,v:1.2,up:.8,g:1,life:.5,size:q.s*.75,spread:q.s*.4})}const D=hypot(px-m.x,pz-m.z);
    if(q.back){if(flat(m,b.pos)<b.radius+.3){dmgBoss(1.8,4,{big:true});dead=true}}
    else{const vr=((px-m.x)*sin(q.a)+(pz-m.z)*cos(q.a)),pr=abs((px-m.x)*cos(q.a)-(pz-m.z)*sin(q.a));if(vr>0&&pr<q.s+.55)see((vr-q.s-.4)/q.spd/ts,q.red,q);
      if(D<q.s+.4){const r=hurt(q.dmg,{red:q.red,src:'orb',x:m.x,z:m.z});if(r==='jg'){q.back=1;q.spd=26;q.t=0;(q.m.material?.color||q.m.material?.uniforms?.c?.value)?.set('#fff2b0')}else if(r!=='jd'&&r!=='inv')dead=true}}
    if(dead){fx.burst(6,m,{c:b.def.color,v:4});S.remove(q.m);const j=orbs.indexOf(q);if(j>=0)orbs.splice(j,1)}}
  for(let i=rings.length-1;i>=0;i--){const q=rings[i];if(!q)continue;q.r+=q.spd*dt;q.m.scale.setScalar(q.r);const D=hypot(px-q.x,pz-q.z);if(D>q.r)see((D-q.r-.3)/q.spd/ts,false,q,'low');if(!q.hit&&abs(D-q.r)<.5){q.hit=true;if(p.pos.y<.6)hurt(q.dmg,{low:true,x:q.x,z:q.z});else lowPass()}if(q.r>34){S.remove(q.m);rings.splice(i,1)}}
  for(let i=beams.length-1;i>=0;i--){const q=beams[i];if(!q)continue;q.t+=dt;q.cd-=dt;const on=q.t>q.warn;if(on)q.yaw+=q.rot*dt;if(q.face)b.yaw=q.yaw;const y=q.low?.32:q.y=lerp(q.y??1.1,max(b.def.set==='beast'?1.3:1.1,p.pos.y+.9),min(1,dt*8));q.m.position.set(b.pos.x+sin(q.yaw)*b.radius,y,b.pos.z+cos(q.yaw)*b.radius);q.m.rotation.y=q.yaw;const fl=on?q.w*.5*(1+.14*sin(q.t*50)):.05+.03*sin(q.t*40);q.m.scale.set(fl,fl,q.len);q.m.material.opacity=on?.75:.6;
    if(on&&Math.random()<.7){const D=rnd(4,q.len);fx.burst(2,V(b.pos.x+sin(q.yaw)*D,.4,b.pos.z+cos(q.yaw)*D),{c:b.def.color,v:4,up:3})}
    const dx=px-b.pos.x,dz=pz-b.pos.z,a=wrap(Math.atan2(dx,dz)-q.yaw),D=hypot(dx,dz),wa=Math.atan2(q.w*.5+.3,D);const lead=(a*Math.sign(q.rot)-wa)/abs(q.rot);if(lead>0&&lead<1.2)see(on?lead/ts:(q.warn-q.t+lead)/ts,!q.low,q,q.low?'low':'');else if(abs(a)<wa&&!on)see((q.warn-q.t)/ts,!q.low,q,q.low?'low':'');
    if(on&&abs(a)<wa&&q.cd<=0){if(q.low){q.cd=.35;if(p.pos.y<.62){q.cd=.7;hurt(q.dmg,{low:true})}else lowPass()}else{q.cd=.7;hurt(q.dmg,{red:true})}}if(q.t>q.warn+q.dur){S.remove(q.m);beams.splice(i,1)}}
  for(let i=hz.length-1;i>=0;i--){if(!hz[i])continue;const q=hz[i],g=q.G.position;q.t+=dt;q.cd-=dt;{const w=tg().pos;q.a+=clamp(wrap(Math.atan2(w.x-g.x,w.z-g.z)-q.a),-.8*dt,.8*dt)}g.x+=sin(q.a)*q.spd*dt;g.z+=cos(q.a)*q.spd*dt;if(hypot(g.x,g.z)>ARENA)q.a=Math.atan2(-g.x,-g.z)+rnd(-.6,.6);q.G.rotation.y=q.kind==='gear'?q.a:0;if(q.G.userData.w)q.G.userData.w.rotation.x+=0,q.G.userData.w.rotation.z-=dt*9;else q.G.children.forEach((m,k)=>{m.material.uniforms.t.value=q.t;m.position.x=sin(q.t*4+k)*.2*k});
    const D=hypot(px-g.x,pz-g.z);if(D<q.r+3)see((D-q.r-.2)/(q.spd+2)/ts,false,q);if(D<q.r+.3&&q.cd<=0){q.cd=1;hurt(q.dmg,{src:'orb',x:g.x,z:g.z})}q.G.scale.setScalar(min(1,q.t*2,(q.dur-q.t)*2+.01));if(q.t>q.dur){S.remove(q.G);hz.splice(i,1)}}
  for(let i=ghosts.length-1;i>=0;i--){const q=ghosts[i];if(!q)continue;q.t+=dt;if(q.on){q.g.position.x+=sin(q.a)*q.v*dt;q.g.position.z+=cos(q.a)*q.v*dt}q.r.update(dt);if(q.on&&q.t>.26||q.t>3){S.remove(q.g);ghosts.splice(i,1)}}}
// 表情: まばたき・気合い・痛がる
let bkT=2;function faceUpd(dt){const m=hero.k.mood;if(!m)return;bkT-=dt;if(bkT<-.11)bkT=rnd(1.6,4.6);p.fkT=max(0,(p.fkT||0)-dt);const s=p.st;m(s==='dead'||s==='hurt'||s==='blow'?'hurt':p.fkT>0?p.fk:s==='atk'&&p.atk.done&&p.atk.q.big||s==='ctr'&&p.t>.16?'shout':s==='heal'||mode==='win'&&endT>2.2&&endT<2.9?'blink':bkT<0?'blink':mode==='fight'||mode==='intro'?'battle':'calm')}
// ---- 1フレーム(論理) ----
function step(dt){T+=dt;for(const k in I.buf)I.buf[k]=max(0,I.buf[k]-dt);
  const g=bot?null:pad();let x=held('right')-held('left')+I.lx,y=held('down')-held('up')+I.ly;if(g){const a=g.axes,D=i=>+(g.buttons[i]?.pressed&&!ctl.padAct(i).length);x+=D(15)-D(14);y+=D(13)-D(12);if(hypot(a[0],a[1])>.2){x+=a[0];y+=a[1]}if(hypot(a[2]||0,a[3]||0)>.2)camOff(-a[2]*dt*3,a[3]*dt*1.6)}
  if(K.ArrowLeft)camOff(dt*2.4,0);if(K.ArrowRight)camOff(-dt*2.4,0);if(K.ArrowUp)camOff(0,-dt);if(K.ArrowDown)camOff(0,dt);
  const l=max(1,hypot(x,y));x/=l;y/=l;I.mx=-x*cos(cy)-y*sin(cy);I.mz=x*sin(cy)-y*cos(cy);I.guard=!!(held('guard')||mG||padHeld(g,'guard'));I.jump=!!(held('jump')||K._tj||padHeld(g,'jump'));
  if(bot)runBot(dt);if(net){stop=0;slowT=0;cutT=0;if(ui){I.mx=I.mz=0;I.guard=false}}
  if(cutT>0){cutT-=dt;return}
  if(stop>0){stop-=dt;fx.update(dt*.3);return}
  slowT=max(0,slowT-dt);const wt=mode==='fight'?(slowT>0?.22:1):1;ts=wt;const bd=dt*wt;
  if(mode==='fight'){fightT+=dt;comboT-=dt;if(comboT<=0)combo=0;updBoss(bd);if(mode==='fight')updPlayer(dt);if(mode==='fight')updThreats(bd)}
  else if(mode==='lose'){if(!net)updPlayer(dt*.5);endT+=dt;if(endT>2.4&&!shown)result(false)}
  else if(mode==='win'){endT+=dt;{const f=exp(-11*dt);p.v.x*=f;p.v.z*=f;if(p.st!=='move')p.v.set(0,0,0);p.v.y=0;p.pos.addScaledVector(p.v,dt);const e=hypot(p.pos.x,p.pos.z);if(e>ARENA-.3){p.pos.x*=(ARENA-.3)/e;p.pos.z*=(ARENA-.3)/e}p.sp=p.air?0:hypot(p.v.x,p.v.z);if(p.sp<.6)p.sp=0;if(hero.girl&&(p.rig.name==='run'&&p.sp<6||['jump','fall','glide','twirl'].includes(p.rig.name)&&p.pos.y<=.02))p.rig.pose(p.rig.name==='run'?'stop':'land',18)}   // 走ったまま勝っても 足を止めてからポーズ
   p.pos.y=max(0,p.pos.y-dt*8);p.air=false;hero.k.root.rotation.x=0;if(hero.girl)hero.k.root.rotation.set(0,0,0);{const w=hero.girl?'win':'idle';if(p.rig.name!==w&&endT>.55){p.rig.cs=1;p.rig.pose(w,7);p.wfx=0}if(hero.id==='astral'&&p.rig.name==='win'){const c=p.rig.clip;if(c&&c.t>.5&&!p.wfx){p.wfx=1;au.sfx('swing',{v:.8,rate:.9});const q=hero.k.nodes.weaponR.localToWorld(V(0,0,.9));fx.burst(16,q,{c:'#ffe2a0',v:5,up:1,life:.45,size:.35})}if(c&&c.t>1.77&&p.wfx===1){p.wfx=2;au.sfx('guard',{v:.45,rate:.75});fx.ring(p.pos,{r:1.6,c:'#ffe2a0',life:.4,y:.03})}p.sw=c&&c.t>.44&&c.t<.62}if(hero.girl&&endT>.4){p.yaw+=wrap(cy+PI-p.yaw)*min(1,dt*6)}}b.pos.y=max(0,b.pos.y-dt*12);const k=clamp((endT-.9)/1.7,0,1),e=k*k*(3-2*k),q=max(.001,1-e);b.g.scale.setScalar(q);b.g.position.set(b.pos.x,b.pos.y,b.pos.z);b.g.visible=k<1;b.k.shared.flash.value=k*.85;if(k<1&&endT>.5)fx.burst(3,V(b.pos.x+rnd(-1,1)*b.radius*q,b.pos.y+rnd(b.h)*.8*q,b.pos.z+rnd(-1,1)*b.radius*q),{c:b.color||b.def.color,v:2.5,up:2.2,g:1,life:.9});if(k>=1&&!b.gone){b.gone=1;fx.ring(b.pos,{r:5,c:b.color||b.def.color,life:.6,w:.25});fx.burst(50,V(b.pos.x,.3,b.pos.z),{c:b.color||b.def.color,v:7,up:4,life:.9});au.sfx('warp',{v:.5})}if(endT>(net?3.6:3.1)&&!shown)result(true)}
  else if(mode==='intro'){introT+=dt;p.sp=0;if(introT>.5&&!b.ro){b.ro=1;b.rig.pose('roar',6);au.sfx('roar',{v:b.A.beast?1:.45,rate:b.A.beast?1:1.4});shk=.4}if(introT>2&&b.ro===1){b.ro=2;b.rig.pose('idle',6)}if(guest()){if(net.bm==='f')startFight();if(introT>1)net.G.mirror(dt)}else if(introT>3.6||skipIntro&&introT>.5&&!net)startFight()}
  if(net)net.G.frame(dt);
  {const o={speed:p.sp,air:p.air?p.v.y*-1:0,free:p.st==='move'||p.st==='rim'};if(hero.girl){const q=hero.lp||(hero.lp=p.pos.clone()),r=hero.k.root,i=1/max(dt,.001),vx=(p.pos.x-q.x)*i,vz=(p.pos.z-q.z)*i,s=sin(p.yaw),c=cos(p.yaw);o.vel={f:clamp(vx*s+vz*c,-12,15),s:clamp(vx*c-vz*s,-12,12),u:clamp((p.pos.y-q.y)*i,-14,12)};q.copy(p.pos);if(p.st==='dodge'){o.vel.f=min(2.5,abs(o.vel.f)*.15);o.vel.s=0;o.vel.u=0}o.turn=p.st==='dodge'?0:clamp(wrap(p.yaw+r.rotation.y-(hero.ly??p.yaw))*i,-9,9);hero.ly=p.yaw+r.rotation.y;const a=wrap(toB()-p.yaw);o.look=mode==='fight'&&abs(r.rotation.y)<.01&&abs(a)<2?a:0;o.ground=!p.air&&p.pos.y<.05&&r.position.y<.01&&!['skA','skB','rim','dive','fate'].includes(p.st)&&!(p.st==='dodge'&&p.t<.35)}if(hero.girl&&p.sw&&p.rig.clip&&dt>0){ // 速い斬り: 1フレームを刻んで刃の跡をなめらかに
      const n=8,w=hero.k.nodes.weaponR;hero.g.position.copy(p.pos);hero.g.rotation.y=p.yaw;for(let i=1;i<=n;i++){p.rig.update(dt/n,o);if(i<n){hero.g.updateMatrixWorld(true);trail.push(1,w.localToWorld(V(0,0,.25)),w.localToWorld(V(0,-.03,1.12)),dt/n)}}hero.tk=dt/n}else{p.rig.update(dt,o);hero.tk=dt}if(hero.girl){if(p.rig.step){p.rig.step=0;if(!p.air&&p.st==='move'&&p.sp>2)au.sfx('step',{v:min(1,p.sp/8)})}faceUpd(dt)}}hero.k.shared.flash.value*=exp(-9*dt);hero.k.shared.glow.value=p.formT>0?3.2:1.7;
  hero.g.position.copy(p.pos);hero.g.rotation.y=p.yaw;hero.g.updateMatrixWorld(true);const w=hero.k.nodes.weaponR;trail.update(p.sw,w.localToWorld(V(0,0,.25)),w.localToWorld(V(0,-.03,1.12)),hero.tk??dt);trail.m.material.uniforms.c.value.set(p.formT>0?'#ff9a4a':'#ffd98a');
  if(!(b.frz>0)){b.rig.update(bd,{speed:b.speed});if(!b.rig.breath){const o=b.k.nodes.chest||b.k.nodes.body;if(o){const q=sin((b.brT=(b.brT||0)+bd)*1.6);o.scale.set(1+.016*q,1+.008*q,1+.034*q)}}}if(mode!=='win')b.g.position.copy(b.pos);b.g.rotation.y=b.yaw;fx.update(dt);
  const th=b.def.theme;if(Math.random()<.35){const a=rnd(6.28),d=rnd(24);fx.burst(1,V(sin(a)*d,rnd(6),cos(a)*d),{c:th.mote,v:.5,up:.3,g:.1,life:3,size:.22})}}
// ---- カメラ ----
const cF=V(0,1,0),cP=V(0,4,18);
let czm=0;   // 必殺の間のカメラ: czm 引く量
function camera(dt){if(window.__cv&&window.__cv(cam,p,b))return;sky.material.uniforms.t.value=T;const ex=dt?1:0;
  if(mode==='intro'){const a=b.yaw+lerp(.9,-.25,min(1,introT/3)),d=b.h*1.7+3;cam.position.set(b.pos.x+sin(a)*d,b.h*lerp(.25,.8,introT/3.6),b.pos.z+cos(a)*d);cam.lookAt(b.pos.x,b.h*.62,b.pos.z);cF.set(p.pos.x,1.5,p.pos.z);cP.copy(cam.position);cy=toB();cp=.3;shake(dt);return}
  cyHold=max(0,cyHold-dt);const D=flat(p.pos,b.pos),big=b.h*.72;if(lock&&cyHold<=0&&mode!=='win'&&D>1.2)cy+=wrap(toB()-cy)*(1-exp(-(p.st==='skB'||p.st==='skA'||p.st==='fate'||p.st==='sp'?1.6:3.4)*dt));if(cyHold<=0)cp+=(.27-cp)*dt*1.5;
  const f=clamp(.42-D*.011,.12,.42),fxx=lerp(p.pos.x,b.pos.x,f),fz=lerp(p.pos.z,b.pos.z,f),fy=lerp(p.pos.y*.55+1.35,b.h*.5,lock?.42:.1);cF.lerp(V(fxx,fy,fz),1-exp(-9*dt));
  {const w=p.st==='sp'&&p.sp1==='C'&&mode==='fight'?1:0;czm+=(w-czm)*(1-exp(-(w?4.5:2.6)*dt));cp=lerp(cp,.13,czm*min(1,dt*6))}   // 大きな火の玉の間は引いて全体を見せる
  const ca=cy+czm*(hero.mv.ranged?0:1.45);let dist=6.4+czm*13+big+min(4,D*.16)+(cam.aspect<1?2.5:0);if(mode==='win'){dist=lerp(dist,11,.5);if(hero.girl){const k=clamp((endT-.5)/1.2,0,1),q=k*k*(3-2*k);dist=lerp(dist,cam.aspect<1?5.2:3.9,q);cp=lerp(cp,.05,q);cF.lerp(V(p.pos.x,.92,p.pos.z),q*.35)}}const tP=V(cF.x-sin(ca)*cos(cp)*dist,max(.5,cF.y+sin(cp)*dist+.35-czm*1.2),cF.z-cos(ca)*cos(cp)*dist);if(czm>.01){const l=hypot(tP.x,tP.z),q=czm*clamp((l-ARENA+4)/3,0,1);if(q>0){const L=min(l,ARENA+5);tP.x*=lerp(1,L/l,czm);tP.z*=lerp(1,L/l,czm);tP.y=max(tP.y,lerp(tP.y,9.5,q))}}   /* 場の外の岩にかくれない様に上から */ cP.lerp(tP,1-exp(-11*dt));cam.position.copy(cP);cam.lookAt(cF.x,cF.y+czm*(hero.mv.ranged?3.6:4.6),cF.z);shake(dt)}
function shake(dt){shk=max(0,shk-dt*2.2);const s=shk*shk*.45;cam.position.x+=rnd(-s,s);cam.position.y+=rnd(-s,s);cam.position.z+=rnd(-s,s)}
// ---- 画面表示 ----
let bnT=0;function banner(t,c){const e=$('banner');e.textContent=t;e.className='';e.offsetWidth;e.className='on '+c;bnT=1.7}
function pop(t,c){const e=$('pop');e.textContent=t;e.className='';e.offsetWidth;e.className='on '+c}
const css=(e,k,v)=>{if(e['_'+k]!==v){e['_'+k]=v;e.style.setProperty(k,v)}},txt=(e,v)=>{if(e._t!==v){e._t=v;e.textContent=v}};
function hud(){
  css($('hp'),'--v',clamp(p.hp/p.max,0,1).toFixed(3));p.hs=lerp(p.hs??1,p.hp/p.max,.06);css($('hp'),'--g',p.hs.toFixed(3));txt($('hpt'),Math.ceil(max(0,p.hp))+' / '+p.max+(p.sh>0?'　盾 '+Math.ceil(p.sh):''));css($('mp'),'--v',(p.mp/100).toFixed(3));css($('fm'),'--v',(p.formT>0?p.formT/st.form:p.gauge/100).toFixed(3));$('fm').classList.toggle('full',p.gauge>=100||p.formT>0);$('hp').classList.toggle('low',p.hp<p.max*.3);
  const bar=b.max/b.bars,left=Math.ceil(b.hp/bar),v=b.hp<=0?0:(b.hp-(left-1)*bar)/bar;css($('bhp'),'--v',v.toFixed(3));b.gs=lerp(b.gs??1,v>(b.gs??1)?1:v,.08);if(v>b.gs)b.gs=v;css($('bhp'),'--g',b.gs.toFixed(3));css($('bhp'),'--c',['#e8483a','#f0923a','#e6c04a','#6fc07a','#4aa8d8','#8a7ae0'][(left+5)%6]);css($('bhp'),'--u',left>1?['#e8483a','#f0923a','#e6c04a','#6fc07a','#4aa8d8','#8a7ae0'][(left+4)%6]:'#1b1722');txt($('bx'),left>0?'×'+left:'');
  css($('bpo'),'--v',(b.broken>0?b.broken/10:max(0,b.post/b.pmax)).toFixed(3));$('bpo').classList.toggle('brk',b.broken>0);$('bpo').classList.toggle('near',b.broken<=0&&b.post/b.pmax<.3);txt($('brk'),b.broken>0?b.broken.toFixed(1):'');$('brk').hidden=!(b.broken>0);
  for(const [id,cd,m] of [['skA',p.cdA,hero.sp?hero.sp.A.cd:6.7],['skB',p.cdB,hero.sp?hero.sp.B.cd:3.3]]){const e=$('c_'+id);css(e,'--v',(cd/m).toFixed(3));e.classList.toggle('rdy',cd<=0);txt(e.querySelector('i'),cd>0?String(Math.ceil(cd)):'')}
  $('c_heal').classList.toggle('rdy',p.mp>=70);css($('c_heal'),'--v',max(0,1-p.mp/70).toFixed(3));$('c_form').classList.toggle('rdy',p.gauge>=100);css($('c_form'),'--v',(p.formT>0?0:1-p.gauge/100).toFixed(3));
  for(let i=0;i<3;i++)css($('dg').children[i],'--v',clamp(p.dg-i,0,1).toFixed(2));$('dg').classList.toggle("no",p.exh>0);
  txt($('cmb'),combo>2?String(combo):'');$('cmbw').classList.toggle('on',combo>2);
  const F=b.fateT>0&&flat(p.pos,b.pos)<15&&mode==='fight';$('fate').classList.toggle('on',F);if(F)txt($('fatet'),b.def.fateName);
  $('ctr').classList.toggle('on',p.ctr>0&&mode==='fight');
  // タイミング輪
  const e=$('tim');if(threat&&threat.eta<.95&&mode==='fight'&&p.inv<=0){const q=V(p.pos.x,p.pos.y+1.05,p.pos.z).project(cam),k=clamp(threat.eta/.95,0,1);e.hidden=false;e.style.transform=`translate(${(q.x*.5+.5)*innerWidth}px,${(-q.y*.5+.5)*innerHeight}px)`;css(e,'--k',(1+k*2.1).toFixed(3));e.className=(threat.red?'red ':threat.kd?threat.kd+' ':'')+(threat.eta<(threat.kd==='low'?.34:threat.red?st.jd:st.jg)?'now':'');txt($('timt'),threat.kd==='low'?'ジャンプ':threat.kd==='wide'?'ジャスト':threat.red?'回避':'ガード')}else e.hidden=true;
  txt($('clock'),Math.floor(fightT/60)+':'+String(Math.floor(fightT%60)).padStart(2,'0'))}
// ---- 進行 ----
let ui=false,shown=false;const show=id=>{for(const e of document.querySelectorAll('.scr'))e.hidden=e.id!==id;$('hud').hidden=!!id&&id!=='pause'};
async function begin(i){ui=false;if(!net)i=Math.min(9,i);level=i;mode='load';au.suspend(false);await needGirl(save.char);show('load');$('loadt').textContent=BOSSES[i].title;bossSrc[BOSSES[i].id]=await loadGLB(BOSSES[i].id);arena(i);mkPlayer();clearT();fx.clear();await mkBoss(i);hero.k.root.position.y=0;hero.g.position.set(0,0,12);cam.position.set(0,4,20);cam.lookAt(0,1,0);render();   // 絵の準備を先にすませる
  if(net&&!(await net.G.wait()))return;hero.k.root.rotation.x=0;hero.k.root.position.y=0;hero.g.scale.setScalar(1);p.pos.set(0,0,12);if(net){const n=net.lb.w.length,k=max(0,net.lb.w.indexOf(net.meId()));p.pos.set((k-(n-1)/2)*2,0,12);p.v.set(0,0,0)}b.pos.set(0,0,-5);p.yaw=toB();b.yaw=0;hero.g.position.copy(p.pos);cnt={dmg:0,jg:0,jd:0,hit:0,brk:0,heal:0,max:0,fate:0};
  fightT=0;combo=0;shown=false;introT=0;skipIntro=false;slowT=0;stop=0;for(const k in I.buf)I.buf[k]=0;mode='intro';show('');$('hud').classList.add('hide');const d=BOSSES[i];$('in_n').textContent=d.name;$('in_t').textContent=(i+1)*10+'層　'+d.title;$('in_l').textContent=d.line;$('intro').classList.add('on');$('bn').textContent=d.name;$('bt').textContent=d.title;au.bgm(d.bk||d.id,i+1);$('tips').hidden=!(!save.tut&&i===0&&!net)}
function startFight(){mode='fight';$('intro').classList.remove('on');$('hud').classList.remove('hide');b.rig.pose('idle',8);b.wait=1.2;cP.copy(cam.position)}
const GR=()=>{const s=(cnt.jg+cnt.jd+(cnt.jj||0))*3+cnt.brk*8+cnt.fate*5-cnt.hit*5+(fightT<300?20:fightT<420?8:0);return s>=95?'S':s>=60?'A':s>=25?'B':'C'};
function result(w){shown=true;if(!w)au.bgm('result');document.exitPointerLock?.();$('hud').classList.add('hide');const f=t=>Math.floor(t/60)+'分'+String(Math.floor(t%60)).padStart(2,'0')+'秒';
  $('r_h').textContent=w?b.def.name+'　撃破':'灯は、消えた';$('r_g').textContent=w?GR():'';$('r_list').innerHTML=[['時間',f(fightT)],['ジャストガード',cnt.jg],['ジャスト回避',cnt.jd],['ジャスト跳躍',cnt.jj||0],['体幹崩し',cnt.brk],['宿命アクション',cnt.fate],['最大コンボ',cnt.max],['被弾',cnt.hit]].concat(w?[]:[['ボス残りHP',Math.ceil(b.hp/b.max*100)+'%']]).map(([a,c])=>`<div><dt>${a}</dt><dd>${c}</dd></div>`).join('');
  $('cards').innerHTML='';$('r_next').hidden=false;
  if(net){$('r_c').textContent=w?'力を合わせて試練を越えた。':'全員が倒れた。';$('r_next').textContent='部屋に戻る';$('r_next').onclick=()=>net&&net.G.back();$('r_ti').hidden=true;$('tips').hidden=true;if(w){au.sfx('win');if(level===save.floor){save.floor=min(10,level+1);save.top=max(save.top,save.floor);store()}}show('res');$('hud').hidden=false;return}$('r_ti').hidden=false;
  if(w){save.tut=1;$('tips').hidden=true;au.sfx('win');const o=save.best[level];if(!o||fightT<o)save.best[level]=Math.round(fightT);const adv=level===save.floor;if(adv)save.floor=min(10,level+1);save.top=max(save.top,save.floor);store();
    if(level<9&&adv){const ix=CARDS.map((_,i)=>i).sort(()=>Math.random()-.5).slice(0,3);$('r_next').hidden=true;$('r_c').textContent='宿命札を一枚、引いてください';for(const i of ix){const e=document.createElement('button');e.className='card';e.innerHTML=`<b>${CARDS[i].n}</b><span>${CARDS[i].d}</span>`;e.onclick=()=>{au.sfx('ok');save.cards.push(i);store();begin(level+1)};$('cards').append(e)}}
    else{$('r_c').textContent=level===9?'10の試練を越えた。塔の頂に灯がともる。':'';$('r_next').textContent=level<9?'次の層へ':'タイトルへ';$('r_next').onclick=()=>level<9?begin(level+1):title()}}
  else{$('r_c').textContent=cnt.jg+cnt.jd<4?'金の輪はガード、赤は回避、青はジャンプ、紫はジャストガードかジャスト回避。輪が重なる瞬間に押してください。':'体幹を崩せば10秒間、一方的に攻められます。大技は残しておきましょう。';$('r_next').textContent='もう一度挑む';$('r_next').onclick=()=>begin(level)}
  show('res');$('hud').hidden=false}
// 最初の1回だけ: 音は操作のあとでないと鳴らせないので、開始画面をはさんでタイトル曲から始める
function startGate(){const e=$('start');if(navigator.webdriver&&!location.search.includes('gate')){e.remove();return}e.hidden=false;if(invOf())e.querySelector('b').textContent='招待された部屋に入る';const go=ev=>{ev.preventDefault?.();ev.stopPropagation?.();removeEventListener('keydown',go,true);au.init().then(()=>au.sfx('ok'));e.classList.add('off');setTimeout(()=>e.remove(),700)};e.addEventListener('click',go,{once:true});addEventListener('keydown',go,true)}
addEventListener('pointerdown',()=>{if(au.idle())au.init()},true);
function title(){mode='title';clearT();fx.clear();if(b){S.remove(b.g);free(b.g);b=null}if(!hero)mkPlayer();au.bgm('title');$('t_sel').hidden=save.top===0;{const c=save.floor>0&&save.floor<10;$('t_cont').hidden=!c;if(c)$('t_cont').lastElementChild.textContent='続きから（'+(save.floor+1)*10+'層）'}dl();show('title')}
// キャラ選択
const CH={astral:{n:'アストラル',j:'戦士',d:'剣で間合いを詰めて戦う。HPが減るほど技が強くなる。',rg:[2.8,'近い'],sp:[['a2','トリプルラッシュ','3回の高速攻撃。HP半分以下で威力1.5倍'],['a3','シールドバッシュ','盾を得て体当たり。受けると威力上昇'],['a1','アストインパクト','HP25%以下で威力2倍の大技']]},
 elfin:{n:'エルフィン',j:'魔法使い',d:'遠くから火・氷・雷・風の魔法で戦う。1発は軽く、うつ間は足が止まる。',rg:[6.2,'遠い'],sp:[['e3','フロストバインド','敵を5秒凍らせる。とけてから20秒は凍らない'],['e2','エクスライトニング','3連の雷。30%で麻痺'],['e1','ブレイブフレア','巨大な火球を落とす大技']]}};
let goLv=0,goNew=false;
function chooser(i,n=false){goLv=i;goNew=n;$('c_note').hidden=!(n&&save.floor>0&&save.floor<10);$('c_note').textContent='最初から始めると、今の冒険の続き（'+(save.floor+1)*10+'層）と宿命札は消えます。';dl();$('c_go').lastElementChild.textContent='出発（'+(i+1)*10+'層）';show('chs')}
function dl(){const c=CH[save.char]?save.char:'astral',d=CH[c],h=stats().hp;for(const id of ['chars','rm_c'])for(const e of $(id).querySelectorAll('[data-c]'))e.setAttribute('aria-pressed',e.dataset.c===c);for(const e of $('diff').children)e.setAttribute('aria-pressed',+e.dataset.d===save.diff);
  document.querySelector('.chb').style.backgroundImage=`url(img/sel_${c}.webp)`;$('c_n').textContent=d.n;$('c_j').textContent=d.j;$('c_d').textContent=d.d;$('c_hv').textContent=h;$('c_hp').style.width=min(100,h/2)+'%';$('c_rv').textContent=d.rg[1];$('c_rg').style.width=d.rg[0]/6.2*100+'%';
  $('c_sp').replaceChildren(...d.sp.map((q,i)=>{const e=document.createElement('div');e.className='spc';e.style.backgroundImage=`url(img/sp_${q[0]}.webp)`;e.innerHTML=`<u>${'QEC'[i]}</u><div><b>${q[1]}</b><span>${q[2]}</span></div>`;return e}))}
const pick=c=>{if(!CH[c])return;save.char=c;store();dl();needGirl(c)};
for(const e of $('chars').querySelectorAll('button'))e.addEventListener('click',()=>{au.sfx('ok');pick(e.dataset.c)});
function pause(){perf();if(net){if(!['fight','intro'].includes(mode))return;ui=!ui;$('p_re').hidden=true;$('p_ti').textContent='部屋を出る';show(ui?'pause':'');$('hud').hidden=false;if(ui)document.exitPointerLock?.();return}$('p_re').hidden=false;$('p_ti').textContent='タイトルへ';if(mode==='fight'){mode='pause';show('pause');$('hud').hidden=false;document.exitPointerLock?.();au.suspend(true)}else if(mode==='pause'){mode='fight';show('');au.suspend(false)}}
document.addEventListener('visibilitychange',()=>{if(document.hidden&&mode==='fight'&&!net)pause()});
const ck=(id,f)=>$(id).addEventListener('click',async()=>{await au.init();au.sfx('ok');f()});
ck('t_go',()=>chooser(0,true));ck('t_cont',()=>chooser(min(9,save.floor)));ck('c_back',()=>show('title'));ck('c_go',()=>{if(goNew){save.floor=0;save.cards=[];store()}begin(goLv)});ck('t_set',()=>{perf();const e=$('t_new');delete e.dataset.c;e.lastElementChild.textContent='進行を最初に戻す';e.hidden=save.top===0;show('set')});
ck('t_new',()=>{const e=$('t_new');if(e.dataset.c){save.floor=save.top=0;save.cards=[];store();delete e.dataset.c;e.hidden=true;dl()}else{e.dataset.c=1;e.lastElementChild.textContent='本当に戻す？もう一度押す'}});
ck('t_sel',()=>{$('list').innerHTML='';BOSSES.forEach((d,i)=>{const e=document.createElement('button'),ok=i<=save.top;e.disabled=!ok;e.innerHTML=`<b>${ok?d.name:'？？？'}</b><span>${ok?d.title:'未踏'}</span><i>${save.best[i]?Math.floor(save.best[i]/60)+':'+String(save.best[i]%60).padStart(2,'0'):''}</i>`;e.style.setProperty('--c',d.color);e.onclick=()=>{au.sfx('ok');chooser(i)};$('list').append(e)});show('sel')});
ck('t_how',()=>show('how'));for(const e of document.querySelectorAll('[data-back]'))e.addEventListener('click',()=>{au.sfx('ok');mode==='pause'||ui?(show('pause'),$('hud').hidden=false):show('title')});
for(const e of $('diff').children)e.addEventListener('click',()=>{save.diff=+e.dataset.d;store();dl()});
ck('p_go',()=>pause());ck('p_how',()=>show('how'));ck('p_re',()=>{au.suspend(false);begin(level)});ck('p_ti',()=>{au.suspend(false);if(net){const n=net;n.leave();quitNet()}title()});ck('r_ti',()=>title());
for(const e of document.querySelectorAll('.v_q')){e.value=save.q||0;e.onchange=()=>{save.q=+e.value;save.ql=0;store();startQ();perf();for(const o of document.querySelectorAll('.v_q'))o.value=e.value}}
for(const [c,k] of [['v_s','sfx'],['v_b','bgm']]){const L=[...document.querySelectorAll('.'+c)];for(const e of L){e.value=au.vol[k]*100;e.oninput=()=>{au.vol[k]=e.value/100;for(const o of L)if(o!==e)o.value=e.value;save.vs=au.vol.sfx;save.vb=au.vol.bgm;au.setVol();store()}}}
$('tipx').onclick=()=>$('tips').hidden=true;$('pb').onclick=()=>pause();
// ---- マルチ: 部屋主がボスを動かし、当たり判定は各自の画面で行う ----
const FXN={icicle:1,snow:1,fallsword:1,crescent:1,spell:1,mcircle:1,flame:1,slash:1,ring:1,pillar:1,spikes:1,bolt:1,flash:1,line:1,burst:1},vec=v=>v&&typeof v==='object'&&typeof v.x==='number'&&Object.keys(v).length<4?V(v.x,v.y||0,v.z||0):v,fin=(v,a,c,d=0)=>typeof v==='number'&&isFinite(v)?clamp(v,a,c):d;
SETS.astral.tend={hips:[20,0,0],chest:[24,0,0],head:[14,0,0],legR:[-84,0,-4],shinR:[92,0,0],legL:[4,0,5],shinL:[88,0,0],armR:[-22,0,-14],foreR:[-34,0,0],handR:[30,0,0],armL:[-52,0,-6],foreL:[-34,0,0]};
SETS.elfin.tend={...SETS.elfin.idle,hips:[18,0,0],chest:[20,0,0],head:[14,0,0],legR:[-84,0,-4],shinR:[92,0,0],legL:[4,0,5],shinL:[88,0,0],armL:[-52,0,-6],foreL:[-34,0,0]};
// 仲間の必殺技を、こちらの画面でも同じ手順で見せる(ダメージや効き目は出さない)
function ghostSp(a,k){const S=a.k&&Object.hasOwn(SP,a.c)&&['A','B','C'].includes(k)?SP[a.c][k]:null;if(!S)return;const no=()=>{},P={get pos(){return a.pos},get yaw(){return a.yaw},set yaw(v){},get hp(){return fin(a.P.h,0,999)},get max(){return fin(a.P.m,1,999,100)},sh:0,gp:0,gpHit:0};
  a.wt=0;a.sg=S.f({p:P,fx,st,get b(){return b},hero:{k:a.k},toB:()=>Math.atan2(b.pos.x-a.pos.x,b.pos.z-a.pos.z),mid:()=>mid(),sfx:(n,o={})=>au.sfx(n,{...o,v:(o.v??1)*.55}),shake:v=>{shk=max(shk,v*.35)},dmg:no,stop:no,pose:no,inv:no,face:no,pop:no,move:no,push:no,form:no,stun:()=>false,freeze:()=>!(b.frz>0||b.fim>0||b.broken>0),cut:function*(){yield .5}})}
function stepSp(a,dt){if(!a.sg)return;if(!b){a.sg=null;return}a.wt-=dt;let g=0;try{while(a.sg&&a.wt<=0&&g++<30){const r=a.sg.next();if(r.done)a.sg=null;else a.wt+=max(.001,r.value||0)}}catch(e){console.error(e);a.sg=null}}
function netG(){let B=null,tgt=null,gid=0,gm={},dieT=0;const me=()=>net.meId(),al=net.al;
  const drop=id=>{const a=al.get(id);if(!a)return;if(a.g)S.remove(a.g);a.el?.remove();a.tag?.remove();a.gone=1;al.delete(id)};
  const G={clear(){for(const id of [...al.keys()])drop(id);B=null;tgt=null;gm={};$('rev').hidden=$('revb').hidden=true},
  target(){if(net.host){const a=tgt&&al.get(tgt);return a&&!a.dead?a:p}const id=B?.g;return id===me()?p:al.get(id)||p},
  retarget(){if(!net.host)return;const L=[...(p.st!=='dead'?[me()]:[]),...[...al].filter(([,a])=>!a.dead&&a.on).map(([i])=>i)],o=L.length>1?L.filter(i=>i!==tgt):L;tgt=o[Math.floor(Math.random()*o.length)]||null},
  // 部屋主: ボスの技の部品を仲間にも伝える
  wrap(b){if(!net.host)return;const A=b.A,w=(n,pre)=>{const f=A[n];A[n]=(...a)=>{net.emit(n,...(pre?pre(a):a));return f(...a)}};for(const n of ['orb','ring','beam','haz','burst','sfx','shake','say','hint'])w(n);
    w('tele',([o])=>[{x:b.pos.x,z:b.pos.z,yaw:b.yaw,...o}]);const f=A.ghost;A.ghost=(x,z,a)=>{const i=++gid,o=f(x,z,a),go=o.go;net.emit('ghost',x,z,a,i);o.go=D=>{net.emit('go',i,D);go(D)};return o};
    A.fx=Object.create(bfx);for(const m in FXN)A.fx[m]=(...a)=>{net.emit('bfx',m,a);return bfx[m](...a)}},
  event(peer,host,n,a){if(!net.on||!b||!p)return;
    if(n==='fx'||n==='bfx'&&host){if(!FXN[a[0]]||!Array.isArray(a[1])||a[0]==='flame'&&n==='fx')return;const q=a[1].map(vec);if(a[0]==='burst')q[0]=fin(q[0],1,90,6);const o=q[q.length-1];if(o&&typeof o==='object'&&!o.isVector3){for(const k in o)if(typeof o[k]==='number')o[k]=clamp(o[k],-50,60);if(o.life)o.life=clamp(o.life,.05,3);if(o.n)o.n=clamp(o.n,1,30)}(n==='fx'?fx:bfx)[a[0]](...q);return}
    if(n==='sp'){const q=al.get(peer);if(q&&mode==='fight')ghostSp(q,a[0]);return}
    if(n==='rev'){if(a[0]===me()&&p.st==='dead'&&mode==='fight'){p.hp=p.max*.5;p.mp=max(p.mp,30);setSt('move','idle',9);p.inv=2.5;au.sfx('heal');fx.pillar(p.pos,{r:1.8,h:7,c:'#8affb0',life:1});fx.burst(40,V(p.pos.x,.6,p.pos.z),{c:'#a8ffc0',v:4,up:4,g:1,life:1});banner('復活！','form')}return}
    if(net.host){if(mode!=='fight')return;if(n==='stun')spA.stun(fin(a[0],0,6));else if(n==='freeze')spA.freeze(fin(a[0],0,6),1);else if(n==='push')spA.push(fin(a[0],-4,4),fin(a[1],-9,9));else if(n==='fate'&&b.fateT>0)fateB();return}
    if(!host)return;const A=b.A;
    if(n==='tele'){const o=a[0]||{};A.tele({...o,T:fin(o.T,.1,20,1),r:o.r===undefined?undefined:fin(o.r,.1,60),dmg:fin(o.dmg,0,400,10)})}
    else if(['orb','ring','beam','haz','burst','shake','hint'].includes(n))A[n](...a);else if(n==='sfx')A.sfx(String(a[0]),a[1]||{});else if(n==='say')banner(String(a[0]).slice(0,30),'ult');
    else if(n==='ghost'){gm[a[3]]=A.ghost(a[0],a[1],a[2])}else if(n==='go')gm[a[0]]?.go(a[1]);else if(n==='clear')clearT();
    else if(n==='break'){clearT();au.sfx('break');shk=.9;fx.ring(b.pos,{r:14,c:'#fff',life:.8,w:.3});fx.burst(90,mid(),{c:'#fff0b0',v:16,up:5,life:1,size:.6});fx.pillar(b.pos,{r:4,h:16,c:'#ffe6a0',life:.9});banner('体幹崩し','brk');cnt.brk++}},
  boss(q){if(!net.on)return;B=q;net.bm=q.m},
  // 仲間の画面: 部屋主のボスをなぞる
  mirror(dt){if(!B)return;const k=1-exp(-13*dt),x=fin(B.x,-40,40),y=fin(B.y,-5,40),z=fin(B.z,-40,40);if(hypot(b.pos.x-x,b.pos.z-z)>9)b.pos.set(x,y,z);b.pos.x+=(x-b.pos.x)*k;b.pos.y+=(y-b.pos.y)*k;b.pos.z+=(z-b.pos.z)*k;b.yaw+=wrap(fin(B.w,-99,99)-b.yaw)*k;
    b.max=fin(B.M,1,1e8,b.max);b.bars=max(1,Math.ceil(b.max/10000));b.hp=fin(B.h,0,b.max);b.pmax=fin(B.O,1,1e4,b.pmax);b.post=fin(B.o,0,b.pmax);b.broken=fin(B.k,0,10);b.stun=fin(B.u,0,9);b.ph=fin(B.p,1,3,1);{const F=Math.round(fin(B.F,0,3,0));if(F!==b.form&&b.forms[F-1])formTo(b,F)}b.fateT=p.st==='fate'?0:fin(B.t,0,9);b.speed=fin(B.v,0,20);b.rig.lag=0;
    const f=fin(B.f,0,9);if(f>0){b.k.shared.flashC.value.set('#8fdcff');b.k.shared.flash.value=max(b.k.shared.flash.value,.42)}else if(b.frz>0){b.k.shared.flashC.value.set('#ffffff');au.sfx('shatter');fx.burst(80,mid(),{c:'#d8f6ff',v:12,up:4,life:.9})}b.frz=f;b.fim=fin(B.j,0,20);
    if(B.q!==b.sq&&typeof B.n==='string'){b.sq=B.q;b.rig.pose(Object.hasOwn(b.rig.set,B.n)?B.n:'idle',fin(B.r,1,99,8))}b.rig.spin=fin(B.i,-2000,2000);
    if(mode==='fight'){if(B.m==='w'){b.hp=0;win()}else if(B.m==='l')G.lose()}},
  lose(){mode='lose';endT=0;clearT();au.sfx('lose');au.stopBgm(1.5);banner('全員が倒れた','lose')},
  damage(a,c){if(!net.on||mode!=='fight'||b.hp<=0)return;b.hp=max(0,b.hp-a);if(b.broken<=0&&c>0)bpost(c);if(b.hp<=0)win()},
  ally(id,P,info){if(!net.on)return;let a=al.get(id);if(!a){a={pos:V(fin(P.x,-30,30),0,fin(P.z,-30,30)),yaw:0,on:1,id};al.set(id,a);a.el=document.createElement('div');a.el.className='al';a.el.innerHTML='<span></span><div><i></i></div>';$('allies').append(a.el);a.tag=document.createElement('div');a.tag.className='tag';a.tag.innerHTML='<span></span>';$('tags').append(a.tag);
      const pr=net.pre?.get(id);net.pre?.delete(id);(pr&&pr[0]===info.c?Promise.resolve(pr[1]):makeGirl(info.c,true)).then(k=>{if(a.gone)return;a.k=k;a.rig=new Rig(k,SETS[info.c]);a.g=new THREE.Group();a.g.add(k.root);S.add(a.g)}).catch(e=>console.error(e))}
    a.P=P;a.n=info.n;a.c=info.c;const d=!!P.d;if(d&&!a.dead&&mode==='fight')pop(info.n+' が倒れた','d');a.dead=d},
  frame(dt){for(const [id,a] of al){stepSp(a,dt);const P=a.P,x=fin(P.x,-30,30),y=fin(P.y,-2,40),z=fin(P.z,-30,30),k=1-exp(-15*dt);if(hypot(a.pos.x-x,a.pos.z-z)>7)a.pos.set(x,y,z);a.pos.x+=(x-a.pos.x)*k;a.pos.y+=(y-a.pos.y)*k;a.pos.z+=(z-a.pos.z)*k;a.yaw+=wrap(fin(P.w,-99,99)-a.yaw)*min(1,dt*16);
      if(a.rig){a.g.position.copy(a.pos);a.g.rotation.y=a.yaw;const r=a.k.root;r.rotation.set(fin(P.rx,-9,9),fin(P.ry,-9,9),0);r.position.set(0,fin(P.py,-3,3),fin(P.pz,-3,3));if(P.q!==a.sq){a.sq=P.q;if(typeof P.n==='string'&&Object.hasOwn(a.rig.set,P.n)&&(P.n!==a.rig.name||P.n!=='idle'&&P.n!=='run'))a.rig.pose(P.n,fin(P.r,1,99,12))}a.rig.cs=fin(P.c,.5,3,1);
        const v=fin(P.v,0,20),air=!!P.i;a.rig.update(dt,{speed:v,air:0,free:P.n==='run'||P.n==='idle',vel:{f:v,s:0,u:0},turn:0,look:null,ground:!air&&a.pos.y<.1&&abs(r.position.y)<.02})}
      const hp=fin(P.h,0,999)/fin(P.m,1,999,100);txt(a.el.firstChild,a.n+(a.dead?'　倒れている':''));a.el.className='al'+(a.dead?' dead':'');css(a.el.querySelector('i'),'width',(clamp(hp,0,1)*100).toFixed(0)+'%');
      const q=V(a.pos.x,a.pos.y+(a.dead?1:1.95),a.pos.z).project(cam);a.tag.hidden=q.z>1||mode==='win';a.tag.className='tag'+(a.dead?' dead':'');a.tag.style.transform=`translate(${(q.x*.5+.5)*innerWidth}px,${(-q.y*.5+.5)*innerHeight-16}px)`;txt(a.tag.firstChild,a.dead?a.n+'　蘇生できる':a.n)}
    let nr=null,nd=2.6;if(mode==='fight'&&p.st!=='dead')for(const [id,a] of al)if(a.dead){const d=flat(a.pos,p.pos);if(d<nd){nd=d;nr=id}}net.near=nr;$('rev').hidden=!nr||p.st==='rev';
    let bar=0,tx='';if(p.st==='rev'){bar=p.t/10;tx=(al.get(p.rv)?.n||'仲間')+' を蘇生中　あと'+Math.ceil(10-p.t)+'秒'}else if(p.st==='dead'&&mode==='fight'){for(const [,a] of al)if(a.P.rt===me()&&a.P.k>0){bar=fin(a.P.k,0,1);tx=a.n+' が蘇生してくれている'}}
    const rb=$('revb');rb.hidden=!tx;if(tx){txt(rb.firstElementChild,tx);css(rb.querySelector('i'),'width',(bar*100).toFixed(0)+'%')}
    if(net.host&&mode==='fight'){const dead=p.st==='dead'&&[...al.values()].every(a=>a.dead);dieT=dead?dieT+dt:0;if(dieT>.6){dieT=0;G.lose()}const t=tgt&&al.get(tgt);if(tgt&&(tgt===me()?p.st==='dead':!t||t.dead))G.retarget()}
    const r=hero.k.root,P={s:net.lb.s,x:p.pos.x,y:p.pos.y,z:p.pos.z,w:p.yaw,rx:r.rotation.x,ry:r.rotation.y,py:r.position.y,pz:r.position.z,h:p.hp,m:p.max,n:p.rig.name,r:p.rig.rate,q:p.rig.sq,c:p.rig.cs||1,v:p.sp,i:p.air?1:0,d:p.st==='dead'?1:0,k:p.st==='rev'?p.t/10:0,rt:p.st==='rev'?p.rv:null};
    net.tick(dt,P,net.host?{s:net.lb.s,F:b.form,x:b.pos.x,y:b.pos.y,z:b.pos.z,w:b.yaw,h:b.hp,M:b.max,o:b.post,O:b.pmax,k:b.broken,u:b.stun,f:b.frz||0,j:b.fim||0,p:b.ph,n:b.rig.name,r:b.rig.rate,q:b.rig.sq,i:b.rig.spin||0,v:b.speed,t:b.fateT,g:tgt&&(tgt===me()||al.has(tgt))?tgt:me(),m:{fight:'f',win:'w',lose:'l'}[mode]||'i'}:null)},
  // 全員の読みこみが終わるまで始めない。仲間の体も先に作っておく
  async wait(){const n=net,s=n.lb.s,go=$('ld_go');n.pre=new Map();$('loadt').textContent='仲間を読みこんでいます';
    await Promise.all(n.list().filter(m=>!m.me&&n.lb.w?.includes(m.id)).map(m=>makeGirl(m.c,true).then(k=>n.pre.set(m.id,[m.c,k])).catch(e=>console.error(e))));if(net!==n||n.lb.s!==s)return false;
    n.ready(s);let skip=false;go.hidden=true;go.onclick=()=>{skip=true};const t0=performance.now();try{for(;;){if(net!==n||n.lb.s!==s)return false;if(n.host?skip||n.allReady():n.lb.g===s)break;
      const w=n.notReady();$('loadt').textContent=(w.length?'読みこみ中：'+w.join('、'):'まもなく始まります');go.hidden=!n.host||performance.now()-t0<40000;await new Promise(r=>setTimeout(r,120))}}finally{go.hidden=true}if(n.host)n.setLb({g:s});return true},
  start(lb){net.begin();net.on=true;net.bm='i';G.clear();begin(lb.l)},
  toRoom(){if(net.on)openRoom()},back(){if(net.host)net.setLb({s:0,l:mode==='win'?min(9,net.lb.l+1,save.top):net.lb.l});openRoom()},
  left(id){if(net.on&&net.lb.w?.includes(id)&&net.host&&b&&(mode==='fight'||mode==='intro')){const n=net.lb.w.length,r=(n-1)/n;b.max*=r;b.hp*=r;b.bars=max(1,Math.ceil(b.max/10000));net.setLb({w:net.lb.w.filter(i=>i!==id)})}const a=al.get(id);if(a)pop(a.n+' が抜けた','d');drop(id)},
  changed(){if(!$('room').hidden)drawRoom()},ended(m){quitNet();title();openMul(m)}};return G}
function quitNet(){if(!net)return;setHash('');net.G.clear();net.on=false;net=null;ui=false;for(const e of [$('allies'),$('tags')])e.replaceChildren()}
setInterval(()=>{if(net?.on&&document.hidden&&b&&p&&['fight','intro','win','lose'].includes(mode)){const n=performance.now(),d=min(1.2,(n-(net.ht||n))/1000);net.ht=n;for(let t=0;t<d&&net;t+=1/30)step(1/30)}else if(net)net.ht=performance.now()},200);   // 画面を隠しても部屋主のボスは止めない
// 招待リンク: ゲームのページの住所 + #room-部屋番号
const HOME=window.claude?.use?'https://claude.ai/artifact/Vo7auwLFR3ASAtRp6fNchs':location.origin+location.pathname,invOf=()=>location.hash.match(/^#room-(\d{6})$/)?.[1],setHash=h=>{if(location.hash.slice(1)!==h)try{location.hash=h}catch{}},invURL=()=>HOME+'#room-'+net.code;
async function joinCode(id){if(net||joining||mode!=='title')return;offL?.();offL=null;show('mul');$('m_name').value=save.nm||'';$('m_code').value=id;$('m_list').replaceChildren();$('m_new').disabled=true;$('m_msg').textContent='部屋 '+id+' につないでいます…';const ns=await connect();if(!ns)return openMul();const h=await find(id);if(net||$('mul').hidden)return;if(!h){setHash('');return openMul('部屋 '+id+' が見つかりません。部屋が閉じたか、番号が違います。')}await enter(false,id,h);if(!net){setHash('');openMul($('m_msg').textContent)}}
addEventListener('hashchange',()=>{const i=invOf();if(i&&i!==net?.code)joinCode(i)});
$('m_in').addEventListener('click',()=>{const c=$('m_code').value.normalize('NFKC').replace(/\D/g,'');if(c.length===6)joinCode(c);else $('m_msg').textContent='部屋番号は6けたの数字です。'});$('m_code').addEventListener('keydown',e=>{if(e.key==='Enter')$('m_in').click()});
$('rm_cp').addEventListener('click',async()=>{const e=$('rm_cp'),u=$('rm_url');u.value=invURL();try{await navigator.clipboard.writeText(u.value);e.textContent='コピーしました'}catch{u.hidden=false;u.focus();u.select();e.textContent='下のリンクをコピー'}setTimeout(()=>e.textContent='招待リンクをコピー',2500)});
$('rm_name').addEventListener('change',()=>{save.nm=$('rm_name').value.trim().slice(0,10);store();net?.setMe({n:save.nm||'冒険者'});drawRoom()});
let offL=null;const myName=()=>($('m_name').value.trim()||'冒険者').slice(0,10);
async function openMul(msg){offL?.();offL=null;show('mul');$('m_name').value=save.nm||'';$('m_list').replaceChildren();$('m_new').disabled=true;$('m_msg').textContent=msg||'つないでいます…';const ns=await connect();if($('mul').hidden)return;
  if(!ns){$('m_msg').textContent='通信につながりませんでした。少し待ってから、もう一度お試しください。';return}
  $('m_msg').textContent=msg||'部屋を立てるか、募集中の部屋に入ってください。最大'+MAX+'人です。';$('m_new').disabled=false;offL=lobby(L=>{const box=$('m_list');box.replaceChildren();if(!L.length){const e=document.createElement('p');e.textContent='今は募集中の部屋がありません。';box.append(e)}for(const r of L){const e=document.createElement('button'),t=document.createElement('b'),d=document.createElement('small'),n=document.createElement('i');t.textContent=r.n+' の部屋';d.textContent=(r.l+1)*10+'層　'+BOSSES[r.l].name+(r.s?'　戦闘中（終わるまで部屋で待つ）':'');n.textContent=r.c+' / '+MAX;e.append(t,n,d);e.disabled=r.c>=MAX;e.onclick=()=>enter(false,r.id,r.host);box.append(e)}},()=>{$('m_msg').textContent='通信が切れました。ページを開き直してください。';$('m_new').disabled=true})}
let joining=false;async function enter(host,id,hp){if(joining||net)return;joining=true;au.sfx('ok');save.nm=$('m_name').value.trim().slice(0,10);store();$('m_msg').textContent=host?'部屋を立てています…':'部屋に入っています…';const n=new Net(null);net=n;n.G=netG();if(host)n.lb.l=min(9,save.floor);try{await n.open(host,id,hp,{n:myName(),c:save.char});if(net!==n)throw Error('gone');if(host)n.setLb({d:save.diff});offL?.();offL=null;setHash('room-'+id);openRoom()}catch(e){if(net===n){n.alive=false;net=null}if(e.message!=='gone')$('m_msg').textContent=e.message==='full'?'この部屋は満員です。':'入れませんでした。少し待ってからもう一度押してください。'}joining=false}
function openRoom(){if(!net)return;net.on=false;net.idle();ui=false;mode='title';clearT();fx.clear();net.G.clear();if(b){S.remove(b.g);free(b.g);b=null}document.exitPointerLock?.();$('banner').className='';au.bgm('title');dl();$('rm_id').textContent=net.code;$('rm_url').hidden=true;$('rm_name').value=net.me.n;show('room');drawRoom()}
function drawRoom(){if(!net)return;ahead(net.lb.l);for(const m of net.list())if(!m.me){loadGirl('models/'+GIRLS[m.c].model+'_lite.glb').catch(()=>{});loadGirl('models/'+GIRLS[m.c].weapon+'.glb').catch(()=>{})}const L=net.list(),h=L.find(m=>m.host);$('rm_t').textContent=(h?.n||'')+' の部屋';$('rm_m').textContent=net.host?`ボスの体力は人数分になります（今は${L.length}倍）。画面を閉じると部屋もなくなります。`:net.lb.s?'戦闘中です。終わるまで待ってください。':'部屋主の出発を待っています。';
  $('rm_l').replaceChildren(...Array.from({length:MAX},(_,i)=>{const m=L[i],e=document.createElement('div');e.className='pl'+(m?'':' no');const im=document.createElement('img'),t=document.createElement('b'),r=document.createElement('em');im.alt='';if(m){im.src='img/fc_'+m.c+'.webp';t.textContent=m.n;r.textContent=(m.host?'部屋主':'')+(m.me?(m.host?'・':'')+'自分':'')}else{im.style.visibility='hidden';t.textContent='空き'}e.append(im,t,r);return e}));
  const l=net.lb.l;$('rm_f').textContent=(l+1)*10+'層　'+BOSSES[l].name;$('rm_p').hidden=$('rm_n').hidden=$('rm_go').hidden=!net.host;$('rm_p').disabled=l<=0;$('rm_n').disabled=l>=min(9,save.top)}
ck('t_mul',()=>openMul());ck('m_back',()=>{offL?.();offL=null;show('title')});$('m_new').addEventListener('click',()=>enter(true,code()));
for(const e of $('rm_c').children)e.addEventListener('click',()=>{au.sfx('ok');pick(e.dataset.c);net?.setMe({c:save.char})});
for(const [id,d] of [['rm_p',-1],['rm_n',1]])ck(id,()=>{if(net?.host){net.setLb({l:clamp(net.lb.l+d,0,min(9,save.top))});drawRoom()}});
ck('rm_x',()=>{const n=net;n?.leave();quitNet();title();openMul()});
ck('rm_go',()=>{if(!net?.host||net.on)return;const s=Date.now()%1e9|0||1;net.setLb({s,g:0,d:save.diff,w:net.list().map(m=>m.id)});net.G.start(net.lb)});
$('rev').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();press('rev')});
// ---- 検証用の自動操作 ----
function runBot(dt){const B=runBot;B.t=(B.t||0)-dt;const D=flat(p.pos,b.pos),skill=B.skill??.7;let mv=0;I.guard=false;
  if(threat&&threat.eta<.7&&B.id!==threat.id){B.id=threat.id;B.err=Math.random()<skill?rnd(.02,.13):rnd(.16,.6);B.do=threat;B.miss=Math.random()>.62+skill*.36}
  if(threat&&threat.kd==='low'&&!B.miss&&threat.id===B.id&&threat.eta<B.err+.13&&!p.air){B.miss=true;press('jump')}else if(threat&&threat.kd!=='low'&&threat.id===B.id&&!B.miss&&threat.eta<B.err&&p.st!=='skA'&&p.st!=='skB'){B.id2=threat.id;press(threat.red?'dodge':'guard');B.miss=true}
  if(p.hp<p.max*.5&&p.mp>=70&&(!threat||threat.eta>.8)&&p.st==='move')press('heal');
  if(b.fateT>0&&Math.random()<dt*1.6)press('fate');if(p.gauge>=100)press('form');
  if(p.cdA<=0&&D<b.radius+5&&(b.broken>0||b.post>40))press('skA');if(p.cdB<=0&&D<14&&Math.random()<dt*2)press('skB');if(p.st==='skB'&&p.t>.12&&!p.ok&&Math.random()<dt*9)press('atk');
  if(B.t<=0&&p.st!=='skB'&&(!threat||threat.eta>.35)){if(D<b.radius+8)press('atk');B.t=rnd(.16,.34)/(.5+skill*.6)}
  const a=toB();if(D>b.radius+3&&(!threat||threat.eta>.5)){I.mx=sin(a);I.mz=cos(a)}else{I.mx=I.mz=0}}
window.__t={get cm(){return cam},rd:()=>render(),bot:(s=.7)=>{bot=1;runBot.skill=s},begin,step,get s(){return{mode,fightT,hp:p?.hp,bhp:b?.hp,max:b?.max,cnt,ph:b?.ph,bst:b?.broken}},run(sec){const n=Math.round(sec*60);for(let i=0;i<n;i++){if(mode==='win'||mode==='lose')break;step(1/60)}return this.s},draw(){hold=true;camera(1/60);if(p&&b&&mode!=='title')hud();render()},hold:v=>hold=v,pose:(n)=>{b.rig.pose(n,99)},get p(){return p},get b(){return b},get net(){return net},nobot(){bot=0;I.mx=I.mz=0;I.guard=false},kill(){die()},win(){win()},hurt(d){return hurt(d)},get err(){return errs},press,skip(){skipIntro=true},cam(n=60){for(let i=0;i<n;i++)camera(1/60)},save,res:result,set mode(m){mode=m},form:i=>formTo(b,i)};
const errs=[];addEventListener('error',e=>errs.push(e.message));let hold=false;
// コントローラーの「戻る」
function padBack(e){if(e.id==='pause'){pause();for(let i=0;i<20;i++)padPrev[i]=true;return}const q=[...e.querySelectorAll('[data-back],#c_back,#m_back')].find(x=>x.offsetParent);if(q)q.click()}
ck('t_keys',()=>{ctl.draw();show('keys')});ck('p_keys',()=>{ctl.draw();show('keys');$('hud').hidden=false});ck('k_def',()=>ctl.reset());ctl.label();
// ---- ループ ----
const render=()=>comp.render();let lt=0,slowN=0,FT=[];
const ahead=i=>{const d=BOSSES[i];if(d)for(const k of [d.id,...(d.forms||[]).map(f=>f.id)])loadGLB(k).catch(()=>{})};
function loop(t){requestAnimationFrame(loop);if(hold)return;const raw=(t-lt)/1000||.016,dt=min(.05,raw);lt=t;
  if(!['fight','intro','load'].includes(mode)||ui){ctl.menu(dt,padBack);const g=ctl.gp();if(g&&!['win','lose'].includes(mode))g.buttons.forEach((b,i)=>padPrev[i]=b.pressed)}
  if(mode==='load'||mode==='title')return;
  if(mode!=='pause'){step(dt);if(p&&b&&mode!=='title'){camera(dt);hud()}}
  render();if(mode==='fight'){FT.push(raw);if(FT.length>=45){const m=FT.sort((a,b)=>a-b)[22];FT=[];fps=Math.round(1/m);if(m>.0205&&!save.q){if(++slowN>=2&&ql<QL.length-1){slowN=0;quality(ql+1);save.ql=ql;store()}}else slowN=0}}else FT=[]}
(async()=>{startQ();let n=0;const all=['props'];const pg=()=>{$('lb').style.setProperty('--v',++n/all.length)};const [pp]=await Promise.all(all.map(k=>loadGLB(k).then(r=>(pg(),r))));if(!CH[save.char])save.char='astral';await needGirl(save.char);if(!girlK[save.char])throw Error('chara');propsSrc=dress(pp,{outline:.02,rim:'#889'});for(const k of ['floor','pillar','broken','lantern','arch','crystal','gearp','thorn','books','sword','rock','tower'])propsSrc.nodes[k].traverse(o=>{if(o.isMesh)o.receiveShadow=true});
  if(TOUCH)initTouch();title();$('soft').hidden=!SOFT;startGate();if(invOf())joinCode(invOf());requestAnimationFrame(loop);ahead(min(9,save.floor|0));window.__ready=1})().catch(e=>{$('loadt').textContent='読み込みに失敗しました。ページを再読み込みしてください。';console.error(e)});
