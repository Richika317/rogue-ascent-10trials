// 2段階のアニメ塗り: 光は固定, 陰は色ごとに赤みを足す, 髪は丸い面の向きで塗る, 線は細く色つき
import * as THREE from 'three';
export const light={dir:{value:new THREE.Vector3(-.38,.62,.68).normalize()},amb:{value:new THREE.Color('#ffffff')}};
const KIND={body:{tint:[.70,.62,.68],th:.10},hair:{tint:[.93,.83,.775],th:-.05},hairw:{tint:[.86,.79,.80],th:-.05},hairb:{tint:[.83,.83,.93],th:-.05},metal:{tint:[.62,.52,.5],th:.3},glow:{tint:[1,1,1],th:-9},line:{tint:[1,1,1],th:-9},skin:{tint:[.96,.80,.77],th:-.02},face:{tint:[.95,.77,.745],th:-.12}};
export function cel(kind,sh,map,cen=[0,.12,-.01]){const k=KIND[kind]||KIND.body,m=new THREE.MeshBasicMaterial({vertexColors:kind!=='face',map:map||null});m.userData.kind=kind;if(map)map.colorSpace=THREE.SRGBColorSpace,map.anisotropy=8;
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uL:light.dir,uA:light.amb,uT:{value:new THREE.Vector3(...k.tint)},uTh:{value:k.th},uFlash:sh.flash,uFlashC:sh.flashC,uC:{value:new THREE.Vector3(...cen)}});
    s.vertexShader='varying vec3 vN;uniform vec3 uC;\n'+s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
      vec3 nn=normal;${kind.startsWith('hair')?'nn=normalize(mix(nn,normalize((position-uC)*vec3(1.,.8,1.)),'+(kind!=='hair'?'.42':'.72')+'));':kind==='face'?'nn=normalize(mix(nn,normalize((position-uC)*vec3(1.,.55,1.)),.8));':''}
      #ifdef USE_SKINNING
      nn=(bindMatrixInverse*(skinWeight.x*boneMatX+skinWeight.y*boneMatY+skinWeight.z*boneMatZ+skinWeight.w*boneMatW)*bindMatrix*vec4(nn,0.)).xyz;
      #endif
      vN=normalMatrix*nn;`);
    s.fragmentShader='varying vec3 vN;uniform vec3 uL,uA,uT,uFlashC;uniform float uTh,uFlash;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`float l=dot(normalize(vN),uL);float a=smoothstep(uTh-.02,uTh+.02,l);outgoingLight*=mix(uT,vec3(1.),a)*uA;${kind==='metal'?'outgoingLight+=outgoingLight*smoothstep(.86,.9,l)*.4;':''}outgoingLight=mix(outgoingLight,uFlashC,uFlash);\n#include <opaque_fragment>`)};
  m.customProgramCacheKey=()=>'cel'+kind;return m}
export const ink=(w,c,zb=.35)=>new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{w:{value:w},zb:{value:zb},c:{value:new THREE.Color(c)}},vertexShader:`attribute vec3 sn;uniform float w,zb;
#include <common>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
void main(){vec3 objectNormal=sn;
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <begin_vertex>
#include <morphtarget_vertex>
#include <skinning_vertex>
vec4 p=modelViewMatrix*vec4(transformed,1.);vec3 n=normalize(normalMatrix*objectNormal);p.xyz+=n*w;p.z-=w*zb;gl_Position=projectionMatrix*p;}`,fragmentShader:'uniform vec3 c;void main(){gl_FragColor=vec4(c,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}'});
export function smoothN(g){const p=g.attributes.position,n=g.attributes.normal,M=new Map(),K=i=>Math.round(p.getX(i)*2e4)+','+Math.round(p.getY(i)*2e4)+','+Math.round(p.getZ(i)*2e4);for(let i=0;i<p.count;i++){const k=K(i),v=M.get(k)||[0,0,0];v[0]+=n.getX(i);v[1]+=n.getY(i);v[2]+=n.getZ(i);M.set(k,v)}const a=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const v=M.get(K(i)),l=Math.hypot(...v)||1;a.set([v[0]/l,v[1]/l,v[2]/l],i*3)}g.setAttribute('sn',new THREE.BufferAttribute(a,3))}
export function celDress(src,W=.0011){const sh={flash:{value:0},flashC:{value:new THREE.Color('#fff')}},root=src.clone(true),A=[],cx={};root.traverse(o=>{if(!o.isMesh)return;const n=o.material.name.replace(/\W.*/,'');o.material=cx[n]||(cx[n]=cel(n,sh,o.material.map));if(!o.geometry.attributes.sn)smoothN(o.geometry);A.push([o,n])});
  const L={hair:ink(W*.52,'#a8755c'),hairw:ink(W*.6,'#8a7274'),hairb:ink(W*.62,'#474c8c'),face:ink(W,'#8c4f48',5.),skin:ink(W,'#8c4f48'),body:ink(W*1.1,'#3a2228'),metal:ink(W,'#5a3a20')};for(const [o,n] of A){byAngle(o);if(n==='glow'||n==='line')continue;const e=new THREE.Mesh(o.geometry,L[n]||L.body);e.userData.line=1;e.morphTargetDictionary=o.morphTargetDictionary;byAngle(e);o.add(e)}return{root,shared:sh}}

// 骨つきモデルにそのまま塗る(ゲーム用)
export function celSkin(root,sh,W=.0016,hy=1.39){const A=[],cx={};root.traverse(o=>{if(o.isMesh)A.push(o)});const L={hair:ink(W*.5,'#a8755c'),hairw:ink(W*.55,'#8a7274'),hairb:ink(W*.58,'#474c8c'),face:ink(W*.8,'#8c4f48',5.),skin:ink(W*.8,'#8c4f48'),body:ink(W,'#3a2228'),metal:ink(W*.8,'#5a3a20')};
  for(const o of A){const n=o.material.name.replace(/\W.*/,'');o.material=cx[n]||(cx[n]=cel(n,sh,o.material.map,[0,hy,-.01]));o.castShadow=true;o.frustumCulled=false;byAngle(o,[0,hy+.02,.03]);if(n==='line'){o.castShadow=false;continue}if(!o.geometry.attributes.sn)smoothN(o.geometry);const e=new THREE.SkinnedMesh(o.geometry,L[n]||L.body);e.frustumCulled=false;o.parent.add(e);e.position.copy(o.position);e.quaternion.copy(o.quaternion);e.scale.copy(o.scale);e.bind(o.skeleton,o.bindMatrix);e.morphTargetDictionary=o.morphTargetDictionary;byAngle(e,[0,hy+.02,.03])}}

// 見る角度に合わせて顔や帽子の形を切り替える(正面の絵と横の絵の両方に合わせる)
const _m=new THREE.Matrix4(),_x=new THREE.Vector3(),_z=new THREE.Vector3(),_c=new THREE.Vector3(),_v=new THREE.Vector3(),SS=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
export function byAngle(o,h=[0,.1,.03]){if(!o.morphTargetInfluences||!o.geometry.morphAttributes.position)return;const bi=o.skeleton?o.skeleton.bones.findIndex(b=>b.name==='head'):-1;o.onBeforeRender=(r,s,cam)=>{
  if(bi>=0)_m.multiplyMatrices(o.skeleton.bones[bi].matrixWorld,o.skeleton.boneInverses[bi]);else _m.copy(o.matrixWorld);
  _x.set(1,0,0).transformDirection(_m);_z.set(0,0,1).transformDirection(_m);if(cam.isOrthographicCamera)_v.set(0,0,1).transformDirection(cam.matrixWorld);else _v.setFromMatrixPosition(cam.matrixWorld).sub(_c.set(...h).applyMatrix4(_m));
  const a=Math.atan2(_v.dot(_x),_v.dot(_z))*57.2958,b=Math.abs(a),w=SS(38,80,b)*(1-SS(104,140,b)),d=o.userData.md||(o.userData.md=o.morphTargetDictionary||{});const R={side:w,sideL:a>0?w:0,sideR:a<0?SS(20,22.5,b)*(1-SS(112,115,b)):0,d125:a>0?SS(92,120,b)*(1-SS(150,175,b)):0,m125:a<0?SS(92,120,b)*(1-SS(150,175,b)):0,d45:a>0?SS(15,40,b)*(1-SS(60,85,b)):0};R.offR=1-R.sideR;R.dm45=a<0?SS(12,36,b)*(1-SS(60,88,b)):0;R.hatR=a<0?SS(8,42,b)*(1-SS(112,150,b)):0;for(const n in d)o.morphTargetInfluences[d[n]]=R[n]||0}}

// ---- ローグアセントのボス ----
// 岩: 頂点に (すき間の暗さ, ふち, 筆むら) を持たせ, 面の向きから原画の色に置きかえる
const RAMP=[[0,'#3a303c'],[.16,'#493c4b'],[.32,'#5b4a58'],[.46,'#6a5765'],[.58,'#7e6776'],[.70,'#947985'],[.80,'#a88a92'],[.88,'#be9ea1'],[.95,'#ddbdb9'],[1,'#f4dcd2']];
const rampTex=(()=>{const n=128,d=new Uint8Array(n*4),c=new THREE.Color(),a=new THREE.Color(),b=new THREE.Color();for(let i=0;i<n;i++){const t=i/(n-1);let k=0;while(k<RAMP.length-2&&t>RAMP[k+1][0])k++;const u=(t-RAMP[k][0])/(RAMP[k+1][0]-RAMP[k][0]);a.set(RAMP[k][1]).convertLinearToSRGB();b.set(RAMP[k+1][1]).convertLinearToSRGB();c.copy(a).lerp(b,Math.min(1,Math.max(0,u)));d.set([c.r*255,c.g*255,c.b*255,255],i*4)}const t=new THREE.DataTexture(d,n,1);t.colorSpace=THREE.SRGBColorSpace;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t})();
export function rockMat(sh){const m=new THREE.MeshBasicMaterial({vertexColors:true});m.userData.kind='rock';m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uL:light.dir,uA:light.amb,uR:{value:rampTex},uFlash:sh.flash,uFlashC:sh.flashC});
  s.vertexShader='varying vec3 vN;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvN=normalMatrix*normal;');
  s.fragmentShader='varying vec3 vN;uniform vec3 uL,uA,uFlashC;uniform float uFlash;uniform sampler2D uR;\n'+s.fragmentShader.replace('#include <color_fragment>','').replace('#include <opaque_fragment>',`vec3 q=vColor.rgb;float l=dot(normalize(vN),normalize(vec3(-0.42,0.60,0.68)));float t=0.41+l*0.50+(q.b-.5)*.17;t+=q.g*.13*smoothstep(.25,.8,l);t-=(1.-q.r)*(1.-q.r)*.85+(1.-q.r)*.20;outgoingLight=texture2D(uR,vec2(clamp(t,.004,.996),.5)).rgb;outgoingLight*=mix(vec3(.62,.55,.66),vec3(1.),smoothstep(.05,.5,q.r));outgoingLight=mix(outgoingLight,uFlashC,uFlash);\n#include <opaque_fragment>`)};m.customProgramCacheKey=()=>'rock';return m}
// 色の段階表: 部品の名前 r_○○ ごとに, 暗→明の色を原画から決めて塗る
const RAMPS={r_skin:['#33291b','#4a3e26','#63553c','#766447','#8d7750','#a28c61','#b9a371','#d0bb8c'],r_metal:['#2a2122','#372c2c','#4c3d41','#5a484c','#6b5659','#7b6264','#947b79','#b99a96','#ddc2b9','#fbf6f1'],r_iron:['#241c1d','#2e2526','#372c2c','#443638','#4c3d41','#5a484c','#6b5659','#856e70','#b99a96'],r_fur:['#54434a','#70595c','#8a7273','#a98e8a','#d0b4ab','#ead5cb','#f7ebe4'],r_bone:['#6b5552','#8a7069','#a98b80','#c7aa9a','#e4cdbd','#f6e8da','#fffaf2'],r_red:['#3a2023','#552b2f','#6f3438','#88393d','#9c4346','#b35452'],r_leather:['#221a1b','#2f2526','#3e3130','#4f3f3f','#634f4f','#7c6664'],r_mark:['#8a7273','#b09691','#cdb3ab','#e6d2c9'],r_scar:['#8a4f45','#a85f55','#c0766a']};
const rTex={};function rampOf(n){if(rTex[n])return rTex[n];const A=RAMPS[n],N=128,d=new Uint8Array(N*4),a=new THREE.Color(),b=new THREE.Color();for(let i=0;i<N;i++){const t=i/(N-1)*(A.length-1),k=Math.min(A.length-2,Math.floor(t));let u=t-k;u=Math.min(1,Math.max(0,(u-.5)*3.2+.5));a.set(A[k]).convertLinearToSRGB();b.set(A[k+1]).convertLinearToSRGB();a.lerp(b,u);d.set([a.r*255,a.g*255,a.b*255,255],i*4)}const t=new THREE.DataTexture(d,N,1);t.colorSpace=THREE.SRGBColorSpace;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return rTex[n]=t}
export function rampMat(n,sh){const m=new THREE.MeshBasicMaterial({vertexColors:true}),mt=n==='r_metal'||n==='r_iron';m.userData.kind=n;m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uR:{value:rampOf(n)},uFlash:sh.flash,uFlashC:sh.flashC});
  s.vertexShader='varying vec3 vN;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvN=normalMatrix*normal;');
  s.fragmentShader='varying vec3 vN;uniform vec3 uFlashC;uniform float uFlash;uniform sampler2D uR;\n'+s.fragmentShader.replace('#include <color_fragment>','').replace('#include <opaque_fragment>',`vec3 q=vColor.rgb;float l=dot(normalize(vN),normalize(vec3(-.45,.62,.64)));float t=${mt?'.20':'.36'}+l*${mt?'.42':'.38'}+(q.g-.5)*1.1+(q.b-.5)*${mt?'.22':'.12'};t-=(1.-q.r)*.62;outgoingLight=texture2D(uR,vec2(clamp(t,.004,.996),.5)).rgb;outgoingLight*=mix(vec3(.60,.54,.60),vec3(1.),smoothstep(.12,.55,q.r));outgoingLight=mix(outgoingLight,uFlashC,uFlash);\n#include <opaque_fragment>`)};m.customProgramCacheKey=()=>'ramp'+(mt?1:0);return m}
Object.assign(KIND,{leaf:{tint:[1,1,1],th:-9},dark:{tint:[1,1,1],th:-9}});
export function dressB(src,{line=.010}={}){const sh={flash:{value:0},flashC:{value:new THREE.Color('#fff')},glow:{value:1.7},rim:{value:new THREE.Color('#fff')}},root=src.clone(true),A=[],cx={},nodes={};
  root.traverse(o=>{if(o.isMesh){const n=o.material.name.replace(/\W.*/,'');o.material=cx[n]||(cx[n]=n==='rock'?rockMat(sh):n.startsWith('r_')?rampMat(n,sh):n==='dark'?new THREE.MeshBasicMaterial({color:'#2f2630'}):cel(n,sh,o.material.map));if(!o.geometry.attributes.sn)smoothN(o.geometry);o.castShadow=n!=='glow'&&n!=='leaf';A.push([o,n])}else if(o.name)nodes[o.name]=o});
  const L={rock:ink(line,'#2c2330',.8),leaf:ink(line*.55,'#4d4a22',.3),body:ink(line,'#2a1c22',.6),metal:ink(line,'#2a1c22',.6),skin:ink(line,'#2a2418',.6),hair:ink(line*.7,'#2a1c22',.5)};for(const [o,n] of A){if(n==='glow'||n==='line'||n==='dark'||n==='leaf')continue;const e=new THREE.Mesh(o.geometry,L[n]||L.body);e.userData.line=true;o.add(e)}
  return{root,nodes,shared:sh,mats:cx,om:L.body}}
