// エフェクト: 粒子・斬撃・衝撃波・予兆表示など
import * as THREE from 'three';
import {iceMat,iceGeo,FROST} from './ice.js';
const V=THREE.Vector3,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
const FN=`float hh(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5);}float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb(vec3 p){return ns(p)*.55+ns(p*2.1+3.)*.3+ns(p*4.3+7.)*.15;}
`;
export class FX{
  constructor(scene){this.s=scene;this.items=[];this.im=[];this.dq={m:null};this.N=1400;this.i=0;
    const g=new THREE.BufferGeometry(),N=this.N;this.pp=new Float32Array(N*3);this.pc=new Float32Array(N*3);this.pz=new Float32Array(N*2);
    this.pv=new Float32Array(N*3);this.pl=new Float32Array(N*4);
    g.setAttribute('position',new THREE.BufferAttribute(this.pp,3));g.setAttribute('col',new THREE.BufferAttribute(this.pc,3));g.setAttribute('sz',new THREE.BufferAttribute(this.pz,2));
    this.pm=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{h:{value:700}},
      vertexShader:`attribute vec3 col;attribute vec2 sz;varying vec3 c;varying float a;uniform float h;void main(){c=col;a=sz.y;vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;gl_PointSize=min(sz.x*h/-p.z,120.);}`,
      fragmentShader:`varying vec3 c;varying float a;void main(){vec2 q=gl_PointCoord-.5;float d=length(q);float s=max(0.,1.-d*2.);float k=s*s+max(0.,.12-abs(q.x*q.y)*9.)*s*2.;gl_FragColor=vec4(c*k*a*1.5,k*a);}`});
    const m=new THREE.Points(g,this.pm);m.frustumCulled=false;scene.add(m);this.pts=m;
    this.gR=new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2);this.gC=new THREE.CylinderGeometry(1,1,1,24,1,true).translate(0,.5,0);this.gK=new THREE.ConeGeometry(1,1,5).translate(0,.5,0);this.gS=new THREE.IcosahedronGeometry(1,2);
    this.gB=new THREE.CylinderGeometry(1,1,1,14,1,true).rotateX(Math.PI/2).translate(0,0,.5);
  }
  clear(){for(const i of this.items)this.kill(i);this.items=[];this.pl.fill(0);this.pz.fill(0)}
  kill(i){this.s.remove(i.m);i.m.traverse?.(o=>{if(o.isMesh){if(o.material.userData.pool){if(!this.im.includes(o.material))this.im.push(o.material)}else o.material.dispose();if(o.isInstancedMesh)o.dispose();if(o.userData.own)o.geometry.dispose()}})}
  add(m,life,f){this.s.add(m);const i={m,t:0,life,f};this.items.push(i);f&&f(0,0,i);return i}
  burst(n,p,{c='#ffd98a',v=6,up=2,life=.6,size=.35,g=-8,spread=.2,dir=null}={}){
    const col=new THREE.Color(c);
    while(n-->0){const i=this.i=(this.i+1)%this.N,a=rnd(6.283),e=rnd(-1,1),q=Math.sqrt(1-e*e),s=v*rnd(.3,1);
      this.pp[i*3]=p.x+rnd(-spread,spread);this.pp[i*3+1]=p.y+rnd(-spread,spread);this.pp[i*3+2]=p.z+rnd(-spread,spread);
      this.pv[i*3]=Math.cos(a)*q*s+(dir?dir.x:0);this.pv[i*3+1]=e*s+up+(dir?dir.y:0);this.pv[i*3+2]=Math.sin(a)*q*s+(dir?dir.z:0);
      const k=rnd(.7,1.25);this.pc[i*3]=col.r*k;this.pc[i*3+1]=col.g*k;this.pc[i*3+2]=col.b*k;
      const L=life*rnd(.5,1.2);this.pl[i*4]=L;this.pl[i*4+1]=L;this.pl[i*4+2]=size*rnd(.5,1.2);this.pl[i*4+3]=g}
  }
  mat(frag,u,{blend=THREE.AdditiveBlending,side=THREE.DoubleSide,depth=true}={}){
    return new THREE.ShaderMaterial({transparent:true,depthWrite:false,depthTest:depth,side,blending:blend,uniforms:{t:{value:0},c:{value:new THREE.Color('#fff')},...u},
      vertexShader:`varying vec2 u;varying vec3 P;void main(){u=uv;P=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:'varying vec2 u;varying vec3 P;uniform float t;uniform vec3 c;'+frag})}
  // 弧の斬撃
  slash(p,yaw,{r=2.4,c='#ffe2a0',tilt=0,life=.24,ang=2.6,w=.42,flip=false,pitch=0,n=null}={}){
    if(n)flip=false;const g=new THREE.RingGeometry(r*(1-w),r,30,1,-ang/2,ang).rotateX(-Math.PI/2).rotateY(-Math.PI/2);
    const m=new THREE.Mesh(g,this.mat(`uniform float r,w,f,A;void main(){float d=clamp((length(P.xz)/r-(1.-w))/w,0.,1.);float a=atan(P.x,P.z)/A+.5;if(f>.5)a=1.-a;float h=t*1.7;float k=smoothstep(h-.75,h,a)*(1.-smoothstep(h,h+.04,a));k*=pow(max(d,1e-4),1.6)*(1.-smoothstep(.96,1.,d)*.5)*(1.-t*t);gl_FragColor=vec4(mix(c,vec3(1.),pow(max(d,1e-4),5.)*.6)*k*1.35,k);}`,{r:{value:r},w:{value:w},f:{value:flip?1:0},A:{value:ang}}));
    m.userData.own=1;m.position.copy(p);if(n){const y=new THREE.Vector3(...n).normalize(),z=new THREE.Vector3(0,0,1).addScaledVector(y,-y.z).normalize(),x=new THREE.Vector3().crossVectors(y,z);m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z)).premultiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),yaw))}   // n: 剣先が通る面の向き。光は剣と同じ面を同じ順に走る
    else m.rotation.set(pitch,yaw,tilt,'YXZ');m.material.uniforms.c.value.set(c);
    this.add(m,life,k=>{m.material.uniforms.t.value=k})}
  ring(p,{r=5,c='#fff',life=.5,w=.18,r0=0,y=.06}={}){
    const m=new THREE.Mesh(this.gR,this.mat(`uniform float w;void main(){float d=length(P.xz);float k=smoothstep(1.-w*2.,1.-w*.4,d)*(1.-smoothstep(.97,1.,d))*(1.-t);gl_FragColor=vec4(c*k*2.,k);}`,{w:{value:w}}));
    m.position.set(p.x,y+(p.y>.5?p.y:0),p.z);m.material.uniforms.c.value.set(c);this.add(m,life,k=>{const q=r0+(r-r0)*(1-(1-k)**3);m.scale.setScalar(Math.max(.01,q));m.material.uniforms.t.value=k})}
  pillar(p,{r=1.2,h=9,c='#ffd98a',life=.55}={}){
    const m=new THREE.Mesh(this.gC,this.mat(`void main(){float k=(1.-u.y)*(1.-t)*(.55+.45*sin(u.x*50.+t*20.)*sin(u.y*14.-t*30.));gl_FragColor=vec4(c*k*2.2,k);}`,{}));
    m.position.set(p.x,0,p.z);m.material.uniforms.c.value.set(c);this.add(m,life,k=>{m.scale.set(r*(1-k*.6),h*Math.min(1,k*6),r*(1-k*.6));m.material.uniforms.t.value=k})}
  spikes(p,{n=7,r=2,h=2.4,c='#8fe3ff',life=.9,ice=0}={}){
    if(ice)return this.iceSpikes(p,{n,r,h,life});
    const G=new THREE.Group(),mt=new THREE.MeshToonMaterial({color:c,emissive:c,emissiveIntensity:.35});
    const I=new THREE.InstancedMesh(this.gK,mt,n),m=new THREE.Object3D();I.frustumCulled=false;I.userData.own=0;G.add(I);for(let i=0;i<n;i++){const a=rnd(6.28),q=Math.sqrt(Math.random())*r*.85;m.position.set(Math.cos(a)*q,0,Math.sin(a)*q);m.rotation.set(Math.sin(a)*.5*q/r,0,-Math.cos(a)*.5*q/r);const s=rnd(.6,1.1);m.scale.set(.32*s,h*s,.32*s);m.updateMatrix();I.setMatrixAt(i,m.matrix)}
    G.position.set(p.x,0,p.z);this.add(G,life,k=>{const q=k<.12?k/.12:k>.7?1-(k-.7)/.3:1;G.scale.set(1,Math.max(.01,q),1)})}
  bolt(p,{c='#ffe96a',h=16,life=.28}={}){
    const n=12,vs=[];let x=0,z=0;const P=[];for(let i=0;i<=n;i++){P.push([x,h*(1-i/n),z]);x=(i==n-1)?0:rnd(-.9,.9);z=(i==n-1)?0:rnd(-.9,.9)}
    for(const [ax,az] of [[1,0],[0,1]])for(let i=0;i<n;i++){const a=P[i],b=P[i+1],w=.14;vs.push(a[0]-ax*w,a[1],a[2]-az*w,a[0]+ax*w,a[1],a[2]+az*w,b[0]+ax*w,b[1],b[2]+az*w,a[0]-ax*w,a[1],a[2]-az*w,b[0]+ax*w,b[1],b[2]+az*w,b[0]-ax*w,b[1],b[2]-az*w)}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(vs,3));const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(2.5),side:2,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.userData.own=1;m.position.set(p.x,0,p.z);
    this.add(m,life,k=>{m.material.opacity=(1-k)*(Math.random()<.25?.3:1)})}
  flash(p,{r=2,c='#fff',life=.18}={}){const m=new THREE.Mesh(this.gS,new THREE.MeshBasicMaterial({color:c,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.position.copy(p);this.add(m,life,k=>{m.scale.setScalar(r*(.4+k*.6));m.material.opacity=(1-k)*.55})}
  line(a,b,{c='#fff',w=.2,life=.35}={}){const m=new THREE.Mesh(this.gB,new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(1.6),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.position.copy(a);m.lookAt(b);const L=a.distanceTo(b);this.add(m,life,k=>{const q=w*(1-k);m.scale.set(q,q,L);m.material.opacity=1-k})}
  // 炎の玉: ゆらぐ炎の面と, 白く熱い芯
  fireball(c='#ff7a2a',big=0){const n=FN+(big?'#define BIG\n':''),m=new THREE.Mesh(big?this.gG||(this.gG=new THREE.IcosahedronGeometry(1,30)):this.gF||(this.gF=new THREE.IcosahedronGeometry(1,5)),new THREE.ShaderMaterial({transparent:!big,depthWrite:!!big,uniforms:{t:{value:0},c:{value:new THREE.Color(c)}},
    vertexShader:n+`uniform float t;varying float f,h;varying vec3 o;void main(){vec3 p=position;o=p;
    #ifdef BIG
    float k=fb(p*3.4+vec3(0.,-t*2.2,0.));h=k;p*=.86+k*.26;
    #else
    float k=fb(p*1.7+vec3(0.,-t*2.4,0.));h=k;p*=.82+k*.42;p.y+=max(p.y,0.)*k*.35;
    #endif
    vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*position),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}`,
    fragmentShader:n+`uniform vec3 c;uniform float t;varying float f,h;varying vec3 o;void main(){
    #ifdef BIG
    float s=fb(o*5.5+vec3(0.,-t*2.6,t))*.6+fb(o*12.+vec3(t,-t*3.4,0.))*.4,k=h*.75+s*.75-f*.05;vec3 q=mix(vec3(.42,.05,.02),vec3(.86,.20,.05),smoothstep(.50,.62,k));q=mix(q,vec3(.98,.46,.12),smoothstep(.64,.74,k));q=mix(q,vec3(1.05,.80,.36),smoothstep(.78,.88,k));q=mix(q,vec3(1.,.42,.10),pow(1.-f,3.)*.8);gl_FragColor=vec4(q,1.);
    #else
    float s=fb(o*2.6+vec3(0.,-t*3.2,t)),k=f*.55+s*.75;vec3 q=mix(c*vec3(.55,.18,.12),c*vec3(1.,.8,.7),smoothstep(.30,.50,k));vec3 w1=c.b>.6?mix(c,vec3(1.),.35)*1.1:vec3(1.1,.62,.16),w2=c.b>.6?mix(c,vec3(1.),.75)*1.2:vec3(1.25,1.08,.62);q=mix(q,w1,smoothstep(.55,.74,k));q=mix(q,w2,smoothstep(.80,.98,k));gl_FragColor=vec4(q,smoothstep(.06,.30,f+h*.2));
    #endif
    }`}));return m}
  // 炎の息: 口から広がってうねる炎の帯。at()=[口の場所, 向き先の場所]
  flame(at,{r=2.6,life=1.6}={}){const G=new THREE.Group(),n=FN;this.gN=this.gN||new THREE.CylinderGeometry(1,.07,1,40,40,true).rotateX(Math.PI/2).translate(0,0,.5);
    for(let i=0;i<3;i++){const m=new THREE.Mesh(this.gN,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{t:{value:0},a:{value:0},l:{value:0},i:{value:i}},
      vertexShader:n+`uniform float t,l,i;varying vec3 q;varying float z,f;void main(){vec3 p=position;z=p.z;q=vec3(p.xy*(1.6+i*.5),p.z*4.2-t*5.5+i*7.);float k=fb(q);p.xy*=(1.-i*.26)*(.55+.9*k)*(.45+.55*sqrt(z));p.x+=sin(z*5.-t*9.)*.10*z;p.y+=sin(z*4.-t*7.+2.)*.08*z+z*z*.10;p.z*=l;vec4 v=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;f=abs(dot(normalize(normalMatrix*vec3(position.xy,.0001)),normalize(-v.xyz)));}`,
      fragmentShader:n+`uniform float a,i;varying vec3 q;varying float z,f;void main(){float k=fb(q*1.5),e=k+(1.-z)*.42+i*.10-.30;vec3 c=mix(vec3(.72,.10,.05),vec3(1.05,.36,.08),smoothstep(.22,.42,e));c=mix(c,vec3(1.35,.86,.28),smoothstep(.42,.62,e));c=mix(c,vec3(1.5,1.38,1.0),smoothstep(.64,.86,e));float o=smoothstep(.12,.36,e+f*.12)*smoothstep(0.,.45,f)*(1.-smoothstep(.72,1.,z+.25*(.5-k)));gl_FragColor=vec4(c,o*a*.92);}`}));m.renderOrder=3+i;m.frustumCulled=false;G.add(m)}
    this.add(G,life,(k,dt)=>{const[A,B]=at(),L=A.distanceTo(B),T=k*life,on=Math.min(1,T/.16),off=Math.min(1,(1-k)*life/.3);G.position.copy(A);G.lookAt(B);G.scale.set(r,r,L);for(const m of G.children){const u=m.material.uniforms;u.t.value=T;u.a.value=off;u.l.value=on}
      if(dt){const d=B.clone().sub(A).normalize();for(let i=0;i<2;i++){const q=rnd(.15,.95),p=A.clone().lerp(B,q);this.burst(1,p,{c:q<.5?'#ffd070':'#ff7a30',v:1.5+q*3,up:1.5,g:1.5,life:.55,size:.5,spread:.2+q*r*.5,dir:d.clone().multiplyScalar(6)})}}})}
  // 2点を結ぶ稲妻
  zap(a,b,{c='#ffe96a',w=.07,life=.2}={}){const n=9,vs=[],d=new V().subVectors(b,a),L=d.length(),x=new V(d.z,0,-d.x).normalize(),y=new V().crossVectors(d,x).normalize(),P=[];for(let i=0;i<=n;i++){const e=i===0||i===n?0:L*.045;P.push(a.clone().addScaledVector(d,i/n).addScaledVector(x,rnd(-e,e)).addScaledVector(y,rnd(-e,e)))}
    for(const o of [x,y])for(let i=0;i<n;i++){const p=P[i],q=P[i+1],r=o.clone().multiplyScalar(w);for(const [s,g] of [[p,-1],[p,1],[q,1],[p,-1],[q,1],[q,-1]])vs.push(s.x+r.x*g,s.y+r.y*g,s.z+r.z*g)}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(vs,3));const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(2.2),side:2,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.userData.own=1;m.frustumCulled=false;this.add(m,life,k=>{m.material.opacity=(1-k)*(Math.random()<.25?.4:1)})}
  iM(f=1){const m=this.im.pop()||iceMat(),u=m.uniforms;u.uO.value=1;u.uF.value=f;u.uG.value=99;return m}
  ice(r){const G=new THREE.Group(),m=new THREE.Mesh(iceGeo().shot,this.iM(0));m.userData.own=0;m.scale.set(r*1.5,r*1.5,r*.85);G.add(m);return G}
  // くだけた氷のかけら
  shards(p,{n=10,r=1,h=1.5,s=1,v=5,life=.75}={}){const M=this.iM(0),I=new THREE.InstancedMesh(iceGeo().sh,M,n),o=new THREE.Object3D(),A=Array.from({length:n},()=>{const a=rnd(6.283),q=Math.sqrt(Math.random())*r;return{x:Math.cos(a)*q,y:rnd(.15,h),z:Math.sin(a)*q,vx:Math.cos(a)*v*rnd(.25,1),vy:rnd(1,v*.9),vz:Math.sin(a)*v*rnd(.25,1),w:rnd(4,13),u:rnd(6),k:s*rnd(.10,.34)}});I.userData.own=0;I.frustumCulled=false;I.position.set(p.x,p.y||0,p.z);
    this.add(I,life,q=>{const t=q*life;A.forEach((c,i)=>{const y=Math.max(.05-(p.y||0),c.y+c.vy*t-9.5*t*t),g=y<=.06?.4:1;o.position.set(c.x+c.vx*t,y,c.z+c.vz*t);o.rotation.set(c.u+t*c.w*g,c.u*2,t*c.w*.7*g);o.scale.setScalar(c.k);o.updateMatrix();I.setMatrixAt(i,o.matrix)});I.instanceMatrix.needsUpdate=true;M.uniforms.uO.value=Math.min(1,(1-q)*3)})}
  frost(p,{r=2,life=1.1}={}){const m=new THREE.Mesh(this.gR,this.mat(FROST,{a:{value:1}},{blend:THREE.NormalBlending}));m.renderOrder=1;m.position.set(p.x,.035+Math.random()*.02,p.z);m.rotation.y=rnd(6.28);m.scale.setScalar(r*1.35);this.add(m,life,k=>{m.material.uniforms.t.value=k})}
  // エルフィンの通常攻撃: 0 火球 / 1 氷塊 / 2 雷撃 / 3 竜巻。a:杖の先 z:当たる所 / at:動く相手の場所 hit(i,n):当たった時(自分の画面だけ)
  spell(k,a,z,{T=.2,s=1,at=null,hit=null}={}){a=a.clone();const Z=()=>at?at():z,done={};const H=(i,n)=>{if(!done[i]){done[i]=1;hit&&hit(i,n)}};
    if(k===0){const G=new THREE.Group(),B=[1,.7,.45].map(q=>{const m=this.fireball();m.userData.q=q;m.frustumCulled=false;G.add(m);return m});let e=0;
      this.add(G,T+.15,(u,dt)=>{const t=u*(T+.15),c=Z();if(e)return;B.forEach((m,i)=>{const g=Math.max(0,Math.min(1,(t-i*.022)/T));m.position.lerpVectors(a,c,g);m.scale.setScalar(.5*s*m.userData.q*Math.min(1,.4+t*12));m.material.uniforms.t.value=t+i*3});this.burst(3,B[0].position,{c:Math.random()<.5?'#ffb050':'#ff6a2a',v:2.2,up:.8,g:1,life:.4,size:.4*s});
        if(t>=T){e=1;G.visible=false;this.burst(34,c,{c:'#ff8a3a',v:9*s,up:2.5,g:-3,life:.6,size:.55*s});this.burst(12,c,{c:'#ffe08a',v:5*s,up:2,g:0,life:.4,size:.6*s});this.flash(c,{r:2*s,c:'#ffa050',life:.2});for(let i=0;i<4;i++){const m=this.fireball(),d=new V(rnd(-1,1),rnd(-.3,1),rnd(-1,1)).normalize(),L=rnd(.28,.42);this.add(m,L,q=>{m.position.copy(c).addScaledVector(d,.3+q*1.5*s);m.scale.setScalar(Math.max(.01,(.7-.7*q*q)*s));m.material.uniforms.t.value=q*L+i})}H(0,1)}})}
    else if(k===1){const G=this.ice(.42*s);let e=0;G.position.copy(a);this.add(G,T+.15,u=>{const t=u*(T+.15),g=Math.min(1,t/T),c=Z();if(e)return;G.position.lerpVectors(a,c,g);G.position.y+=Math.sin(g*Math.PI)*.35;G.lookAt(c);G.rotateZ(t*9);G.scale.setScalar(Math.min(1,.3+t*11));this.burst(3,G.position,{c:'#cdf3ff',v:1.4,up:.2,g:-2,life:.45,size:.34*s});
        if(t>=T){e=1;G.visible=false;this.burst(30,c,{c:'#d2f4ff',v:9*s,up:3,g:-9,life:.6,size:.42*s});this.flash(c,{r:1.7*s,c:'#8fe0ff',life:.16});this.shards(c,{n:12,r:.25*s,h:.3,s:s*1.1,v:6*s,life:.6});H(0,1)}})}
    else if(k===2){const c=Z().clone();this.zap(a,c,{w:.05*s,life:.16});this.burst(10,a,{c:'#fff2a0',v:4,up:0,g:0,life:.25,size:.35});this.bolt({x:c.x,z:c.z},{c:'#ffe96a',h:15});this.bolt({x:c.x+rnd(-.5,.5),z:c.z+rnd(-.5,.5)},{c:'#b9a4ff',h:15,life:.36});this.flash(c,{r:2*s,c:'#fff3a0',life:.14});this.ring({x:c.x,y:0,z:c.z},{r:3.4*s,c:'#ffe96a',life:.32,w:.14});this.burst(26,c,{c:'#fff2a0',v:11*s,up:3,g:-6,life:.35,size:.4});
      for(let i=0;i<3;i++)this.zap(c,new V(c.x+rnd(-2.6,2.6),Math.max(.1,c.y+rnd(-1.6,1.2)),c.z+rnd(-2.6,2.6)),{c:i?'#ffe96a':'#c9b6ff',w:.035*s,life:.26});H(0,1)}
    else{const G=new THREE.Group(),R=1.5*s,Ht=4.6*s,L=T+1.05,n=FN;this.gW=this.gW||new THREE.CylinderGeometry(1,1,1,48,26,true).translate(0,.5,0);
      for(let i=0;i<3;i++){const m=new THREE.Mesh(this.gW,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{t:{value:0},a:{value:0},i:{value:i}},
        vertexShader:'uniform float t,i;varying vec2 w;varying float h,f;void main(){vec3 p=position;h=p.y;w=normalize(p.xz);float r=(.16+.84*pow(h,1.25))*(1.-i*.27);p.xz*=r;p.x+=sin(h*4.6-t*9.)*.16*h;p.z+=cos(h*3.9-t*8.)*.16*h;vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*vec3(position.x,-.35,position.z)),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}',
        fragmentShader:n+`uniform float t,a,i;varying vec2 w;varying float h,f;void main(){float q=h*6.5+t*(15.+i*4.);vec2 r=vec2(w.x*cos(q)-w.y*sin(q),w.x*sin(q)+w.y*cos(q));float k=ns(vec3(r*1.9,h*2.2-t*1.5+i*5.))*.65+ns(vec3(r*4.6,h*5.-t*3.))*.35,e=smoothstep(.36,.58,k);vec3 c=mix(vec3(.10,.30,.27),vec3(.30,.62,.50),e);c=mix(c,vec3(.72,.92,.80),smoothstep(.60,.70,k));float o=(.10+.62*e)*smoothstep(0.,.05,h)*(1.-smoothstep(.76,1.,h+(k-.5)*.35))*(.5+.5*smoothstep(.05,.5,f));gl_FragColor=vec4(c,o*a);}`}));m.renderOrder=3+i;m.frustumCulled=false;G.add(m)}
      const A=new V(a.x,0,a.z);this.add(G,L,(u,dt)=>{const t=u*L,c=Z(),g=Math.min(1,t/T);G.position.set(A.x+(c.x-A.x)*g,0,A.z+(c.z-A.z)*g);const q=.35+.65*Math.min(1,t/(T+.12)),o=Math.min(1,(L-t)/.25);G.scale.set(R*q*(2-o),Ht*q,R*q*(2-o));for(const m of G.children){m.material.uniforms.t.value=t;m.material.uniforms.a.value=Math.min(1,t*14)*o}
        for(let i=0;i<4;i++){const y=Math.random(),r=R*q*(.2+.9*y),b=rnd(6.283);this.burst(1,{x:G.position.x+Math.cos(b)*r,y:.1+y*Ht*q*.9,z:G.position.z+Math.sin(b)*r},{c:i?'#d6ffe6':'#8fd9b0',v:.6,up:1.6,g:0,life:.4,size:.34,spread:.05,dir:{x:-Math.sin(b)*8,y:0,z:Math.cos(b)*8}})}
        if(t>=T&&!done.r){done.r=1;this.ring({x:c.x,y:0,z:c.z},{r:4*s,c:'#c8ffe0',life:.45,w:.14})}for(let i=0;i<4;i++)if(t>=T+i*.2)H(i,4)})}}
  // 空から落ちてささる剣 / 飛ぶ三日月の斬撃 (闇の騎士)
  swordG(){if(this.gS2)return this.gS2;const P=[],q=(...v)=>{for(const p of v)P.push(...p)},R=(y,w,d)=>[[w,y,0],[0,y,d],[-w,y,0],[0,y,-d]],L=[R(0,.001,.001),R(.55,.20,.07),R(2.3,.25,.08),R(2.45,.62,.12),R(2.6,.10,.10),R(3.2,.07,.07),R(3.4,.15,.15),R(3.6,.001,.001)];for(let k=0;k<L.length-1;k++)for(let e=0;e<4;e++){const f=(e+1)%4,a=L[k],b=L[k+1];q(a[e],b[e],a[f],a[f],b[e],b[f])}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();return this.gS2=g}
  fallsword(p,{c='#ff2a48',T=.3,s=1,life=1.1,d=0}={}){const G=new THREE.Group(),m=new THREE.Mesh(this.swordG(),new THREE.MeshToonMaterial({color:'#6a5f78',emissive:c,emissiveIntensity:.10,side:2,transparent:true})),h=new THREE.Mesh(this.swordG(),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.9,side:1}));h.scale.set(1.28,1.02,1.7);h.position.y=-.03;m.renderOrder=1;m.userData.own=0;G.add(m,h);const a=rnd(6.28),x=p.x+0,z=p.z+0;let e=0;G.rotation.set(rnd(-.14,.14),a,rnd(-.14,.14));G.visible=false;this.add(G,d+T+life,k=>{const t=k*(d+T+life)-d;if(t<0)return;G.visible=true;const u=Math.min(1,t/T);G.position.set(x,14*(1-u*u)-.35*s,z);G.scale.setScalar(s*(.6+.4*Math.min(1,t*6)));const o=Math.min(1,(T+life-t)/.35);m.material.opacity=o;h.material.opacity=.9*o;if(u>=1&&!e){e=1;this.burst(12,{x,y:.2,z},{c,v:6,up:4,g:-9,life:.45,size:.4});this.flash({x,y:.3,z},{r:1.1*s,c,life:.14})}})}
  // つらら: 上から落ちてきて床にささり, くだける
  icicle(p,{c='#8fdcff',T=.3,s=1,life=.8,d=0}={}){const M=this.iM(1),m=new THREE.Mesh(iceGeo().ic,M),x=p.x+0,z=p.z+0;m.userData.own=0;let e=0;m.rotation.set(rnd(-.12,.12),rnd(6),rnd(-.12,.12));m.visible=false;
    this.add(m,d+T+life,k=>{const t=k*(d+T+life)-d;if(t<0)return;const u=Math.min(1,t/T);m.visible=t<T+life*.62;m.position.set(x,13*(1-u*u)-.45*s,z);m.scale.setScalar(s*(.6+.4*Math.min(1,t*6)));if(u<1)this.burst(1,{x,y:m.position.y+2.6*s,z},{c:'#e6f6ff',v:.6,up:0,g:-1,life:.35,size:.3,spread:.3});
      if(u>=1&&!e){e=1;this.burst(12,{x,y:.3,z},{c:'#eef9ff',v:7,up:5,g:-10,life:.5,size:.3});this.frost({x,z},{r:1.5*s,life:life+.3});this.shards({x,z},{n:7,r:.4*s,h:.6,s:s*.8,v:6,life:.6})}
      if(e===1&&t>=T+life*.62){e=2;this.shards({x,z},{n:12,r:.35*s,h:2.6*s,s:s*1.15,v:3.4,life:.75});this.burst(10,{x,y:1.2*s,z},{c:'#f2fbff',v:3.5,up:1,g:-5,life:.5,size:.26,spread:.6})}})}
  // 氷のとげ: 面の立った結晶が床から生える
  iceSpikes(p,{n=8,r=2,h=2.6,life=.9}={}){const W=new THREE.Group(),S=iceGeo().S,M=this.iM(1),I=S.map((g,k)=>new THREE.InstancedMesh(g,M,Math.max(1,Math.ceil((n-k)/4)))),o=new THREE.Object3D();for(const q of I){q.userData.own=0;q.frustumCulled=false;W.add(q)}
    for(let i=0;i<Math.max(n,4);i++){const a=i/n*6.283*1.62+rnd(.5),q=Math.sqrt((i+.4)/n)*r*.82,s=(1.18-.58*q/r)*rnd(.7,1.2),w=(.27*s+.08)*rnd(.85,1.25)*Math.min(1.5,Math.max(1,h/3.4));o.scale.set(w,h*s,w*rnd(.8,1.15));o.position.set(Math.cos(a)*q,-.05,Math.sin(a)*q);o.rotation.set(Math.sin(a)*.72*q/r+rnd(-.1,.1),rnd(6),-Math.cos(a)*.72*q/r+rnd(-.1,.1));o.updateMatrix();I[i%4].setMatrixAt(Math.floor(i/4),o.matrix)}
    W.position.set(p.x,0,p.z);let e=0;const end=Math.max(.2,life-.22);this.add(W,life,k=>{const t=k*life;M.uniforms.uG.value=t;if(t>=end&&!e){e=1;W.visible=false;this.shards(p,{n:Math.min(16,6+Math.round(n*.8)),r:r*.75,h:h*.75,s:Math.min(1.7,.7+h*.16),v:3.6,life:.7});this.burst(8,{x:p.x,y:h*.35,z:p.z},{c:'#f2fbff',v:3.5,up:1.5,g:-5,life:.5,size:.28,spread:r*.6})}});
    this.frost(p,{r,life:life+.45});this.burst(6,{x:p.x,y:.4,z:p.z},{c:'#eef9ff',v:4,up:3,g:-6,life:.5,size:.26,spread:r*.5})}
  // 氷晶の光弾: ごつごつした氷のかたまり
  iceShot(){const G=new THREE.Group(),m=new THREE.Mesh(iceGeo().shot,this.iM(0));m.userData.own=0;G.add(m);return G}
  // 吹雪: 前へ吹きつける白い風と, 雪のつぶ
  snow(p,yaw,{n=16,c='#ffffff',spd=17,w=.55,len=11,life=.6}={}){this.gN=this.gN||new THREE.CylinderGeometry(1,.07,1,40,40,true).rotateX(Math.PI/2).translate(0,0,.5);
    const m=new THREE.Mesh(this.gN,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{t:{value:rnd(9)},a:{value:0}},vertexShader:'varying vec3 o;varying float z;uniform float t;void main(){vec3 p=position;z=p.z;o=p;float an=atan(p.y,p.x);p.xy*=1.+.16*sin(an*5.+z*9.-t*14.);vec4 v=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;}',
      fragmentShader:FN+'varying vec3 o;varying float z;uniform float t,a;void main(){float an=atan(o.y,o.x);vec3 q=vec3(cos(an+z*2.6)*2.2,sin(an+z*2.6)*2.2,z*3.2-t*7.);float k=fb(q*1.3)*.65+fb(q*3.1+3.)*.35,s=smoothstep(.40,.66,k)*smoothstep(.0,.16,z)*(1.-smoothstep(.62,1.,z));vec3 c=mix(vec3(.34,.62,.98),vec3(1.),smoothstep(.48,.72,k));gl_FragColor=vec4(c,s*a);}'}));
    m.userData.own=1;m.position.set(p.x,p.y,p.z);m.rotation.y=yaw;const R=Math.tan(w)*len;this.add(m,life,k=>{m.material.uniforms.t.value+=.016;m.material.uniforms.a.value=Math.min(1,k*7)*(1-k*k)*.95;const e=Math.min(1,.35+k*3);m.scale.set(R*.95*e,R*.34*e,len*e)});
    for(let i=0;i<n;i++){const a=yaw+rnd(-w,w),v=spd*rnd(.6,1.1);this.burst(1,{x:p.x+rnd(-.6,.6),y:p.y+rnd(-.8,.8),z:p.z+rnd(-.6,.6)},{c:i%2?c:'#6fbcff',v:.6,up:0,g:-.6,life:rnd(.5,.9),size:rnd(.4,.8),dir:{x:Math.sin(a)*v,y:rnd(-1.6,.6),z:Math.cos(a)*v}})}}
  crescent(p,yaw,{c='#ff2a48',spd=22,len=16,s=1}={}){const g=this.gCr||(this.gCr=new THREE.RingGeometry(.62,1,40,1,-1.25,2.5).rotateZ(Math.PI/2).rotateX(Math.PI/2)),m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,uniforms:{c:{value:new THREE.Color(c)},a:{value:1}},vertexShader:'varying vec3 o;void main(){o=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 c;uniform float a;varying vec3 o;void main(){float r=length(o.xz),h=abs(atan(o.x,o.z))/1.25,k=smoothstep(.62+.36*h*h,1.,r)*(1.-smoothstep(.75,1.,h));gl_FragColor=vec4(mix(c,vec3(1.),smoothstep(.9,1.,r)*.7)*k*1.5*a,k*a);}'}));m.userData.own=0;m.frustumCulled=false;const x=p.x,z=p.z,y=p.y,L=len/spd;m.rotation.y=yaw;this.add(m,L,k=>{const d=k*len;m.position.set(x+Math.sin(yaw)*d,y,z+Math.cos(yaw)*d);m.scale.set(2.2*s*(.7+.5*k),1,2.2*s*(.7+.5*k));m.material.uniforms.a.value=Math.min(1,(1-k)*4);this.burst(2,{x:m.position.x+rnd(-1.5,1.5)*s,y:.15,z:m.position.z+rnd(-1.5,1.5)*s},{c,v:2,up:3,g:-4,life:.4,size:.34})})}
  // 空を暗くする幕 (奥義の間)
  dome({c='#05030c',life=30,off=0}={}){if(off){if(this.dq.m&&!this.dq.m.e)this.dq.m.e=1e-4;return}if(this.dq.m){this.dq.m.e=1}const m=new THREE.Mesh(this.gS,new THREE.MeshBasicMaterial({color:c,side:1,transparent:true,opacity:0,depthWrite:false,fog:false}));m.scale.setScalar(95);m.renderOrder=-1;const q=this.dq.m={e:0};this.add(m,life,(k,dt)=>{q.a=Math.min(1,(q.a||0)+dt*1.6);if(q.e||k>.97)q.e=(q.e||0)+dt*1.4;m.material.opacity=.80*q.a*Math.max(0,1-(q.e||0));m.visible=m.material.opacity>.01;if(this.dq.m===q&&(q.e||0)>=1)this.dq.m=null})}
  rockG(){if(this.gRk)return this.gRk;const g=new THREE.IcosahedronGeometry(1,3),p=g.attributes.position,h=(x,y,z)=>{const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5;return s-Math.floor(s)};for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=.80+.13*Math.sin(x*4.1+y*2.3)*Math.cos(z*3.7-y*3.1)+.17*h(Math.round(x*2.4),Math.round(y*2.4),Math.round(z*2.4));p.setXYZ(i,x*k,y*k,z*k)}const G=g.toNonIndexed();G.computeVertexNormals();return this.gRk=G}
  // 巨大な物が頭上で大きくなり, 落ちてくる: rock / fire / ice / orb / sword
  giant(kind,p,{r=6,c='#ff7a2a',T=2,D=.42,h0=18}={}){const G=new THREE.Group();let M=null,m;
    if(kind==='rock'){m=new THREE.Mesh(this.rockG(),new THREE.MeshStandardMaterial({color:'#8d7a6c',roughness:1,emissive:c,emissiveIntensity:.05,flatShading:true}));m.castShadow=true}
    else if(kind==='ice'){M=this.iM(1);m=new THREE.Mesh(iceGeo().shot,M);m.scale.setScalar(1.35)}
    else{m=this.fireball(c,1)}
    m.userData.own=0;G.add(m);const X=p.x,Z=p.z,L=T+D+.12;let e=0,aa=0;const hl=new THREE.Mesh(this.gS,new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.16,blending:THREE.AdditiveBlending,depthWrite:false,side:1}));hl.scale.setScalar(1.3);if(kind!=='rock')G.add(hl);
    this.add(G,L,(k,dt)=>{const t=k*L,g=Math.min(1,t/(T*.8)),s=r*(1-(1-g)**3),u=Math.max(0,Math.min(1,(t-T)/D));aa+=(dt||0);G.scale.setScalar(Math.max(.01,s*(u>=1?1-(t-T-D)/.13:1)));G.position.set(X,(h0+r*.5)*(1-u*u)+r*.35*u*u,Z);m.rotation.set(aa*.5,aa*.8,0);if(m.material.uniforms?.t)m.material.uniforms.t.value=aa;
      if(t<T&&Math.random()<.8){const a=rnd(6.28),d=r*rnd(1.3,2.4);this.burst(2,{x:X+Math.cos(a)*d,y:h0+rnd(-r,r),z:Z+Math.sin(a)*d},{c,v:.5,up:0,g:0,life:.55,size:.8,dir:{x:-Math.cos(a)*d*2,y:0,z:-Math.sin(a)*d*2}})}
      if(u>0&&u<1)this.burst(4,{x:X,y:G.position.y+r*.6,z:Z},{c,v:4,up:6,g:0,life:.5,size:1,spread:r*.6});
      if(u>=1&&!e){e=1;this.burst(70,{x:X,y:1.2,z:Z},{c,v:15,up:9,g:-9,life:1.1,size:.9,spread:r*.4});this.flash({x:X,y:r*.4,z:Z},{r:r*1.7,c,life:.3});this.ring({x:X,y:0,z:Z},{r:r*3,c:'#ffffff',life:.6,w:.3});if(kind==='ice')this.shards({x:X,z:Z},{n:16,r:r*.8,h:r*.6,s:2.2,v:9,life:1})
        if(kind==='rock')for(let i=0;i<7;i++){const b=new THREE.Mesh(this.rockG(),new THREE.MeshStandardMaterial({color:'#8d7a6c',roughness:1,flatShading:true})),a=i*.9+rnd(.5),v=rnd(5,11),w=rnd(6,11),z=r*rnd(.12,.26);b.userData.own=0;this.add(b,1.15,q=>{const s=q*1.15;b.position.set(X+Math.cos(a)*v*s,Math.max(z*.5,z+w*s-15*s*s),Z+Math.sin(a)*v*s);b.rotation.set(s*5,s*4,i);b.scale.setScalar(z*(q>.75?(1-q)*4:1))})}}})}
  // 大技の床いっぱいの魔法陣 + 空へのびる光の柱
  seal({x=0,z=0},{r=20,c='#ff7a2a',life=2.4}={}){const m=new THREE.Mesh(this.gR,this.mat(FN+`float ln(float d,float w){return 1.-smoothstep(w*.4,w,abs(d));}vec2 pm(vec2 p,float n){float a=atan(p.x,p.y),k=6.28318/n;a=mod(a+k*.5,k)-k*.5;return length(p)*vec2(sin(a),cos(a));}
    void main(){vec2 p=P.xz;float r=length(p),g=min(1.,t*4.),A=t*1.1;mat2 M=mat2(cos(A),-sin(A),sin(A),cos(A));vec2 a=M*p,b=a*mat2(cos(A*2.),sin(A*2.),-sin(A*2.),cos(A*2.));float o=max(ln(r-.97,.014),ln(r-.90,.007));o=max(o,ln(r-.56,.010));o=max(o,ln(r-.24,.010));vec2 u=pm(a,3.),v=pm(-a,3.);o=max(o,ln(u.y-.45,.010)*step(r,.9));o=max(o,ln(v.y-.45,.010)*step(r,.9));vec2 k=pm(b,8.);o=max(o,ln(length(k-vec2(0.,.73))-.13,.008));o=max(o,ln(abs(k.x)*1.7+abs(k.y-.40)*.8-.07,.012));float an=atan(a.x,a.y);o=max(o,step(.90,r)*step(r,.97)*step(.5,hh(vec3(floor(an*22.),floor(r*46.),1.)))*.8);o*=smoothstep(g,g-.12,r)*(1.-smoothstep(.75,1.,t));float gl=exp(-abs(r-g)*26.)*(1.-g)*2.;float bg=(1.-r)*.10*(1.-t);gl_FragColor=vec4(mix(c,vec3(1.),o*.35)*(o*1.25+gl+bg)*step(r,1.),1.);}`,{}));m.material.uniforms.c.value.set(c);m.position.set(x,.09,z);m.scale.setScalar(r);m.renderOrder=1;this.add(m,life,k=>{m.material.uniforms.t.value=k});
    for(let i=0;i<8;i++){const a=i*Math.PI/4;this.pillar({x:x+Math.sin(a)*r*.93,z:z+Math.cos(a)*r*.93},{r:.8,h:30,c,life:life*.8})}
    for(let i=0;i<60;i++){const a=rnd(6.28),d=r*Math.sqrt(Math.random());this.burst(1,{x:x+Math.sin(a)*d,y:.2,z:z+Math.cos(a)*d},{c,v:.4,up:rnd(4,12),g:3,life:rnd(.8,1.8),size:.6,spread:.1})}}
  // 大爆発: 光の球 + ふくらむ輪 + 四方の光
  nova({x=0,z=0},{r=20,c='#ff7a2a',life=1.1}={}){const m=new THREE.Mesh(this.gG||(this.gG=new THREE.IcosahedronGeometry(1,30)),new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,uniforms:{t:{value:0},c:{value:new THREE.Color(c)}},vertexShader:FN+'varying float f,h;uniform float t;void main(){h=fb(position*3.+t*1.5);vec4 v=modelViewMatrix*vec4(position*(.9+h*.2),1.);f=abs(dot(normalize(normalMatrix*position),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}',fragmentShader:'varying float f,h;uniform float t;uniform vec3 c;void main(){float k=pow(1.-f,3.4)*(.3+h*1.5)*(1.-t)*(1.-t);gl_FragColor=vec4(mix(c,vec3(1.),k*.45)*k*.95,1.);}'}));m.position.set(x,0,z);this.add(m,life,k=>{m.material.uniforms.t.value=k;m.scale.setScalar(Math.max(.01,r*(1-(1-k)**3)))});
    for(let i=0;i<3;i++)this.ring({x,y:.4+i*2.2,z},{r:r*(1.1+i*.35),c:i?c:'#ffffff',life:life*(.7+i*.2),w:.34});for(let i=0;i<8;i++){const a=i*.785+rnd(.3),d=r*rnd(.45,.95);this.pillar({x:x+Math.sin(a)*d,z:z+Math.cos(a)*d},{r:rnd(.5,1.3),h:rnd(18,34),c:i%3?c:'#ffffff',life:rnd(.6,1.1)})}
    this.burst(80,{x,y:1.5,z},{c,v:24,up:12,g:-10,life:1.4,size:1.1,spread:r*.25});this.burst(40,{x,y:1.5,z},{c:'#ffffff',v:16,up:16,g:-12,life:1.1,size:.8,spread:r*.3})}
  // ワールドエンド: ありえない大きさのメテオ。進み具合 k(0-1) は main.js が動かす
  meteor(){const G=new THREE.Group(),n=FN,U={t:{value:0},h:{value:0}},m=new THREE.Mesh(new THREE.IcosahedronGeometry(1,40),new THREE.ShaderMaterial({uniforms:U,vertexShader:n+'varying vec3 o;varying float f,H;void main(){vec3 p=position;o=p;float a=fb(p*2.1),b=fb(p*6.3+4.);H=a*.65+b*.35;float cr=smoothstep(.62,.40,fb(p*3.1+9.));p*=.86+H*.26-cr*.05;vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*position),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}',
     fragmentShader:n+'varying vec3 o;varying float f,H;uniform float t,h;void main(){float a=fb(o*7.+2.),b=fb(o*19.),w=abs(fb(o*3.4+11.)-.5),w2=abs(fb(o*8.5+5.)-.5);float L=smoothstep(.020,.0,w)+smoothstep(.010,.0,w2)*.45;vec3 l=normalize(vec3(-.5,.7,.5));float d=clamp(dot(normalize(o),l)*.5+.5+(H-.5)*1.6+(b-.5)*.5,0.,1.);vec3 c=mix(vec3(.018,.010,.018),vec3(.17,.09,.085),floor(d*4.+a)/5.);float down=smoothstep(.15,-.85,o.y+(a-.5)*.7);float fl=fb(o*4.+vec3(0.,t*1.6,0.));c=mix(c,mix(vec3(.75,.12,.02),vec3(1.5,.62,.14),smoothstep(.3,.7,fl)),down*(.45+.55*h));c+=vec3(1.5,.36,.05)*L*(.5+.8*fl);c+=vec3(2.,1.3,.6)*pow(down,3.)*smoothstep(.45,.75,fl)*h;c+=vec3(1.4,.40,.08)*pow(1.-f,3.2)*(.8+h);gl_FragColor=vec4(c,1.);}'}));m.frustumCulled=false;G.add(m);
    const q=new THREE.Mesh(new THREE.CylinderGeometry(1.0,1.10,1,72,24,true).translate(0,.5,0),new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,uniforms:U,vertexShader:'varying vec3 o;varying float f;void main(){o=position;vec3 p=position;p.xz*=mix(1.02,.35,o.y);vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*vec3(position.x,.2,position.z)),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}',fragmentShader:n+'varying vec3 o;varying float f;uniform float t,h;void main(){vec2 a=normalize(o.xz);float n=fb(vec3(a*3.2,o.y*3.-t*3.4))*.6+fb(vec3(a*8.,o.y*7.-t*6.))*.4;float k=smoothstep(.38,.78,n+(1.-o.y)*.22)*(1.-smoothstep(.35,1.,o.y+n*.25))*f;gl_FragColor=vec4(mix(vec3(1.,.22,.04),vec3(1.4,.9,.45),k*k)*k*1.2,1.);}'}));q.frustumCulled=false;q.position.y=0;q.scale.set(.95,3.4,.95);G.add(q);G.userData.U=U;return G}
  // 巨大な斧が 回りながら場を横ぎる
  axe(p,{yaw=0,len=68,T=1.4,D=.42,s=3,c='#ff8a5a'}={}){const G=new THREE.Group(),A=new THREE.Group(),st=new THREE.MeshToonMaterial({color:'#8f97a6',emissive:c,emissiveIntensity:.14,side:2}),wd=new THREE.MeshToonMaterial({color:'#5a3a28'}),gd=new THREE.MeshToonMaterial({color:'#d9a441',emissive:'#6a3c08',emissiveIntensity:.4});
    if(!this.gAx){const h=new THREE.Shape();h.moveTo(.12,-.42);h.quadraticCurveTo(.75,-.55,1.25,-1.18);h.quadraticCurveTo(1.72,0,1.25,1.18);h.quadraticCurveTo(.75,.55,.12,.42);this.gAx=new THREE.ExtrudeGeometry(h,{depth:.10,bevelEnabled:true,bevelSize:.07,bevelThickness:.08,bevelSegments:1,curveSegments:10}).translate(0,1.55,-.05);this.gAh=new THREE.CylinderGeometry(.085,.10,4.3,8);this.gAb=new THREE.CylinderGeometry(.2,.2,.95,8).translate(0,1.55,0)}
    const add=(g,m,f)=>{const o=new THREE.Mesh(g,m);o.userData.own=0;o.castShadow=true;f&&f(o);A.add(o)};add(this.gAx,st);add(this.gAx,st,o=>o.rotation.y=Math.PI);add(this.gAh,wd);add(this.gAb,gd);A.rotation.x=Math.PI/2;G.add(A);G.scale.setScalar(s);const L=T+D+.05;
    this.add(G,L,k=>{const t=k*L,u=Math.max(0,Math.min(1,(t-T)/D)),d=u*len;G.visible=t>T;G.position.set(p.x+Math.sin(yaw)*d,1.5,p.z+Math.cos(yaw)*d);G.rotation.y=-t*21;if(G.visible)this.burst(5,G.position,{c,v:7,up:2,g:-4,life:.5,size:.8,spread:2.5})})}
  // 巨大な骨の手: 頭上にあらわれ, たたきつける
  hand(p,{T=1.4,D=.3,s=3.6,yaw=0,c='#a050ff',flip=false}={}){const G=new THREE.Group(),bm=new THREE.MeshToonMaterial({color:'#b9ab93',emissive:c,emissiveIntensity:.10});if(!this.gBo){const P=[[0,-.5],[.12,-.5],[.17,-.42],[.10,-.28],[.075,0],[.10,.28],[.17,.42],[.12,.5],[0,.5]].map(q=>new THREE.Vector2(...q));this.gBo=new THREE.LatheGeometry(P,9)}
    const bone=(a,b,w)=>{const o=new THREE.Mesh(this.gBo,bm),A=new V(...a),B=new V(...b),d=B.clone().sub(A),l=d.length();o.userData.own=0;o.castShadow=true;o.position.copy(A).addScaledVector(d,.5);o.quaternion.setFromUnitVectors(new V(0,1,0),d.normalize());o.scale.set(w,l*1.04,w);G.add(o)};
    const f=[[-.62,1.0,.95],[-.22,1.18,1.12],[.18,1.14,1.05],[.56,.98,.85]];for(const [x,l,q] of f){bone([x*.42,0,-.55],[x*.95,.10,.30],1.25);let P=[x*.95,.10,.30];for(const [z,y] of [[.52*l,.20],[.42*l,-.16],[.34*l,-.34]]){const N=[P[0]+x*.13,P[1]+y,P[2]+z*q];bone(P,N,.95);P=N}}bone([-.2,-.02,-.5],[-1.0,.02,-.05],1.2);bone([-1.0,.02,-.05],[-1.35,0,.42],1.05);bone([-1.35,0,.42],[-1.32,-.18,.85],.85);bone([-.16,0,-.55],[-.2,.5,-2.6],1.9);bone([.16,0,-.55],[.18,.5,-2.6],1.6);
    G.scale.set(flip?-s*1.35:s*1.35,s*1.35,s*1.35);bm.side=2;const X=p.x,Z=p.z,L=T+D+.55;G.rotation.y=yaw+Math.PI;let e=0;this.add(G,L,k=>{const t=k*L,g=Math.min(1,t/.5),u=Math.max(0,Math.min(1,(t-T)/D)),o=Math.max(0,(t-T-D)/.55);G.position.set(X,(8.2+Math.sin(t*5)*.35+(1-g)*8+(t>T-.35?2.5*Math.min(1,(t-T+.35)/.3):0))*(1-u*u)+.8-o*o*7,Z);G.rotation.x=-.42*(1-u);
      if(u<1&&Math.random()<.7)this.burst(2,{x:X+rnd(-3,3),y:G.position.y,z:Z+rnd(-3,3)},{c,v:1.2,up:-1,g:0,life:.7,size:.8});if(u>=1&&!e){e=1;this.burst(50,{x:X,y:.6,z:Z},{c:'#e8dcc8',v:13,up:6,life:.9,size:.8,spread:3});this.ring({x:X,y:0,z:Z},{r:15,c,life:.6,w:.3})}})}
  // 地面の予兆
  tele(){const m=new THREE.Mesh(this.gR,this.mat(`varying vec3 Q;uniform vec3 Z[4];uniform float S,k,r0,A,L,W,H,r1;
    void main(){vec2 p=P.xz;float a=0.,e=0.,f=0.;float d=length(p);
     if(S<.5){a=step(d,1.);e=smoothstep(.93,.985,d)*a;f=step(d,k)*a;}
     else if(S<1.5){float g=abs(atan(p.x,p.y));float A1=max(A,1.55),c0=step(d,1.)*step(g,A),c1=step(d,r1)*step(g,A1);a=max(c0,c1);float e0=max(smoothstep(.95,.985,d),smoothstep(A-.045/max(d,.1),A,g)*step(r1,d)),e1=max(smoothstep(r1-.05,r1-.015,d)*step(A,g),smoothstep(A1-.045/max(d,.05),A1,g));e=max(c0*e0,c1*e1);f=a*step(d,max(k,r1*min(1.,k*1.6)));}
     else if(S<2.5){float z=p.y*.5+.5;float x=abs(p.x);a=1.;e=max(smoothstep(1.-.12/W,1.,x),max(smoothstep(1.-.12/L,1.,z),1.-smoothstep(0.,.12/L,z)));f=step(z,k);float ch=fract(z*L*.5-k*3.);f+=step(ch,.25)*.35;}
     else{a=step(d,1.)*step(r0,d);e=a*max(smoothstep(.95,.985,d),1.-smoothstep(r0,r0+.03,d));f=a*step(d,r0+(1.-r0)*k);}
     float o=a*(.13+f*.26)+e*.9;o*=.75+.25*H;vec3 q=mix(c,vec3(1.),H*.75);if(length(Q.xz)>21.9)discard;for(int i=0;i<4;i++)if(Z[i].z>0.){float g=distance(Q.xz,Z[i].xy)/Z[i].z;if(g<1.){o=.16+.75*smoothstep(.86,.97,g);q=vec3(.45,1.,.72);}}gl_FragColor=vec4(q*(1.+H),o);}`,
     {S:{value:0},k:{value:0},r0:{value:0},A:{value:1},L:{value:1},W:{value:1},H:{value:0},r1:{value:0},Z:{value:[0,1,2,3].map(()=>new V())}},{blend:THREE.NormalBlending}));m.material.vertexShader='varying vec2 u;varying vec3 P,Q;void main(){u=uv;P=position;vec4 w=modelMatrix*vec4(position,1.);Q=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';m.renderOrder=2;m.position.y=.05;return m}
  update(dt){
    for(let i=0;i<this.N;i++){const L=this.pl[i*4];if(L<=0){this.pz[i*2]=0;continue}
      const n=L-dt;this.pl[i*4]=n;const d=1-1.6*dt;this.pv[i*3]*=d;this.pv[i*3+2]*=d;this.pv[i*3+1]=this.pv[i*3+1]*d+this.pl[i*4+3]*dt;
      for(let k=0;k<3;k++)this.pp[i*3+k]+=this.pv[i*3+k]*dt;
      if(this.pp[i*3+1]<.03&&this.pl[i*4+3]<0){this.pp[i*3+1]=.03;this.pv[i*3+1]*=-.35}
      const k=Math.max(0,n/this.pl[i*4+1]);this.pz[i*2]=this.pl[i*4+2]*(.4+.6*k);this.pz[i*2+1]=k}
    for(const n of ['position','col','sz'])this.pts.geometry.attributes[n].needsUpdate=true;
    for(let i=this.items.length-1;i>=0;i--){const q=this.items[i];q.t+=dt;if(q.t>=q.life){this.kill(q);this.items.splice(i,1)}else q.f&&q.f(q.t/q.life,dt,q)}
  }
}
// 剣の軌跡
export class Trail{
  constructor(scene,c='#ffd98a'){this.n=72;this.p=[];const g=new THREE.BufferGeometry();this.a=new Float32Array(this.n*2*3);this.o=new Float32Array(this.n*2);g.setAttribute('position',new THREE.BufferAttribute(this.a,3));g.setAttribute('o',new THREE.BufferAttribute(this.o,1));
    const ix=[];for(let i=0;i<this.n-1;i++)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);g.setIndex(ix);
    this.m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,uniforms:{c:{value:new THREE.Color(c)}},vertexShader:'attribute float o;varying float a;void main(){a=o;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',fragmentShader:'varying float a;uniform vec3 c;void main(){gl_FragColor=vec4(c*a*1.8,a);}'}));this.m.frustumCulled=false;scene.add(this.m)}
  // 刃の通り道を細かく記録し, 時間で薄くする
  push(on,A,B,dt){for(const q of this.p)q[7]+=dt;const z=this.p[0];if(on)on=z?Math.min(1,Math.max(0,(Math.hypot(B.x-z[3],B.y-z[4],B.z-z[5])/Math.max(dt,1e-4)-5)/14)):0; // 速く動く間だけ光る
    if(z&&z[6]>0)on=z[6]+(on-z[6])*Math.min(1,dt*110);
    this.p.unshift([A.x,A.y,A.z,B.x,B.y,B.z,+on,0]);while(this.p.length>this.n)this.p.pop()}
  update(on,A,B,dt=1/60){if(A)this.push(on,A,B,dt);const L=this.p.length-1;let z=0;
    for(let i=0;i<this.n;i++){const q=this.p[Math.min(i,L)];for(let e=0;e<6;e++)this.a[i*6+e]=q[e];const f=i>L?0:Math.max(0,1-q[7]/.15)**1.5*q[6];this.o[i*2]=f*.1;this.o[i*2+1]=f*.72;if(f>.002)z=1}
    this.m.visible=!!z;
    this.m.geometry.attributes.position.needsUpdate=this.m.geometry.attributes.o.needsUpdate=true}
}
export {rnd,V};
