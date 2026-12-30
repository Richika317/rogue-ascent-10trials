// エフェクト: 粒子・斬撃・衝撃波・予兆表示など
import * as THREE from 'three';
import {iceMat,iceGeo,FROST} from './ice.js';
import {thunder} from './thunder.js';
import {hikari,noiseTex} from './hikari.js';
const V=THREE.Vector3,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
const FN=`float hh(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5);}float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb(vec3 p){return ns(p)*.55+ns(p*2.1+3.)*.3+ns(p*4.3+7.)*.15;}
`;
export class FX{
  constructor(scene){this.s=scene;this.clk={value:0};this.items=[];this.im=[];this.dq={m:null};this.N=1400;this.i=0;
    const N=this.N;this.pp=new Float32Array(N*3);this.pc=new Float32Array(N*3);this.pz=new Float32Array(N*2);this.pv=new Float32Array(N*3);this.pl=new Float32Array(N*4);
    this.gR=new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2);this.gC=new THREE.CylinderGeometry(1,1,1,24,1,true).translate(0,.5,0);this.gK=new THREE.ConeGeometry(1,1,5).translate(0,.5,0);this.gS=new THREE.IcosahedronGeometry(1,2);
    this.gB=new THREE.CylinderGeometry(1,1,1,14,1,true).rotateX(Math.PI/2).translate(0,0,.5);
    this.initH();
  }
  clear(){for(const i of this.items)this.kill(i);this.items=[];this.pl.fill(0);this.pz.fill(0)}
  kill(i){this.s.remove(i.m);i.m.traverse?.(o=>{if(o.isMesh){if(o.material.userData.fp){const L=this.fp[o.material.userData.fp];if(!L.includes(o.material))L.push(o.material)}else if(o.material.userData.pool){if(!this.im.includes(o.material))this.im.push(o.material)}else o.material.dispose();if(o.isInstancedMesh)o.dispose();if(o.userData.own)o.geometry.dispose()}})}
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
  // 弧の斬撃: するどい刃先・色の帯・流れるすじ・消えぎわのちぎれ
  // 光の柱: ふちがやわらかく消える光の中を、細いすじが立ちのぼる
  // 床に落ちる光
  glow(p,{r=2,c='#fff',life=.5}={}){const m=new THREE.Mesh(this.gR,this.mat('void main(){float d=length(P.xz);if(d>1.)discard;float k=pow(1.-d,2.6)*(1.-t)*(1.-t);gl_FragColor=vec4(mix(c,vec3(1.),k*.5)*k*.9,1.);}',{}));m.material.uniforms.c.value.set(c);m.position.set(p.x,.05,p.z);m.scale.setScalar(r);this.add(m,life,k=>{m.material.uniforms.t.value=k})}
  spikes(p,{n=7,r=2,h=2.4,c='#8fe3ff',life=.9,ice=0}={}){
    if(ice)return this.iceSpikes(p,{n,r,h,life});
    this.gSh=this.gSh||[0,1,2].map(v=>{const g=new THREE.CylinderGeometry(.05,1,1,5+v,3).translate(0,.5,0),p=g.attributes.position,S=(a,b)=>{const q=Math.sin(a*91.7+b*47.3+v*13)*43758.5;return q-Math.floor(q)};for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=.78+.5*S(Math.round(Math.atan2(x,z)*3),Math.round(y*3));p.setXYZ(i,x*k+y*y*.35,y,z*k)}const n=g.toNonIndexed();n.computeVertexNormals();const N=n.attributes.normal,C=new Float32Array(N.count*3);for(let i=0;i<N.count;i++){const l=.42+.58*Math.max(0,N.getX(i)*-.4+N.getY(i)*.7+N.getZ(i)*.5),t=.62+.5*n.attributes.position.getY(i);C.set([l*t,l*t,l*t],i*3)}n.setAttribute('color',new THREE.BufferAttribute(C,3));return n});
    const G=new THREE.Group(),m=new THREE.Object3D(),K=[0,1,2].map(v=>{const I=new THREE.InstancedMesh(this.gSh[v],new THREE.MeshBasicMaterial({color:new THREE.Color(c).lerp(new THREE.Color('#fff'),.12),vertexColors:true}),Math.ceil(n/3));I.frustumCulled=false;I.userData.own=0;G.add(I);return I});
    for(let i=0;i<Math.ceil(n/3)*3;i++){const a=i*2.4+rnd(.5),q=Math.sqrt((i+.3)/n)*r*.9,s=(1.15-.5*q/r)*rnd(.7,1.15);m.position.set(Math.cos(a)*q,-.05,Math.sin(a)*q);m.rotation.set(Math.sin(a)*.62*q/r,rnd(6),-Math.cos(a)*.62*q/r);m.scale.set(.30*s*Math.min(1.6,.6+h*.2),h*s,.30*s*Math.min(1.6,.6+h*.2));m.updateMatrix();K[i%3].setMatrixAt(Math.floor(i/3),m.matrix)}
    this.crackle(p,{r:r*1.35,life:life+.7,c:'#1a1210'});G.position.set(p.x,0,p.z);this.burst(Math.min(14,n+3),{x:p.x,y:.3,z:p.z},{c:'#b8a894',v:4,up:3.5,g:-7,life:.7,size:.8,spread:r*.5});this.add(G,life,k=>{const q=k<.10?1-(1-k/.10)**3:k>.72?1-((k-.72)/.28)**2:1;G.scale.set(1,Math.max(.01,q),1)})}
  // 地面のひび (あとが しばらく残る)
  crackle(p,{r=3,life=1.4,c='#1a1210',g=null}={}){const m=new THREE.Mesh(this.gR,this.mat(FN+`uniform float s;uniform vec3 g2;void main(){vec2 p=P.xz;float d=length(p);if(d>1.)discard;float a=atan(p.y,p.x),z=0.;for(int i=0;i<2;i++){float n=i==0?7.:13.,o=ns(vec3(p*3.4+s,s))*1.5+ns(vec3(p*8.,s))*.5,q=abs(fract(a*n/6.2832+o*.55+s)-.5)/n*6.2832*d;z=max(z,1.-smoothstep(.0,(i==0?.050:.028)*(1.15-d),q));}z*=smoothstep(min(1.,t*14.),min(1.,t*14.)-.2,d+.25*ns(vec3(a*3.,s,1.)))*(1.-smoothstep(.55,1.,t));float dk=(1.-d)*.30*(1.-smoothstep(.3,1.,t));gl_FragColor=vec4(mix(c,g2,step(.01,g2.r+g2.g+g2.b)*(1.-t)),max(z*.85,dk));}`,{s:{value:rnd(9)},g2:{value:new THREE.Color(g||'#000')}},{blend:THREE.NormalBlending}));m.material.uniforms.c.value.set(c);m.renderOrder=1;m.position.set(p.x,.03+Math.random()*.02,p.z);m.rotation.y=rnd(6);m.scale.setScalar(r);this.add(m,life,k=>{m.material.uniforms.t.value=k})}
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
    float s=fb(o*5.5+vec3(0.,-t*2.6,t))*.6+fb(o*12.+vec3(t,-t*3.4,0.))*.4,k=h*.75+s*.75-f*.05;vec3 q=mix(vec3(.42,.05,.02),vec3(.86,.20,.05),smoothstep(.50,.62,k));q=mix(q,vec3(.98,.46,.12),smoothstep(.64,.74,k));q=mix(q,vec3(1.05,.80,.36),smoothstep(.78,.88,k));q=mix(q,vec3(1.,.42,.10),pow(clamp(1.-f,0.,1.),3.)*.8);gl_FragColor=vec4(q,1.);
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
  iM(f=1){const m=this.im.pop()||iceMat(),u=m.uniforms;u.uO.value=1;u.uF.value=f;u.uG.value=99;return m}
  ice(r){const G=new THREE.Group(),m=new THREE.Mesh(iceGeo().shot,this.iM(0));m.userData.own=0;m.scale.set(r*1.5,r*1.5,r*.85);G.add(m);return G}
  // くだけた氷のかけら
  shards(p,{n=10,r=1,h=1.5,s=1,v=5,life=.75}={}){const M=this.iM(0),I=new THREE.InstancedMesh(iceGeo().sh,M,n),o=new THREE.Object3D(),A=Array.from({length:n},()=>{const a=rnd(6.283),q=Math.sqrt(Math.random())*r;return{x:Math.cos(a)*q,y:rnd(.15,h),z:Math.sin(a)*q,vx:Math.cos(a)*v*rnd(.25,1),vy:rnd(1,v*.9),vz:Math.sin(a)*v*rnd(.25,1),w:rnd(4,13),u:rnd(6),k:s*rnd(.10,.34)}});I.userData.own=0;I.frustumCulled=false;I.position.set(p.x,p.y||0,p.z);
    this.add(I,life,q=>{const t=q*life;A.forEach((c,i)=>{const y=Math.max(.05-(p.y||0),c.y+c.vy*t-9.5*t*t),g=y<=.06?.4:1;o.position.set(c.x+c.vx*t,y,c.z+c.vz*t);o.rotation.set(c.u+t*c.w*g,c.u*2,t*c.w*.7*g);o.scale.setScalar(c.k);o.updateMatrix();I.setMatrixAt(i,o.matrix)});I.instanceMatrix.needsUpdate=true;M.uniforms.uO.value=Math.min(1,(1-q)*3)})}
  frost(p,{r=2,life=1.1}={}){const m=new THREE.Mesh(this.gR,this.mat(FROST,{a:{value:1}},{blend:THREE.NormalBlending}));m.renderOrder=1;m.position.set(p.x,.035+Math.random()*.02,p.z);m.rotation.y=rnd(6.28);m.scale.setScalar(r*1.35);this.add(m,life,k=>{m.material.uniforms.t.value=k})}
  // 技のカード: キャラの横に 小さく裏から表へめくれて出て、下から光になってとける
  cardTex(n){this.cT=this.cT||{};if(!this.cT[n]){const t=this.cT[n]=new THREE.TextureLoader().load(`img/fu_${n}.webp`);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4}return this.cT[n]}
  card(p,n,{c='#ffd98a',life=.74,s=1}={}){const m=new THREE.Mesh(this.gCd=this.gCd||new THREE.PlaneGeometry(.56,1),new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{map:{value:this.cardTex(n)},k:{value:0},f:{value:0},c:{value:new THREE.Color(c)}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
      fragmentShader:`uniform sampler2D map;uniform float k,f;uniform vec3 c;varying vec2 u;float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}float n(vec2 p){vec2 i=floor(p),q=fract(p);q=q*q*(3.-2.*q);return mix(mix(h(i),h(i+vec2(1,0)),q.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),q.x),q.y);}
void main(){vec4 t=texture2D(map,u);if(t.a<.3)discard;float e=u.y+.22*(n(u*vec2(9.,15.))-.5)-(k*1.3-.15);if(e<0.)discard;float g=exp(-e*13.)*step(.001,k);vec3 q=t.rgb*(1.-g)+c*g*2.4+vec3(1.,.97,.86)*f;gl_FragColor=vec4(q,1.);}`}));m.renderOrder=6;m.userData.own=1;const b=new V(p.x,p.y,p.z);m.position.copy(b);
    this.add(m,life,(k,dt=0)=>{const t=k*life,a=Math.min(1,t/.16),o=1-(1-a)**3,U=m.material.uniforms;m.position.set(b.x,b.y+.12*o+.1*k,b.z);m.scale.set(s*o*Math.max(.03,Math.abs(Math.cos((1-o)*3.1))),s*(.6+.4*o),1);if(this.cq)m.quaternion.copy(this.cq);const z=Math.max(0,(t-.38)/(life-.38));U.k.value=z;U.f.value=Math.max(0,1-Math.abs(t-.13)/.06)*.4;if(dt&&z>0)this.burst(2,new V(b.x+rnd(-.24,.24)*s,b.y-.4*s+z*s,b.z),{c,v:.7,up:1.6,g:-1,life:.45,size:.2,spread:.04})})}
  // エルフィンの通常攻撃: 0 火球 / 1 氷塊 / 2 雷撃 / 3 竜巻。a:杖の先 z:当たる所 / at:動く相手の場所 hit(i,n):当たった時(自分の画面だけ)
  spell(k,a,z,{T=.2,s=1,at=null,hit=null}={}){a=a.clone();const Z=()=>at?at():z,done={};const H=(i,n)=>{if(!done[i]){done[i]=1;hit&&hit(i,n)}};
    if(k===0){const G=new THREE.Group(),B=[1,.7,.45].map(q=>{const m=this.fireball();m.userData.q=q;m.frustumCulled=false;G.add(m);return m});let e=0;
      this.add(G,T+.15,(u,dt)=>{const t=u*(T+.15),c=Z();if(e)return;B.forEach((m,i)=>{const g=Math.max(0,Math.min(1,(t-i*.022)/T));m.position.lerpVectors(a,c,g);m.scale.setScalar(.5*s*m.userData.q*Math.min(1,.4+t*12));m.material.uniforms.t.value=t+i*3});this.burst(3,B[0].position,{c:Math.random()<.5?'#ffb050':'#ff6a2a',v:2.2,up:.8,g:1,life:.4,size:.4*s});
        if(t>=T){e=1;G.visible=false;this.burst(34,c,{c:'#ff8a3a',v:9*s,up:2.5,g:-3,life:.6,size:.55*s});this.burst(12,c,{c:'#ffe08a',v:5*s,up:2,g:0,life:.4,size:.6*s});this.flash(c,{r:2*s,c:'#ffa050',life:.2});for(let i=0;i<4;i++){const m=this.fireball(),d=new V(rnd(-1,1),rnd(-.3,1),rnd(-1,1)).normalize(),L=rnd(.28,.42);this.add(m,L,q=>{m.position.copy(c).addScaledVector(d,.3+q*1.5*s);m.scale.setScalar(Math.max(.01,(.7-.7*q*q)*s));m.material.uniforms.t.value=q*L+i})}H(0,1)}})}
    else if(k===1){const G=this.ice(.42*s);let e=0;G.position.copy(a);this.add(G,T+.15,u=>{const t=u*(T+.15),g=Math.min(1,t/T),c=Z();if(e)return;G.position.lerpVectors(a,c,g);G.position.y+=Math.sin(g*Math.PI)*.35;G.lookAt(c);G.rotateZ(t*9);G.scale.setScalar(Math.min(1,.3+t*11));this.burst(3,G.position,{c:'#cdf3ff',v:1.4,up:.2,g:-2,life:.45,size:.34*s});
        if(t>=T){e=1;G.visible=false;this.burst(30,c,{c:'#d2f4ff',v:9*s,up:3,g:-9,life:.6,size:.42*s});this.flash(c,{r:1.7*s,c:'#8fe0ff',life:.16});this.shards(c,{n:12,r:.25*s,h:.3,s:s*1.1,v:6*s,life:.6});H(0,1)}})}
    else if(k===2){const c=Z().clone();this.zap(a,c,{w:.05*s,life:.16});this.burst(10,a,{c:'#fff2a0',v:4,up:0,g:0,life:.25,size:.35});this.bolt({x:c.x,z:c.z},{c:'#ffe27a',h:17,w:.06*s});this.flash(c,{r:2*s,c:'#fff3a0',life:.14});this.ring({x:c.x,y:0,z:c.z},{r:3.4*s,c:'#ffe96a',life:.32,w:.14});this.burst(26,c,{c:'#fff2a0',v:11*s,up:3,g:-6,life:.35,size:.4});
      for(let i=0;i<3;i++)this.zap(c,new V(c.x+rnd(-2.6,2.6),Math.max(.1,c.y+rnd(-1.6,1.2)),c.z+rnd(-2.6,2.6)),{c:i?'#ffe96a':'#c9b6ff',w:.035*s,life:.26});H(0,1)}
    else{const G=new THREE.Group(),R=1.5*s,Ht=4.6*s,L=T+1.05,n=FN;this.gW=this.gW||new THREE.CylinderGeometry(1,1,1,48,26,true).translate(0,.5,0);
      for(let i=0;i<3;i++){const m=new THREE.Mesh(this.gW,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{t:{value:0},a:{value:0},i:{value:i}},
        vertexShader:'uniform float t,i;varying vec2 w;varying float h,f;void main(){vec3 p=position;h=p.y;w=normalize(p.xz);float r=(.16+.84*pow(max(h,0.),1.25))*(1.-i*.27);p.xz*=r;p.x+=sin(h*4.6-t*9.)*.16*h;p.z+=cos(h*3.9-t*8.)*.16*h;vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*vec3(position.x,-.35,position.z)),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}',
        fragmentShader:n+`uniform float t,a,i;varying vec2 w;varying float h,f;void main(){float q=h*6.5+t*(15.+i*4.);vec2 r=vec2(w.x*cos(q)-w.y*sin(q),w.x*sin(q)+w.y*cos(q));float k=ns(vec3(r*1.9,h*2.2-t*1.5+i*5.))*.65+ns(vec3(r*4.6,h*5.-t*3.))*.35,e=smoothstep(.36,.58,k);vec3 c=mix(vec3(.10,.30,.27),vec3(.30,.62,.50),e);c=mix(c,vec3(.72,.92,.80),smoothstep(.60,.70,k));float o=(.10+.62*e)*smoothstep(0.,.05,h)*(1.-smoothstep(.76,1.,h+(k-.5)*.35))*(.5+.5*smoothstep(.05,.5,f));gl_FragColor=vec4(c,o*a);}`}));m.renderOrder=3+i;m.frustumCulled=false;G.add(m)}
      const A=new V(a.x,0,a.z);this.add(G,L,(u,dt)=>{const t=u*L,c=Z(),g=Math.min(1,t/T);G.position.set(A.x+(c.x-A.x)*g,0,A.z+(c.z-A.z)*g);const q=.35+.65*Math.min(1,t/(T+.12)),o=Math.min(1,(L-t)/.25);G.scale.set(R*q*(2-o),Ht*q,R*q*(2-o));for(const m of G.children){m.material.uniforms.t.value=t;m.material.uniforms.a.value=Math.min(1,t*14)*o}
        for(let i=0;i<4;i++){const y=Math.random(),r=R*q*(.2+.9*y),b=rnd(6.283);this.burst(1,{x:G.position.x+Math.cos(b)*r,y:.1+y*Ht*q*.9,z:G.position.z+Math.sin(b)*r},{c:i?'#d6ffe6':'#8fd9b0',v:.6,up:1.6,g:0,life:.4,size:.34,spread:.05,dir:{x:-Math.sin(b)*8,y:0,z:Math.cos(b)*8}})}
        if(t>=T&&!done.r){done.r=1;this.ring({x:c.x,y:0,z:c.z},{r:4*s,c:'#c8ffe0',life:.45,w:.14})}for(let i=0;i<10;i++)if(t>=T+i*.09)H(i,10)})}}
  // 空から落ちてささる剣 / 飛ぶ三日月の斬撃 (闇の騎士)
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
  // 羽: まん中に軸のある 細長い羽
  featherG(){if(this.gFe)return this.gFe;const P=[],C=[],w=t=>.17*Math.sin(Math.PI*Math.min(1,t*.96+.03))**.7*(1-t*.25),N=9,tri=(a,b,c,k)=>{P.push(...a,...b,...c);for(let i=0;i<3;i++)C.push(k,k,k)};for(const s of[1,-1])for(let i=0;i<N;i++){const a=i/N,b=(i+1)/N,wa=w(a),wb=w(b)*(i%3===1?.72:1),za=.05*Math.sin(a*3),zb=.05*Math.sin(b*3);tri([0,a,za+.03],[s*wa,a+.03,za],[s*wb,b+.03,zb],.95-.25*a);tri([0,a,za+.03],[s*wb,b+.03,zb],[0,b,zb+.03],1-.2*a)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));return this.gFe=g}
  // 舞う羽
  feathers(p,{n=12,c='#ff3a50',c2='#1a0a18',v=4,r=1,life=1.5,s=.9}={}){const g=this.featherG(),o=new THREE.Object3D(),A=Array.from({length:n},(_,i)=>{const a=rnd(6.28),k=rnd(.3,1);return{x:Math.cos(a)*r*k,z:Math.sin(a)*r*k,vx:Math.cos(a)*v*k,vz:Math.sin(a)*v*k,vy:rnd(2,5.5),a:rnd(6.28),w:rnd(-3,3),q:rnd(1.4,2.6),s:s*rnd(.6,1.2)}}),M=[c,c2].map(q=>new THREE.MeshBasicMaterial({color:q,vertexColors:true,side:2,transparent:true})),I=M.map(m=>{const x=new THREE.InstancedMesh(g,m,n);x.frustumCulled=false;x.userData.own=0;return x}),G=new THREE.Group();G.add(...I);G.position.set(p.x,p.y||0,p.z);const Z=new THREE.Matrix4().makeScale(0,0,0);
    this.add(G,life,k=>{const t=k*life,d=(1-Math.exp(-2.2*t))/2.2;A.forEach((f,i)=>{o.position.set(f.x+f.vx*d+Math.sin(t*f.q+f.a)*.35,Math.max(.06,f.vy*d*1.4-1.1*t*t),f.z+f.vz*d);o.rotation.set(1.2+Math.sin(t*f.q*1.6+f.a)*.8,f.a+t*f.w,Math.cos(t*f.q+f.a)*.7);o.scale.setScalar(f.s*Math.min(1,t*12));o.updateMatrix();I[i%2].setMatrixAt(i,o.matrix);I[1-i%2].setMatrixAt(i,Z)});for(const x of I)x.instanceMatrix.needsUpdate=true;for(const m of M)m.opacity=Math.min(1,(1-k)*3)})}
  // 羽の矢: a から b へまっすぐ飛ぶ。d 秒は a で浮いて待つ
  // 空に回る光輪(金のとげ)
  // 空を暗くする幕 (奥義の間)
  dome({c='#05030c',life=30,off=0}={}){if(off){if(this.dq.m&&!this.dq.m.e)this.dq.m.e=1e-4;return}if(this.dq.m){this.dq.m.e=1}const m=new THREE.Mesh(this.gS,new THREE.MeshBasicMaterial({color:c,side:1,transparent:true,opacity:0,depthWrite:false,fog:false}));m.scale.setScalar(95);m.renderOrder=-1;const q=this.dq.m={e:0};this.add(m,life,(k,dt)=>{q.a=Math.min(1,(q.a||0)+dt*1.6);if(q.e||k>.97)q.e=(q.e||0)+dt*1.4;m.material.opacity=.80*q.a*Math.max(0,1-(q.e||0));m.visible=m.material.opacity>.01;if(this.dq.m===q&&(q.e||0)>=1)this.dq.m=null})}
  rockG(){if(this.gRk)return this.gRk;const g=new THREE.IcosahedronGeometry(1,7),p=g.attributes.position,h=(x,y,z)=>{const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5;return s-Math.floor(s)};for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=.80+.13*Math.sin(x*4.1+y*2.3)*Math.cos(z*3.7-y*3.1)+.05*Math.sin(x*11.+z*7.)*Math.sin(y*13.-x*5.)+.13*h(Math.round(x*2.4),Math.round(y*2.4),Math.round(z*2.4));p.setXYZ(i,x*k,y*k,z*k)}const G=g.index?g.toNonIndexed():g;G.computeVertexNormals();G.setAttribute('e',new THREE.Float32BufferAttribute(new Float32Array(G.attributes.position.count*3).fill(1),3));return this.gRk=G}
  // 巨大な物が頭上で大きくなり, 落ちてくる: rock / fire / ice / orb / sword
  giant(kind,p,{r=6,c='#ff7a2a',T=2,D=.42,h0=18}={}){const G=new THREE.Group();let M=null,m;
    if(kind==='rock'){m=new THREE.Mesh(this.rockG(),this.rockM(c,.95));m.castShadow=true}
    else if(kind==='ice'){M=this.iM(1);m=new THREE.Mesh(iceGeo().shot,M);m.scale.setScalar(1.35)}
    else{m=kind==='fire'||/^#ff[5-9a-b]/i.test(c)?this.fireball(c,1):this.orbBig(c)}
    const tr=this.rayM(kind==='rock'?'#ff7a2a':c,{soft:1,W:1.3});tr.rotation.x=-Math.PI/2;tr.renderOrder=-1;tr.scale.set(1.35,1.35,.01);G.add(tr);
    m.userData.own=0;G.add(m);const X=p.x,Z=p.z,L=T+D+.12;let e=0,aa=0;const hl=new THREE.Mesh(this.gS,new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.16,blending:THREE.AdditiveBlending,depthWrite:false,side:1}));hl.scale.setScalar(1.3);if(kind!=='rock')G.add(hl);
    this.add(G,L,(k,dt)=>{const t=k*L,g=Math.min(1,t/(T*.8)),s=r*(1-(1-g)**3),u=Math.max(0,Math.min(1,(t-T)/D));aa+=(dt||0);tr.visible=u>0&&u<1;tr.scale.z=.6+u*4.5;G.scale.setScalar(Math.max(.01,s*(u>=1?1-(t-T-D)/.13:1)));G.position.set(X,(h0+r*.5)*(1-u*u)+r*.35*u*u,Z);m.rotation.set(aa*.5,aa*.8,0);if(m.material.uniforms?.t)m.material.uniforms.t.value=aa;
      if(t<T&&Math.random()<.8){const a=rnd(6.28),d=r*rnd(1.3,2.4);this.burst(2,{x:X+Math.cos(a)*d,y:h0+rnd(-r,r),z:Z+Math.sin(a)*d},{c,v:.5,up:0,g:0,life:.55,size:.8,dir:{x:-Math.cos(a)*d*2,y:0,z:-Math.sin(a)*d*2}})}
      if(u>0&&u<1)this.burst(4,{x:X,y:G.position.y+r*.6,z:Z},{c,v:4,up:6,g:0,life:.5,size:1,spread:r*.6});
      if(u>=1&&!e){e=1;this.burst(70,{x:X,y:1.2,z:Z},{c,v:15,up:9,g:-9,life:1.1,size:.9,spread:r*.4});this.flash({x:X,y:r*.4,z:Z},{r:r*1.7,c,life:.3});this.ring({x:X,y:0,z:Z},{r:r*3,c:'#ffffff',life:.6,w:.3});if(kind==='ice')this.shards({x:X,z:Z},{n:16,r:r*.8,h:r*.6,s:2.2,v:9,life:1})
        this.crackle({x:X,z:Z},{r:r*2,life:2,g:c});this.puff({x:X,y:.2,z:Z},{n:12,c,r:r*.6,size:r*.75,v:r*2.2,up:1,hot:kind==='rock'?.6:1,life:1.1});this.puff({x:X,y:.1,z:Z},{n:10,c,c2:'#a89a9c',size:r*.55,v:r*3.4,up:.4,life:1.2,flat:1,o:.8});if(kind!=='ice')this.chips({x:X,z:Z},{n:14,c,r:r*.5,v:r*2.6+3,up:10,s:r*.16,life:1.25,hot:.9})}})}
  // 大技の床いっぱいの魔法陣 + 空へのびる光の柱
  // 大爆発: 光の球 + ふくらむ輪 + 四方の光
  // ワールドエンド: ありえない大きさのメテオ。進み具合 k(0-1) は main.js が動かす
  meteor(){const G=new THREE.Group(),n=FN,U={t:{value:0},h:{value:0}},m=new THREE.Mesh(new THREE.IcosahedronGeometry(1,40),new THREE.ShaderMaterial({uniforms:U,vertexShader:n+'varying vec3 o;varying float f,H;void main(){vec3 p=position;o=p;float a=fb(p*2.1),b=fb(p*6.3+4.);H=a*.65+b*.35;float cr=smoothstep(.62,.40,fb(p*3.1+9.));p*=.86+H*.26-cr*.05;vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*position),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}',
     fragmentShader:n+'varying vec3 o;varying float f,H;uniform float t,h;void main(){float a=fb(o*7.+2.),b=fb(o*19.),w=abs(fb(o*3.4+11.)-.5),w2=abs(fb(o*8.5+5.)-.5);float L=smoothstep(.020,.0,w)+smoothstep(.010,.0,w2)*.45;vec3 l=normalize(vec3(-.5,.7,.5));float d=clamp(dot(normalize(o),l)*.5+.5+(H-.5)*1.6+(b-.5)*.5,0.,1.);vec3 c=mix(vec3(.018,.010,.018),vec3(.17,.09,.085),floor(d*4.+a)/5.);float down=smoothstep(.15,-.85,o.y+(a-.5)*.7);float fl=fb(o*4.+vec3(0.,t*1.6,0.));c=mix(c,mix(vec3(.75,.12,.02),vec3(1.5,.62,.14),smoothstep(.3,.7,fl)),down*(.45+.55*h));c+=vec3(1.5,.36,.05)*L*(.5+.8*fl);c+=vec3(2.,1.3,.6)*pow(max(down,0.),3.)*smoothstep(.45,.75,fl)*h;c+=vec3(1.4,.40,.08)*pow(clamp(1.-f,0.,1.),3.2)*(.8+h);gl_FragColor=vec4(c,1.);}'}));m.frustumCulled=false;G.add(m);
    const q=new THREE.Mesh(new THREE.CylinderGeometry(1.0,1.10,1,72,24,true).translate(0,.5,0),new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,uniforms:U,vertexShader:'varying vec3 o;varying float f;void main(){o=position;vec3 p=position;p.xz*=mix(1.02,.35,o.y);vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*vec3(position.x,.2,position.z)),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}',fragmentShader:n+'varying vec3 o;varying float f;uniform float t,h;void main(){vec2 a=normalize(o.xz);float n=fb(vec3(a*3.2,o.y*3.-t*3.4))*.6+fb(vec3(a*8.,o.y*7.-t*6.))*.4;float k=smoothstep(.38,.78,n+(1.-o.y)*.22)*(1.-smoothstep(.35,1.,o.y+n*.25))*f;gl_FragColor=vec4(mix(vec3(1.,.22,.04),vec3(1.4,.9,.45),k*k)*k*1.2,1.);}'}));q.frustumCulled=false;q.position.y=0;q.scale.set(.95,3.4,.95);G.add(q);G.userData.U=U;return G}
  // 巨大な斧が 回りながら場を横ぎる
  axe(p,{yaw=0,len=68,T=1.4,D=.42,s=3,c='#ff8a5a'}={}){const G=new THREE.Group(),A=new THREE.Group(),st=this.hm('sword',c,{D:0,s:rnd(9),hot:.25,b:new THREE.Color('#5c5a68')}),wd=st,gd=st;
    if(!this.gAx){const h=new THREE.Shape();h.moveTo(.12,-.42);h.quadraticCurveTo(.75,-.55,1.25,-1.18);h.quadraticCurveTo(1.72,0,1.25,1.18);h.quadraticCurveTo(.75,.55,.12,.42);this.gAx=new THREE.ExtrudeGeometry(h,{depth:.10,bevelEnabled:true,bevelSize:.07,bevelThickness:.08,bevelSegments:1,curveSegments:10}).translate(0,1.55,-.05);this.gAh=new THREE.CylinderGeometry(.085,.10,4.3,8);this.gAb=new THREE.CylinderGeometry(.2,.2,.95,8).translate(0,1.55,0);[[this.gAx,0],[this.gAh,2],[this.gAb,1]].forEach(([g,m])=>{const p=g.attributes.position,N=p.count,X=new Float32Array(N);if(!m)for(let i=0;i<N;i++)X[i]=Math.max(0,Math.min(1,(p.getX(i)-.75)/.62))**3*.93;g.setAttribute('mt',new THREE.Float32BufferAttribute(new Float32Array(N).fill(m),1));g.setAttribute('ex',new THREE.Float32BufferAttribute(X,1))})}
    const add=(g,m,f)=>{const o=new THREE.Mesh(g,m);o.userData.own=0;o.castShadow=true;f&&f(o);A.add(o)};add(this.gAx,st);add(this.gAx,st,o=>o.rotation.y=Math.PI);add(this.gAh,wd);add(this.gAb,gd);A.rotation.x=Math.PI/2;G.add(A);G.scale.setScalar(s);const L=T+D+.05;
    this.add(G,L,k=>{const t=k*L,u=Math.max(0,Math.min(1,(t-T)/D)),d=u*len;G.visible=t>T;G.position.set(p.x+Math.sin(yaw)*d,1.5,p.z+Math.cos(yaw)*d);G.rotation.y=-t*21;if(G.visible){this.burst(6,G.position,{c,v:7,up:2,g:-4,life:.5,size:.6,spread:2.5});if(k>(G.q||0)){G.q=k+.02;this.slash(G.position.clone(),-t*21,{r:3.1*s*.8,c,life:.22,ang:2.4,w:.4});this.puff({x:G.position.x,y:.1,z:G.position.z},{n:2,c,c2:'#a89a94',size:s*.7,v:3,flat:1,life:.7,o:.7})}}})}
  // 巨大な骨の手: 頭上にあらわれ, たたきつける
  hand(p,{T=1.4,D=.3,s=3.6,yaw=0,c='#a050ff',flip=false,k0='#a8987c',c2='#a89c94'}={}){const G=new THREE.Group(),bm=this.hm('rock',c,{uO:1,uG:99,hot:.75,b:new THREE.Color(k0)});if(!this.gBo){const P=[[0,-.5],[.12,-.5],[.17,-.42],[.10,-.28],[.075,0],[.10,.28],[.17,.42],[.12,.5],[0,.5]].map(q=>new THREE.Vector2(...q));this.gBo=new THREE.LatheGeometry(P,14);this.gBo.setAttribute('e',new THREE.Float32BufferAttribute(new Float32Array(this.gBo.attributes.position.count*3).fill(1),3))}
    const bone=(a,b,w)=>{const o=new THREE.Mesh(this.gBo,bm),A=new V(...a),B=new V(...b),d=B.clone().sub(A),l=d.length();o.userData.own=0;o.castShadow=true;o.position.copy(A).addScaledVector(d,.5);o.quaternion.setFromUnitVectors(new V(0,1,0),d.normalize());o.scale.set(w,l*1.04,w);G.add(o)};
    const f=[[-.62,1.0,.95],[-.22,1.18,1.12],[.18,1.14,1.05],[.56,.98,.85]];for(const [x,l,q] of f){bone([x*.42,0,-.55],[x*.95,.10,.30],1.25);let P=[x*.95,.10,.30];for(const [z,y] of [[.52*l,.20],[.42*l,-.16],[.34*l,-.34]]){const N=[P[0]+x*.13,P[1]+y,P[2]+z*q];bone(P,N,.95);P=N}}bone([-.2,-.02,-.5],[-1.0,.02,-.05],1.2);bone([-1.0,.02,-.05],[-1.35,0,.42],1.05);bone([-1.35,0,.42],[-1.32,-.18,.85],.85);bone([-.16,0,-.55],[-.2,.5,-2.6],1.9);bone([.16,0,-.55],[.18,.5,-2.6],1.6);
    G.scale.set(flip?-s*1.35:s*1.35,s*1.35,s*1.35);const X=p.x,Z=p.z,L=T+D+.55;G.rotation.y=yaw+Math.PI;let e=0;this.add(G,L,k=>{const t=k*L,g=Math.min(1,t/.5),u=Math.max(0,Math.min(1,(t-T)/D)),o=Math.max(0,(t-T-D)/.55);G.position.set(X,(8.2+Math.sin(t*5)*.35+(1-g)*8+(t>T-.35?2.5*Math.min(1,(t-T+.35)/.3):0))*(1-u*u)+.8-o*o*7,Z);G.rotation.x=-.42*(1-u);
      if(u<1&&Math.random()<.7)this.burst(2,{x:X+rnd(-3,3),y:G.position.y,z:Z+rnd(-3,3)},{c,v:1.2,up:-1,g:0,life:.7,size:.8});if(u>=1&&!e){e=1;this.burst(50,{x:X,y:.6,z:Z},{c,v:13,up:6,life:.9,size:.6,spread:3});this.crackle({x:X,z:Z},{r:9,life:2.2,g:c});this.puff({x:X,y:.2,z:Z},{n:14,c,c2,r:2,size:2.6,v:12,up:.6,life:1.2,flat:1});this.chips({x:X,z:Z},{n:16,c,r:2.5,v:11,up:10,s:.45,life:1.2});this.ring({x:X,y:0,z:Z},{r:15,c,life:.6,w:.3})}})}
  // 地面の予兆
  tele(){const m=new THREE.Mesh(this.gR,this.mat(`varying vec3 Q;uniform vec3 Z[4];uniform float S,k,r0,A,L,W,H,r1;
    void main(){vec2 p=P.xz;float a=0.,e=0.,f=0.;float d=length(p);
     if(S<.5){a=step(d,1.);e=smoothstep(.93,.985,d)*a;f=step(d,k)*a;}
     else if(S<1.5){float g=abs(atan(p.x,p.y));float A1=max(A,1.55),c0=step(d,1.)*step(g,A),c1=step(d,r1)*step(g,A1);a=max(c0,c1);float e0=max(smoothstep(.95,.985,d),smoothstep(A-.045/max(d,.1),A,g)*step(r1,d)),e1=max(smoothstep(r1-.05,r1-.015,d)*step(A,g),smoothstep(A1-.045/max(d,.05),A1,g));e=max(c0*e0,c1*e1);f=a*step(d,max(k,r1*min(1.,k*1.6)));}
     else if(S<2.5){float z=p.y*.5+.5;float x=abs(p.x);a=1.;e=max(smoothstep(1.-.12/W,1.,x),max(smoothstep(1.-.12/L,1.,z),1.-smoothstep(0.,.12/L,z)));f=step(z,k);float ch=fract(z*L*.5-k*3.);f+=step(ch,.25)*.35;}
     else{a=step(d,1.)*step(r0,d);e=a*max(smoothstep(.95,.985,d),1.-smoothstep(r0,r0+.03,d));f=a*step(d,r0+(1.-r0)*k);}
     float an=atan(p.y,p.x)*.31831,tk=0.;if(S<.5||S>2.5){float n1=floor(max(8.,W*0.+24.)),f1=abs(fract(an*n1+k*.8)-.5);tk=max(smoothstep(.30,.24,f1)*smoothstep(.875,.885,d)*smoothstep(.918,.908,d),smoothstep(.010,.004,abs(d-.862))*.8)*a;}else if(S>1.5){float x2=abs(p.x);tk=smoothstep(.016,.006,abs(x2-(1.-.26/W)))*.8;}
     float hx=.5+.5*sin((Q.x+Q.z)*4.2),hy=.5+.5*sin((Q.x-Q.z)*4.2);float pt=smoothstep(.90,1.,max(hx,hy))*.10*a;float fr=S<.5?exp(-abs(d-k)*46.)*a:S<1.5?exp(-abs(d-k)*46.)*a:S<2.5?exp(-abs(p.y*.5+.5-k)*L*4.)*a:exp(-abs(d-(r0+(1.-r0)*k))*60.)*a;float o=a*(.12+f*.25)+pt+e*.92+tk*.75+fr*.55;o=min(o,.95)*(.78+.22*H);vec3 q=mix(c,vec3(1.),H*.75);if(length(Q.xz)>21.9)discard;for(int i=0;i<4;i++)if(Z[i].z>0.){float g=distance(Q.xz,Z[i].xy)/Z[i].z;if(g<1.){o=.16+.75*smoothstep(.86,.97,g);q=vec3(.45,1.,.72);}}gl_FragColor=vec4(q*(1.+H),o);}`,
     {S:{value:0},k:{value:0},r0:{value:0},A:{value:1},L:{value:1},W:{value:1},H:{value:0},r1:{value:0},Z:{value:[0,1,2,3].map(()=>new V())}},{blend:THREE.NormalBlending}));m.material.vertexShader='varying vec2 u;varying vec3 P,Q;void main(){u=uv;P=position;vec4 w=modelMatrix*vec4(position,1.);Q=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';m.renderOrder=2;m.position.y=.05;return m}
  update(dt){this.clk.value=(this.clk.value+dt)%600;
    for(let i=0;i<this.N;i++){const L=this.pl[i*4];if(L<=0){this.pz[i*2]=0;continue}
      const n=L-dt;this.pl[i*4]=n;const d=1-1.6*dt;this.pv[i*3]*=d;this.pv[i*3+2]*=d;this.pv[i*3+1]=this.pv[i*3+1]*d+this.pl[i*4+3]*dt;
      for(let k=0;k<3;k++)this.pp[i*3+k]+=this.pv[i*3+k]*dt;
      if(this.pp[i*3+1]<.03&&this.pl[i*4+3]<0){this.pp[i*3+1]=.03;this.pv[i*3+1]*=-.35}
      const k=Math.max(0,n/this.pl[i*4+1]);this.pz[i*2]=this.pl[i*4+2]*(.4+.6*k);this.pz[i*2+1]=k}
    for(const n of ['iP','iV','iC','iS'])this.pts.geometry.attributes[n].needsUpdate=true;
    for(let i=this.items.length-1;i>=0;i--){const q=this.items[i];q.t+=dt;if(q.t>=q.life){this.kill(q);this.items.splice(i,1)}else q.f&&q.f(q.t/q.life,dt,q)}
  }
}
// 剣の軌跡
export class Trail{
  constructor(scene,c='#ffd98a'){this.n=72;this.p=[];const g=new THREE.BufferGeometry();this.a=new Float32Array(this.n*2*3);this.o=new Float32Array(this.n*2);g.setAttribute('position',new THREE.BufferAttribute(this.a,3));g.setAttribute('o',new THREE.BufferAttribute(this.o,1));
    const ix=[];for(let i=0;i<this.n-1;i++)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);g.setIndex(ix);
    const w=new Float32Array(this.n*4);for(let i=0;i<this.n;i++){w[i*4+1]=w[i*4+3]=i/this.n;w[i*4+2]=1}g.setAttribute('w',new THREE.BufferAttribute(w,2));
    // 刃先は白くするどく, 内側は はけで引いたような細いすじ
    this.m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{c:{value:new THREE.Color(c)},N:{value:noiseTex()}},vertexShader:'attribute float o;attribute vec2 w;varying float a;varying vec2 v;void main(){a=o;v=w;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D N;varying float a;varying vec2 v;uniform vec3 c;void main(){vec4 n=texture2D(N,vec2(v.x*.85+.1,v.y*.55)),m=texture2D(N,vec2(v.x*2.3,v.y*.9));float d=clamp(v.x,0.,1.),st=smoothstep(.30,.72,n.r*.6+m.a*.4),fi=n.g*d,ed=smoothstep(.93,.975,d),k=pow(d,1.7)*smoothstep((1.-a)*.9-.15,(1.-a)*.9+.15,n.r*.6+d*.6);float al=clamp(max(k*(.30+.55*st),max(fi*.8,ed)),0.,1.)*a;vec3 q=mix(mix(c*c,c,.35+.65*st),mix(c,vec3(1.),.6),clamp(fi*1.3+pow(d,6.)*.5,0.,1.));q=mix(q,vec3(1.),ed);gl_FragColor=vec4(q*al+c*c*k*a*.15,al*.92);}'}));this.m.frustumCulled=false;scene.add(this.m)}
  // 刃の通り道を細かく記録し, 時間で薄くする
  push(on,A,B,dt){for(const q of this.p)q[7]+=dt;const z=this.p[0];if(on)on=z?Math.min(1,Math.max(0,(Math.hypot(B.x-z[3],B.y-z[4],B.z-z[5])/Math.max(dt,1e-4)-5)/14)):0; // 速く動く間だけ光る
    if(z&&z[6]>0)on=z[6]+(on-z[6])*Math.min(1,dt*110);
    this.p.unshift([A.x,A.y,A.z,B.x,B.y,B.z,+on||0,0]);while(this.p.length>this.n)this.p.pop()}
  update(on,A,B,dt=1/60){if(A)this.push(on,A,B,dt);const L=this.p.length-1;let z=0;
    for(let i=0;i<this.n;i++){const q=this.p[Math.min(i,L)];for(let e=0;e<6;e++)this.a[i*6+e]=q[e];const f=i>L?0:Math.max(0,1-q[7]/.15)**1.5*q[6];this.o[i*2]=this.o[i*2+1]=Math.min(1,f);if(f>.002)z=1}
    this.m.visible=!!z;
    this.m.geometry.attributes.position.needsUpdate=this.m.geometry.attributes.o.needsUpdate=true}
}
export {rnd,V};
thunder(FX);hikari(FX);
