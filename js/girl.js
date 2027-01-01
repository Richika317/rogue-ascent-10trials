// 三面図から作ったキャラ・武器の読み込み(骨つき, 絵を貼ったトゥーン素材)
import {hojo} from './hojo.js';import * as THREE from 'three';
import {celSkin,celDress,light} from './cel.js';import * as celE from './cel_e.js';
import {GLTFLoader} from '../lib/GLTFLoader.js';
import {weave,Cape} from './cape.js';
import {split,share} from './karui.js';
import {clone} from '../lib/SkeletonUtils.js';
const L=new GLTFLoader();L.register(p=>{p.textureLoader=new THREE.TextureLoader(p.options.manager);return{name:'plain_tex'}});
const ramp=new THREE.DataTexture(new Uint8Array([176,176,205,238,255,255,255,255]),8,1,THREE.RedFormat);ramp.minFilter=ramp.magFilter=THREE.NearestFilter;ramp.needsUpdate=true;
const cache={};
// 背骨を足す: 胸のまん中に骨 up を入れ、胸の重みを高さでなめらかに分ける(初期姿勢では形は変わらない)
function spine(sc){let ch=null,hd=null;sc.traverse(o=>{if(o.isBone){if(o.name==='chest')ch=o;if(o.name==='head')hd=o}});if(!ch||!hd||sc.userData.up)return;sc.userData.up=1;sc.updateMatrixWorld(true);
  const a=ch.getWorldPosition(new THREE.Vector3()),b=hd.getWorldPosition(new THREE.Vector3()),H=b.y-a.y,up=new THREE.Bone();up.name='up';const kids=ch.children.filter(o=>o.isBone);up.position.copy(ch.worldToLocal(new THREE.Vector3(a.x,a.y+H*.42,a.z-.01)));ch.add(up);up.updateMatrixWorld(true);for(const o of kids)up.attach(o);up.updateMatrix();
  const y0=a.y+H*.14,y1=a.y+H*.74,done=new Set(),sk=new Map();sc.traverse(m=>{if(!m.isSkinnedMesh)return;const S=m.skeleton,ci=S.bones.indexOf(ch);if(ci<0)return;const ui=S.bones.length;
    if(!sk.has(S)){sk.set(S,new THREE.Skeleton([...S.bones,up],[...S.boneInverses,up.matrix.clone().invert().multiply(S.boneInverses[ci])]))}
    const g=m.geometry;if(!done.has(g)){done.add(g);const P=g.attributes.position,J=g.attributes.skinIndex,W=g.attributes.skinWeight;for(let i=0;i<P.count;i++){const j=[0,1,2,3].map(e=>J.getComponent(i,e)),w=[0,1,2,3].map(e=>W.getComponent(i,e));let c=-1;for(let e=0;e<4;e++)if(j[e]===ci&&w[e]>0)c=e;if(c<0)continue;const t=Math.min(1,Math.max(0,(P.getY(i)-y0)/(y1-y0))),q=t*t*(3-2*t);if(q<=.004)continue;if(q>=.996){J.setComponent(i,c,ui);continue}
        let f=-1,mn=9;for(let e=0;e<4;e++)if(e!==c&&w[e]<mn){mn=w[e];f=e}const all=w[c]+w[f];J.setComponent(i,f,ui);W.setComponent(i,f,all*q);W.setComponent(i,c,all*(1-q))}J.needsUpdate=W.needsUpdate=true}
    m.bind(sk.get(S),m.bindMatrix)})}
export function loadGirl(url){const f=k=>L.loadAsync(url).then(g=>(share(split(g.scene)),spine(g.scene),hojo(g.scene),!/sword|staff/.test(url)&&weave(g.scene,url.match(/astral|elfin/)?.[0]),g)).catch(async e=>{if(k>2)throw e;await new Promise(r=>setTimeout(r,700*k));return f(k+1)});return cache[url]||(cache[url]=f(1).catch(e=>{delete cache[url];throw e}))}
export function paint(root,shared,{line=.0032,skin=false}={}){
  root.traverse(o=>{if(!o.isMesh||o.userData.done)return;const map=o.material.map;map.anisotropy=4;map.colorSpace=THREE.SRGBColorSpace;
    const m=new THREE.MeshToonMaterial({map,vertexColors:!!o.geometry.attributes.color,gradientMap:ramp,alphaTest:.5});
    m.onBeforeCompile=s=>{s.uniforms.uFlash=shared.flash;s.uniforms.uFlashC=shared.flashC;s.uniforms.uRim=shared.rim;
      s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uFlash;uniform vec3 uFlashC,uRim;').replace('#include <opaque_fragment>','float fr=1.-max(dot(normal,normalize(vViewPosition)),0.);outgoingLight+=uRim*smoothstep(.7,.95,fr)*.16;{float sg_=dot(outgoingLight,vec3(.3,.59,.11));outgoingLight=uFlash<0.?mix(outgoingLight,mix(vec3(sg_),outgoingLight,.30)*uFlashC*.72+uFlashC*(sg_*.55+.07),-uFlash):mix(outgoingLight,uFlashC,uFlash);};\n#include <opaque_fragment>')};
    m.customProgramCacheKey=()=>'girl';o.material=m;o.castShadow=true;o.frustumCulled=false;o.userData.done=1})}

// ゲーム用: 骨を名前で引けるようにし、武器を手に持たせる
export const GIRLS={astral:{n:'アストラル',model:'astral',cel:1,me:[[[-.0397,1.3777,.0875],[.0396,1.3777,.0875]],[6.006,-7.285],[.0006,.5]],weapon:'astral_sword',grip:.330,h:1.0},elfin:{n:'エルフィン',model:'elfin',cel:1,eye:[[.368,4.18,.251],[.501,2.8,.24],[.185,.100]],me:[[[-.0414,1.299,.0685],[.0433,1.299,.0685]],[5.686,-6.386],[.0006,.5]],hy:1.329,weapon:'elfin_staff',wcel:1,flip:1,grip:.2,ws:1.14,h:1.0},iya:{n:'イーヤ',model:'iya',cel:1,hy:1.45,weapon:'iya_staff',wcel:1,flip:1,grip:.2,h:1.0}};
// lite: 仲間用。軽い体を複製して使う
// 剣のふさ飾り: 剣から切り分けて, 重さで下にたれるようにする (つけ根 = つばの はし)
const TP=[-.075,.232,0];
function splitTassel(sc){const old=sc.getObjectByName('tassel');if(old)return old;let M=null;sc.traverse(o=>{if(o.isMesh&&!M)M=o});if(!M)return null;const g=M.geometry.clone(),P=g.attributes.position,I=g.index.array,A=[],B=[];for(let i=0;i<I.length;i+=3){let x=-9,y=-9;for(let j=0;j<3;j++){x=Math.max(x,P.getX(I[i+j]));y=Math.max(y,P.getY(I[i+j]))}(y<.236&&x<(y>.11?-.059:-.043)?B:A).push(I[i],I[i+1],I[i+2])}
  if(!B.length)return null;const h=g.clone();g.userData={};h.userData={};g.setIndex(A);h.setIndex(B);M.geometry=g;const t=new THREE.Mesh(h,M.material);h.translate(-TP[0],-TP[1],-TP[2]);t.name='tassel';t.position.set(...TP);M.add(t);return t}
const _tq=new THREE.Quaternion(),_ta=new THREE.Vector3(),_tb=new THREE.Vector3(),_td=new THREE.Vector3(0,-1,0);
function hang(t){const c=new THREE.Vector3(0,-1,0),l=new THREE.Vector3(),v=new THREE.Vector3();let on=0;return dt=>{if(!(dt>0))return;t.parent.updateWorldMatrix(true,false);_ta.set(...TP).applyMatrix4(t.parent.matrixWorld);if(!on||_ta.distanceTo(l)>1.5){l.copy(_ta);v.set(0,0,0);on=1}_tb.copy(_ta).sub(l).divideScalar(dt);l.copy(_ta);v.lerp(_tb,1-Math.exp(-14*dt));   // c = 今の向き(世界)。動きに遅れて なびく
  _tb.set(-v.x*.09,-1-v.y*.05,-v.z*.09).normalize();c.lerp(_tb,1-Math.exp(-11*dt)).normalize();t.parent.getWorldQuaternion(_tq).invert();_tb.copy(c).applyQuaternion(_tq);const u=(_tb.y+1)/2;t.position.set(TP[0]-.012*u,TP[1]+.01*u,(_tb.z<0?-1:1)*.034*u);if(_tb.y>.999)_tb.z+=.03;t.quaternion.setFromUnitVectors(_td,_tb.normalize())}}
const KARUI=matchMedia('(pointer:coarse)').matches||/[?&]mid\b/.test(location.search);   // スマホ・タブレットは 軽い版(三角 約1/3, 通信 約1/3)
export async function makeGirl(id,lite=false){light.amb.value.setRGB(.84,.805,.785);const d=GIRLS[id];let [a,w]=await Promise.all([loadGirl('models/'+d.model+(lite?'_lite':KARUI&&!d.old?'_mid':'')+'.glb'),loadGirl('models/'+d.weapon+'.glb')]);if(lite){a={scene:share(clone(a.scene))};w={scene:w.scene.clone(true)}}
  const tas=id==='astral'?splitTassel(w.scene):null;const shared={flash:{value:0},flashC:{value:new THREE.Color('#fff')},glow:{value:1.7},rim:{value:new THREE.Color('#ffe9d8')}},root=new THREE.Group();root.add(a.scene);d.old?celE.celSkin(a.scene,shared,.0016,d.hy):d.cel?celSkin(a.scene,shared,.0016,d.hy,lite):paint(a.scene,shared);const wp=d.wcel?(d.old?celE.celDress:celDress)(w.scene,.0013).root:(paint(w.scene,shared),w.scene);root.updateMatrixWorld(true);
  const nodes={},wq={},q={};a.scene.traverse(o=>{if(o.isBone&&!/^(cp\d|hj)_/.test(o.name)){nodes[o.name]=o;wq[o.name]=o.getWorldQuaternion(new THREE.Quaternion())}});
  for(const n in nodes)q[n]={p:(wq[nodes[n].parent.name]||new THREE.Quaternion()).clone().invert(),q:wq[n]};
  const h=new THREE.Group();h.quaternion.copy(wq.weaponR).invert();nodes.weaponR.add(h);const s=new THREE.Group();s.rotation.set(-Math.PI/2,0,Math.PI/2,'ZYX');s.position.z=d.grip;if(d.flip)wp.rotation.z=Math.PI;if(d.ws)wp.scale.multiplyScalar(d.ws);nodes.slide=s;s.add(wp);const rl=new THREE.Group();rl.add(s);h.add(rl);nodes.roll=rl;nodes.weaponR=h;
  // 戦闘中だけ, きりっとした顔に切り替える
  let fm=null;a.scene.traverse(o=>{if(o.isMesh&&o.material.userData.kind==='face')fm=o.material});
  let mood=()=>{};if(fm&&!lite){const F={calm:fm.map};let on='calm';await Promise.all(['battle','blink','shout','hurt'].map(async k=>{try{const t=await new THREE.TextureLoader().loadAsync('models/'+d.model+'_'+k+'.png');t.flipY=false;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;F[k]=t}catch(e){}}));mood=k=>{if(!F[k])k='calm';if(k!==on){on=k;fm.map=F[k]}if(y&&y.on)y.uEq.value.x=k==='hurt'?0:1};const y=fm.userData.eye;if(y&&d.me&&globalThis.ME1!==0)try{const t=await new THREE.TextureLoader().loadAsync('models/'+d.model+'_me.webp');t.flipY=false;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.premultiplyAlpha=false;y.uEy.value=t;d.me[0].forEach((c,i)=>y.uEc.value[i].set(...c));y.uEs.value.set(d.me[1][0]*(globalThis.ME3||.6),d.me[1][1]);y.uEq.value.set(1,...(globalThis.ME2||d.me[2]));y.on=1}catch(e){}if(y&&F.blink){y.uBt.value=F.blink;if(d.eye){y.uE0.value.set(...d.eye[0]);y.uE1.value.set(...d.eye[1]);y.uE2.value.set(...d.eye[2])}mood.eye=y.uBk.value}}
  const slide=nodes.slide,roll=nodes.roll;delete nodes.slide;delete nodes.roll;const out={slide,roll,g0:d.grip,root,nodes,q,shared,mood,grip:d.flip?'staff':'sword'};if(tas)out.tassel=hang(tas);if(a.scene.userData.cape)out.cape=new Cape(out,a.scene);return out}
