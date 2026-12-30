// 見た目: トゥーン素材・輪郭線・モデル読み込み
import * as THREE from 'three';
import {GLTFLoader} from '../lib/GLTFLoader.js';
import {mergeGeometries} from '../lib/utils/BufferGeometryUtils.js';
const ramp=new THREE.DataTexture(new Uint8Array([88,88,150,150,225,255,255,255]),8,1,THREE.RedFormat);
ramp.minFilter=ramp.magFilter=THREE.NearestFilter; ramp.needsUpdate=true;
export function toon(kind,shared){
  if(kind==='glow'){
    const m=new THREE.MeshBasicMaterial({vertexColors:true});
    m.onBeforeCompile=s=>{s.uniforms.uGlow=shared.glow;s.uniforms.uFlash=shared.flash;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uGlow,uFlash;').replace('#include <opaque_fragment>','outgoingLight=outgoingLight*uGlow+uFlash*.5;\n#include <opaque_fragment>')};
    return m;
  }
  const m=new THREE.MeshToonMaterial({vertexColors:true,gradientMap:ramp});
  const metal=kind==='metal';
  m.onBeforeCompile=s=>{
    s.uniforms.uFlash=shared.flash;s.uniforms.uFlashC=shared.flashC;s.uniforms.uRim=shared.rim;
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uFlash;uniform vec3 uFlashC,uRim;')
     .replace('#include <opaque_fragment>',`vec3 V=normalize(vViewPosition);float fr=1.-max(dot(normal,V),0.);
      outgoingLight+=uRim*smoothstep(.62,.8,fr)*${metal?'.75':'.42'};
      ${metal?'float sp=dot(reflect(-V,normal),normalize(vec3(.25,.9,.35)));outgoingLight+=diffuseColor.rgb*(smoothstep(.55,.62,sp)*.55+smoothstep(.88,.92,sp)*.9)+diffuseColor.rgb*smoothstep(-.1,-.2,sp)*-.18;':''}
      {float sg_=dot(outgoingLight,vec3(.3,.59,.11));outgoingLight=uFlash<0.?mix(outgoingLight,mix(vec3(sg_),outgoingLight,.30)*uFlashC*.72+uFlashC*(sg_*.55+.07),-uFlash):mix(outgoingLight,uFlashC,uFlash);};
      #include <opaque_fragment>`);
  };
  m.customProgramCacheKey=()=>kind; return m;
}
export const outlineMat=(w,color)=>new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{w:{value:w},c:{value:new THREE.Color(color)}},
  vertexShader:`attribute vec3 sn;uniform float w;void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*sn);p.xyz+=n*w*clamp(-p.z*.12,.5,4.);gl_Position=projectionMatrix*p;}`,
  fragmentShader:`uniform vec3 c;void main(){gl_FragColor=vec4(c,1.);}`});
function smoothN(g){
  const p=g.attributes.position,n=g.attributes.normal,map=new Map(),key=i=>Math.round(p.getX(i)*2e3)+','+Math.round(p.getY(i)*2e3)+','+Math.round(p.getZ(i)*2e3);
  for(let i=0;i<p.count;i++){const k=key(i);let v=map.get(k);if(!v)map.set(k,v=[0,0,0]);v[0]+=n.getX(i);v[1]+=n.getY(i);v[2]+=n.getZ(i)}
  const a=new Float32Array(p.count*3);
  for(let i=0;i<p.count;i++){const v=map.get(key(i)),l=Math.hypot(...v)||1;a[i*3]=v[0]/l;a[i*3+1]=v[1]/l;a[i*3+2]=v[2]/l}
  g.setAttribute('sn',new THREE.BufferAttribute(a,3));
}
import {split} from './karui.js';
const L=new GLTFLoader(),cache={};
export const dropGLB=keep=>{for(const k in cache)if(!keep.includes(k))delete cache[k]};
// 読みこみ中のものは同じ約束を返す(2重に読まない)。失敗したら3回までやり直す
const again=async(f,n=3)=>{for(let k=1;;k++)try{return await f()}catch(e){if(k>=n)throw e;await new Promise(r=>setTimeout(r,700*k))}};
export function loadGLB(name){return cache[name]||(cache[name]=again(async()=>{const r=await fetch(`models/${name}.glb`);if(!r.ok)throw Error(name+' '+r.status);return split((await L.parseAsync(await r.arrayBuffer(),'')).scene)}).catch(e=>{delete cache[name];throw e}))}
// キャラ1体ぶんを、素材を差し替えて複製する
export function dress(src,{outline=.012,line='#14101f',rim='#9fb4ff'}={}){
  const shared={flash:{value:0},flashC:{value:new THREE.Color('#fff')},glow:{value:1.7},rim:{value:new THREE.Color(rim)}};
  const mats={body:toon('body',shared),metal:toon('metal',shared),glow:toon('glow',shared)},om=outlineMat(outline,line);
  const root=src.clone(true),nodes={},add=[];
  root.traverse(o=>{
    if(o.isMesh){
      if(o.material.map){o.material=faceMat(o.material.map,shared);o.castShadow=true;if(!o.geometry.attributes.sn)smoothN(o.geometry);if(outline)add.push(o);return}
      o.material=mats[o.material.name]||mats.body;o.castShadow=o.material!==mats.glow;o.receiveShadow=false;
      if(!o.geometry.attributes.sn)smoothN(o.geometry);
      if(outline&&o.material!==mats.glow)add.push(o);
    }
    if(o.name)nodes[o.name]=o;
  });
  for(const o of add){const e=new THREE.Mesh(o.geometry,om);e.userData.line=true;o.add(e)}
  return {root,nodes,shared,mats,om};
}

const fr=new THREE.DataTexture(new Uint8Array([200,200,236,255,255,255,255,255]),8,1,THREE.RedFormat);fr.minFilter=fr.magFilter=THREE.LinearFilter;fr.needsUpdate=true;
function faceMat(map,sh){map.colorSpace=THREE.SRGBColorSpace;map.anisotropy=8;const m=new THREE.MeshToonMaterial({map,gradientMap:fr});m.onBeforeCompile=s=>{s.uniforms.uFlash=sh.flash;s.uniforms.uFlashC=sh.flashC;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uFlash;uniform vec3 uFlashC;').replace('#include <opaque_fragment>','{float sg_=dot(outgoingLight,vec3(.3,.59,.11));outgoingLight=uFlash<0.?mix(outgoingLight,mix(vec3(sg_),outgoingLight,.30)*uFlashC*.72+uFlashC*(sg_*.55+.07),-uFlash):mix(outgoingLight,uFlashC,uFlash);};\n#include <opaque_fragment>')};m.customProgramCacheKey=()=>'face';return m}
