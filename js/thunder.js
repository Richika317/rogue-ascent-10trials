// 本物の雷: 細い白い芯 + 色のついた光のにじみ + 細かい折れと枝分かれ。先に細い道が走り(先駆), 地面に届くと強く光り(主雷), 同じ道が2〜3回またたいて, 紫の残光が消える
import * as THREE from 'three';
const V3=THREE.Vector3,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),W=new THREE.Color('#fff');
const VS=`attribute vec3 tn;attribute vec4 q;uniform float w,j,z;varying float d,s,b,o;varying float r;void main(){d=q.x;s=q.y;b=q.z;r=fract(q.w);vec3 p=position;float k=q.w*91.7+j*37.3;p+=(vec3(sin(k),sin(k*1.7+2.)*.4,sin(k*2.3+4.))*z)*min(1.,s*6.);vec4 v=modelViewMatrix*vec4(p,1.);vec3 t=(modelViewMatrix*vec4(tn,0.)).xyz;vec3 n=normalize(cross(t,v.xyz)+vec3(1e-5));float th=b<.5?1.:b<1.5?.55:.34;o=th;float ww=max(w*th,-v.z*.0036);v.xyz+=n*d*ww*11.;gl_Position=projectionMatrix*v;}`;
const FS=`uniform vec3 c;uniform float g,I,B,A;varying float d,s,b,o,r;void main(){if(s>g)discard;float x=min(1.,abs(d)),e=b<.5?I:B*(b<1.5?1.:.8);float core=smoothstep(.125,.045,x),mid=exp(-x*x*42.),hal=pow(1.-x,2.2);float tip=smoothstep(g-.10,g,s)*step(g,.995);
 vec3 k=mix(c,vec3(1.),.92)*core*(e*1.5+tip*1.2)+c*mid*(e*.95+tip*.6)+c*c*hal*e*.42+mix(c,vec3(.45,.25,1.),.6)*(core*.55+mid*.22)*A*(b<.5?1.:.5);gl_FragColor=vec4(k,1.);}`;
// 折れ線を作る: 中点をずらすのをくり返す(大きい曲がり → 細かいギザギザ)
function path(a,b,d,lv,f=.56){let P=[a,b];for(let k=0,q=d;k<lv;k++,q*=f){const N=[P[0]];for(let i=1;i<P.length;i++){const u=P[i-1],v=P[i],m=.5+rnd(-.14,.14);N.push([u[0]+(v[0]-u[0])*m+rnd(-q,q),u[1]+(v[1]-u[1])*m+rnd(-q,q)*.55,u[2]+(v[2]-u[2])*m+rnd(-q,q)],v)}P=N}return P}
class Rib{constructor(){this.p=[];this.t=[];this.q=[];this.ix=[]}
  add(P,s0,s1,b,taper=1){const n=P.length,o=this.p.length/3;for(let i=0;i<n;i++){const u=P[Math.max(0,i-1)],v=P[Math.min(n-1,i+1)],T=[v[0]-u[0],v[1]-u[1],v[2]-u[2]],s=s0+(s1-s0)*i/(n-1),k=Math.floor(rnd(60))+(i/(n-1)*.99);for(const e of [-1,1]){this.p.push(...P[i]);this.t.push(...T);this.q.push(e,s,b,k)}if(i)this.ix.push(o+i*2-2,o+i*2-1,o+i*2,o+i*2-1,o+i*2+1,o+i*2)}}
  mesh(c,w,z){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(this.p,3));g.setAttribute('tn',new THREE.Float32BufferAttribute(this.t,3));g.setAttribute('q',new THREE.Float32BufferAttribute(this.q,4));g.setIndex(this.ix);
    const m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,vertexShader:VS,fragmentShader:FS,uniforms:{c:{value:new THREE.Color(c)},w:{value:w},j:{value:0},z:{value:z},g:{value:1},I:{value:0},B:{value:0},A:{value:0}}}));m.frustumCulled=false;m.userData.own=1;m.renderOrder=6;return m}}
// 強さの時間変化: 主雷 → またたき
function pulses(t0,n){const T=[[t0,1.25]];let t=t0;for(let i=1;i<n;i++){t+=rnd(.05,.095);T.push([t,rnd(.65,1.05)])}return t=>{let k=0,i=0;for(const [a,h] of T)if(t>=a){k=Math.max(k*.4,h*Math.exp(-(t-a)/.042));i++}return[k,i]}}
export function thunder(FX){const P=FX.prototype;
  P.bolt=function(p,{c='#ffe96a',h=16,life=.28,w=.055,ground=1}={}){this.dq.lt=Math.min(1,(this.dq.lt||0)+.55);
    const white=/^#f{3}(f{3})?$/i.test(c);if(white){w*=.62;c='#cfe0ff'}const R=new Rib(),L=Math.max(life*1.25,.42),lean=h*.16,M=path([rnd(-lean,lean),h,rnd(-lean,lean)],[0,0,0],h*.10,6,.62);R.add(M,0,.96,0);
    const br=(Q,i,l,s,b)=>{const q=Q[i],n=Q[Math.min(Q.length-1,i+3)],a=Math.atan2(n[0]-q[0],n[2]-q[2])+rnd(-1.3,1.3),e=[q[0]+Math.sin(a)*l,Math.max(.15,q[1]-l*rnd(.45,1.15)),q[2]+Math.cos(a)*l],B=path(q,e,l*.11,b<2?4:3);R.add(B,s,Math.min(.96,s+l/h*1.1),b);return B};
    const nb=white?4:7;for(let k=0;k<nb;k++){const i=5+Math.floor(rnd(44)),s=.96*i/64,B=br(M,i,h*rnd(.10,.30)*(1.1-i/90),s,1);if(Math.random()<.65)br(B,4+Math.floor(rnd(8)),h*rnd(.05,.12),Math.min(.9,s+.06),2)}
    if(ground)for(let k=0,a=rnd(6.28);k<(white?2:5);k++){a+=rnd(.8,1.7);const l=rnd(.9,2.4),B=path([0,.09,0],[Math.sin(a)*l,.06,Math.cos(a)*l],l*.13,4);for(const q of B)q[1]=.05+Math.abs(q[1]-.07)*.3;R.add(B,.97,1,2)}
    const m=R.mesh(c,w,.05),U=m.material.uniforms,t0=.055,pu=pulses(t0,white?2:3+(Math.random()<.5));m.position.set(p.x,0,p.z);let hit=0,last=-1;
    this.add(m,L,(k,dt)=>{const t=k*L,[i,n]=pu(t);U.g.value=t<t0?Math.max(.02,(t/t0)**1.4*.96):1.01;U.I.value=i;U.B.value=i*Math.exp(-Math.max(0,t-t0)/.11);U.A.value=t<t0?.35:Math.max(0,1-(t-t0)/(L-t0))**1.6;if(n!==last){last=n;U.j.value=rnd(9)}
      if(t>=t0&&!hit){hit=1;if(ground&&!white)this.burst(9,{x:p.x,y:.12,z:p.z},{c,v:7,up:5,g:-16,life:.45,size:.26,spread:.1})}});
    if(!white)this.tglow(p,{r:Math.min(5.5,2.4+h*.12),c,pu,L})};
  // 雷で床が照らされる(またたきに合わせる)
  P.tglow=function(p,{r=4,c='#fff',pu,L=.4}={}){const m=new THREE.Mesh(this.gR,this.mat('uniform float I;void main(){float d=length(P.xz);if(d>1.)discard;float q=1.-d,k=pow(q,2.4)*.34+pow(q,9.)*1.1;gl_FragColor=vec4(mix(c,vec3(1.),pow(q,7.)*.8)*k*I,1.);}',{I:{value:0}}));m.material.uniforms.c.value.set(c);m.position.set(p.x,.055,p.z);m.scale.setScalar(r);this.add(m,L,k=>{m.material.uniforms.I.value=pu(k*L)[0]})};
  // 2点をつなぐ放電
  P.zap=function(a,b,{c='#ffe96a',w=.05,life=.2,br=2,j=.10}={}){const R=new Rib(),D=a.distanceTo(b),A=[0,0,0],E=[b.x-a.x,b.y-a.y,b.z-a.z],lv=D>6?6:D>2?5:4,M=path(A,E,D*j,lv,.6);R.add(M,0,1,0);for(let k=0;k<br;k++){const i=2+Math.floor(rnd(M.length-5)),q=M[i],l=D*rnd(.12,.28);R.add(path(q,[q[0]+E[0]/D*l*.7+rnd(-l,l)*.7,q[1]+E[1]/D*l*.7+rnd(-l,l)*.7,q[2]+E[2]/D*l*.7+rnd(-l,l)*.7],l*.13,3),i/M.length,Math.min(1,i/M.length+l/D),1)}
    const m=R.mesh(c,w*.75,Math.min(.05,D*.02)),U=m.material.uniforms,L=Math.max(.14,life),pu=pulses(.02,L>.25?3:2);m.position.copy(a);let last=-1;this.add(m,L,k=>{const t=k*L,[i,n]=pu(t);U.g.value=t<.02?.5:1.01;U.I.value=i;U.B.value=i*.9;U.A.value=(1-k)**1.5;if(n!==last){last=n;U.j.value=rnd(9)}})};
  // 体のまわりをはう細い放電。pts() = 体の点の並び
  P.crawl=function(pts,{c='#8fc8ff',w=.03,n=1,r=.5,far=2.4}={}){for(let k=0;k<n;k++){const Q=pts();if(Q.length<2)return;const a=Q[Math.floor(rnd(Q.length))].clone(),N=Q.filter(q=>{const d=q.distanceTo(a);return d>.35&&d<far});if(!N.length)continue;const b=N[Math.floor(rnd(N.length))].clone(),o=new V3(rnd(-1,1),rnd(-.3,1),rnd(-1,1)).normalize().multiplyScalar(r);a.add(o);b.add(o.multiplyScalar(rnd(.5,1.2)));this.zap(a,b,{c,w,life:rnd(.12,.24),br:1,j:.16})}};
}
