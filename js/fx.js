// エフェクト: 粒子・斬撃・衝撃波・予兆表示など
import * as THREE from 'three';
const V=THREE.Vector3,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
const FN=`float hh(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5);}float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb(vec3 p){return ns(p)*.55+ns(p*2.1+3.)*.3+ns(p*4.3+7.)*.15;}
`;
export class FX{
  constructor(scene){this.s=scene;this.items=[];this.N=1400;this.i=0;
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
  kill(i){this.s.remove(i.m);i.m.traverse?.(o=>{if(o.isMesh){o.material.dispose();if(o.isInstancedMesh)o.dispose();if(o.userData.own)o.geometry.dispose()}})}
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
  ice(r){const G=new THREE.Group(),mt=new THREE.MeshToonMaterial({color:'#a9e6ff',emissive:'#3f9fe0',emissiveIntensity:.5}),mw=new THREE.MeshToonMaterial({color:'#eafaff',emissive:'#9fdcff',emissiveIntensity:.5});this.gI=this.gI||new THREE.IcosahedronGeometry(1,0);this.gJ=this.gJ||new THREE.OctahedronGeometry(1,0);
    const b=new THREE.Mesh(this.gI,mt);b.scale.set(r,r*.85,r*1.25);G.add(b);for(let i=0;i<7;i++){const s=new THREE.Mesh(this.gJ,i%2?mt:mw),d=new V(rnd(-1,1),rnd(-1,1),rnd(-1.2,.8)).normalize();s.position.copy(d).multiplyScalar(r*.75);s.quaternion.setFromUnitVectors(new V(0,1,0),d);s.scale.set(r*.26,r*rnd(.6,1),r*.26);G.add(s)}return G}
  // エルフィンの通常攻撃: 0 火球 / 1 氷塊 / 2 雷撃 / 3 竜巻。a:杖の先 z:当たる所 / at:動く相手の場所 hit(i,n):当たった時(自分の画面だけ)
  spell(k,a,z,{T=.2,s=1,at=null,hit=null}={}){a=a.clone();const Z=()=>at?at():z,done={};const H=(i,n)=>{if(!done[i]){done[i]=1;hit&&hit(i,n)}};
    if(k===0){const G=new THREE.Group(),B=[1,.7,.45].map(q=>{const m=this.fireball();m.userData.q=q;m.frustumCulled=false;G.add(m);return m});let e=0;
      this.add(G,T+.15,(u,dt)=>{const t=u*(T+.15),c=Z();if(e)return;B.forEach((m,i)=>{const g=Math.max(0,Math.min(1,(t-i*.022)/T));m.position.lerpVectors(a,c,g);m.scale.setScalar(.5*s*m.userData.q*Math.min(1,.4+t*12));m.material.uniforms.t.value=t+i*3});this.burst(3,B[0].position,{c:Math.random()<.5?'#ffb050':'#ff6a2a',v:2.2,up:.8,g:1,life:.4,size:.4*s});
        if(t>=T){e=1;G.visible=false;this.burst(34,c,{c:'#ff8a3a',v:9*s,up:2.5,g:-3,life:.6,size:.55*s});this.burst(12,c,{c:'#ffe08a',v:5*s,up:2,g:0,life:.4,size:.6*s});this.flash(c,{r:2*s,c:'#ffa050',life:.2});for(let i=0;i<4;i++){const m=this.fireball(),d=new V(rnd(-1,1),rnd(-.3,1),rnd(-1,1)).normalize(),L=rnd(.28,.42);this.add(m,L,q=>{m.position.copy(c).addScaledVector(d,.3+q*1.5*s);m.scale.setScalar(Math.max(.01,(.7-.7*q*q)*s));m.material.uniforms.t.value=q*L+i})}H(0,1)}})}
    else if(k===1){const G=this.ice(.42*s);let e=0;G.position.copy(a);this.add(G,T+.15,u=>{const t=u*(T+.15),g=Math.min(1,t/T),c=Z();if(e)return;G.position.lerpVectors(a,c,g);G.position.y+=Math.sin(g*Math.PI)*.35;G.lookAt(c);G.rotateZ(t*9);G.scale.setScalar(Math.min(1,.3+t*11));this.burst(3,G.position,{c:'#cdf3ff',v:1.4,up:.2,g:-2,life:.45,size:.34*s});
        if(t>=T){e=1;G.visible=false;this.burst(30,c,{c:'#d2f4ff',v:9*s,up:3,g:-9,life:.6,size:.42*s});this.flash(c,{r:1.7*s,c:'#8fe0ff',life:.16});for(let i=0;i<9;i++){const m=new THREE.Mesh(this.gJ,new THREE.MeshToonMaterial({color:i%2?'#a9e6ff':'#eafaff',emissive:'#5fb8ee',emissiveIntensity:.5})),v=new V(rnd(-1,1),rnd(.1,1.2),rnd(-1,1)).multiplyScalar(6*s),w=rnd(6,16);this.add(m,.55,(q)=>{const r=q*.55;m.position.copy(c).addScaledVector(v,r);m.position.y=Math.max(.08,m.position.y-9*r*r);m.rotation.set(r*w,r*w*.7,i);const S=(1-q*q)*s;m.scale.set(.11*S+.001,.34*S+.001,.11*S+.001)})}H(0,1)}})}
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
  icicle(p,{c='#8fdcff',T=.3,s=1,life=.8,d=0}={}){const g=this.gIc||(this.gIc=(()=>{const g=new THREE.CylinderGeometry(.34,.0,3.2,5,1).toNonIndexed();g.translate(0,1.6,0);const h=new THREE.ConeGeometry(.34,.6,5).toNonIndexed();h.translate(0,3.5,0);const P=[...g.attributes.position.array,...h.attributes.position.array],q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(P,3));q.computeVertexNormals();return q})()),G=new THREE.Group(),m=new THREE.Mesh(g,new THREE.MeshToonMaterial({color:'#cdf2ff',emissive:c,emissiveIntensity:.35,transparent:true})),h=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:'#2f7fe0',transparent:true,side:1}));h.scale.set(1.16,1.02,1.16);h.position.y=-.03;m.renderOrder=1;m.userData.own=0;G.add(m,h);const kI=new THREE.InstancedMesh(g,m.material,3),k=new THREE.Object3D();kI.userData.own=0;kI.frustumCulled=false;G.add(kI);for(let i=0;i<3;i++){const a=i*2.1+rnd(1);k.scale.setScalar(rnd(.4,.62));k.position.set(Math.cos(a)*.42,.9,Math.sin(a)*.42);k.updateMatrix();kI.setMatrixAt(i,k.matrix)}const x=p.x+0,z=p.z+0,ry=rnd(6);let e=0;G.rotation.set(rnd(-.1,.1),ry,rnd(-.1,.1));G.visible=false;this.add(G,d+T+life,k=>{const t=k*(d+T+life)-d;if(t<0)return;G.visible=true;const u=Math.min(1,t/T);G.position.set(x,13*(1-u*u)-.5*s,z);G.scale.setScalar(s*(.6+.4*Math.min(1,t*6)));const o=Math.min(1,(T+life-t)/.3);m.material.opacity=o;h.material.opacity=o;if(u>=1&&!e){e=1;this.burst(14,{x,y:.3,z},{c:'#dff6ff',v:7,up:5,g:-10,life:.5,size:.42});this.flash({x,y:.4,z},{r:1.2*s,c,life:.14})}})}
  // 氷のとげ: 面の立った結晶が床から生える
  iceG(){if(this.gIs)return this.gIs;const P=[],q=(...v)=>v.forEach(p=>P.push(...p)),n=5,C=[],T=[.12,1,.05];for(const[y,r]of[[0,.8],[.62,1]])C.push(Array.from({length:n},(_,i)=>{const a=i/n*6.283+(y?.3:0),k=r*(i%2?.8:1.05);return[Math.cos(a)*k,y+(y&&i%2?.08:0),Math.sin(a)*k]}));for(let i=0;i<n;i++){const k=(i+1)%n;q(C[0][i],C[1][i],C[0][k],C[0][k],C[1][i],C[1][k]);q(C[1][i],T,C[1][k])}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();return this.gIs=g}
  iceSpikes(p,{n=8,r=2,h=2.6,life=.9}={}){const G=new THREE.Group(),g=this.iceG(),mt=[['#dff5ff','#2f86e8',.30],['#8fd2ff','#1f62d8',.36],['#f4fcff','#58b4ff',.32]].map(([c,e,k])=>new THREE.MeshToonMaterial({color:c,emissive:e,emissiveIntensity:k,side:2})),mh=new THREE.MeshBasicMaterial({color:'#1d56b8',side:1});
    const I=mt.map((t,k)=>new THREE.InstancedMesh(g,t,Math.ceil((n-k)/3))),O=new THREE.InstancedMesh(g,mh,n),m=new THREE.Object3D(),o=new THREE.Object3D(),B=new THREE.Object3D();B.add(m,o);for(const q of [...I,O]){q.userData.own=0;q.frustumCulled=false;G.add(q)}
    for(let i=0;i<n;i++){const a=i/n*6.283*1.62+rnd(.5),q=Math.sqrt((i+.4)/n)*r*.82,s=(1.15-.55*q/r)*rnd(.75,1.15),w=.30*s+.06;m.scale.set(w,h*s,w);o.scale.set(w*1.16,h*s*1.02,w*1.16);B.position.set(Math.cos(a)*q,-.05,Math.sin(a)*q);B.rotation.set(Math.sin(a)*.62*q/r,rnd(6),-Math.cos(a)*.62*q/r);B.updateMatrixWorld(true);I[i%3].setMatrixAt(Math.floor(i/3),m.matrixWorld);O.setMatrixAt(i,o.matrixWorld)}
    G.position.set(p.x,0,p.z);this.add(G,life,k=>{const t=k*life,q=t<.09?t/.09:t<.16?1.12-(t-.09)/.07*.12:k>.72?1-(k-.72)/.28:1;G.scale.set(1,Math.max(.01,q),1)});this.burst(5,{x:p.x,y:.4,z:p.z},{c:'#e4f6ff',v:4,up:3,g:-6,life:.5,size:.34})}
  // 氷晶の光弾: とがった結晶が3つ交わった形
  iceShot(){const G=new THREE.Group(),g=this.gJf||(this.gJf=new THREE.OctahedronGeometry(1,0)),mt=[['#e8f8ff','#3f9cf0',.34],['#9ad8ff','#2468dc',.40]].map(([c,e,k])=>new THREE.MeshToonMaterial({color:c,emissive:e,emissiveIntensity:k})),mh=new THREE.MeshBasicMaterial({color:'#1a50b4',side:1});for(const[x,y,z,rz,k]of[[.42,.42,1.9,0,0],[1.15,.26,.5,0,1],[1.15,.26,.5,1.5708,1]]){const m=new THREE.Mesh(g,mt[k]),h=new THREE.Mesh(g,mh);m.scale.set(x,y,z);h.scale.set(x+.09,y+.09,z+.14);m.rotation.z=h.rotation.z=rz;m.userData.own=h.userData.own=0;G.add(m,h)}return G}
  // 吹雪: 前へ吹きつける白い風と, 雪のつぶ
  snow(p,yaw,{n=16,c='#ffffff',spd=17,w=.55,len=11,life=.6}={}){this.gN=this.gN||new THREE.CylinderGeometry(1,.07,1,40,40,true).rotateX(Math.PI/2).translate(0,0,.5);
    const m=new THREE.Mesh(this.gN,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{t:{value:rnd(9)},a:{value:0}},vertexShader:'varying vec3 o;varying float z;uniform float t;void main(){vec3 p=position;z=p.z;o=p;float an=atan(p.y,p.x);p.xy*=1.+.16*sin(an*5.+z*9.-t*14.);vec4 v=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;}',
      fragmentShader:FN+'varying vec3 o;varying float z;uniform float t,a;void main(){float an=atan(o.y,o.x);vec3 q=vec3(cos(an+z*2.6)*2.2,sin(an+z*2.6)*2.2,z*3.2-t*7.);float k=fb(q*1.3)*.65+fb(q*3.1+3.)*.35,s=smoothstep(.40,.66,k)*smoothstep(.0,.16,z)*(1.-smoothstep(.62,1.,z));vec3 c=mix(vec3(.34,.62,.98),vec3(1.),smoothstep(.48,.72,k));gl_FragColor=vec4(c,s*a);}'}));
    m.userData.own=1;m.position.set(p.x,p.y,p.z);m.rotation.y=yaw;const R=Math.tan(w)*len;this.add(m,life,k=>{m.material.uniforms.t.value+=.016;m.material.uniforms.a.value=Math.min(1,k*7)*(1-k*k)*.95;const e=Math.min(1,.35+k*3);m.scale.set(R*.95*e,R*.34*e,len*e)});
    for(let i=0;i<n;i++){const a=yaw+rnd(-w,w),v=spd*rnd(.6,1.1);this.burst(1,{x:p.x+rnd(-.6,.6),y:p.y+rnd(-.8,.8),z:p.z+rnd(-.6,.6)},{c:i%2?c:'#6fbcff',v:.6,up:0,g:-.6,life:rnd(.5,.9),size:rnd(.4,.8),dir:{x:Math.sin(a)*v,y:rnd(-1.6,.6),z:Math.cos(a)*v}})}}
  crescent(p,yaw,{c='#ff2a48',spd=22,len=16,s=1}={}){const g=this.gCr||(this.gCr=new THREE.RingGeometry(.62,1,40,1,-1.25,2.5).rotateZ(Math.PI/2).rotateX(Math.PI/2)),m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,uniforms:{c:{value:new THREE.Color(c)},a:{value:1}},vertexShader:'varying vec3 o;void main(){o=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 c;uniform float a;varying vec3 o;void main(){float r=length(o.xz),h=abs(atan(o.x,o.z))/1.25,k=smoothstep(.62+.36*h*h,1.,r)*(1.-smoothstep(.75,1.,h));gl_FragColor=vec4(mix(c,vec3(1.),smoothstep(.9,1.,r)*.7)*k*1.5*a,k*a);}'}));m.userData.own=0;m.frustumCulled=false;const x=p.x,z=p.z,y=p.y,L=len/spd;m.rotation.y=yaw;this.add(m,L,k=>{const d=k*len;m.position.set(x+Math.sin(yaw)*d,y,z+Math.cos(yaw)*d);m.scale.set(2.2*s*(.7+.5*k),1,2.2*s*(.7+.5*k));m.material.uniforms.a.value=Math.min(1,(1-k)*4);this.burst(2,{x:m.position.x+rnd(-1.5,1.5)*s,y:.15,z:m.position.z+rnd(-1.5,1.5)*s},{c,v:2,up:3,g:-4,life:.4,size:.34})})}
  // 地面の予兆
  tele(){const m=new THREE.Mesh(this.gR,this.mat(`uniform float S,k,r0,A,L,W,H,r1;
    void main(){vec2 p=P.xz;float a=0.,e=0.,f=0.;float d=length(p);
     if(S<.5){a=step(d,1.);e=smoothstep(.93,.985,d)*a;f=step(d,k)*a;}
     else if(S<1.5){float g=abs(atan(p.x,p.y));float A1=max(A,1.55),c0=step(d,1.)*step(g,A),c1=step(d,r1)*step(g,A1);a=max(c0,c1);float e0=max(smoothstep(.95,.985,d),smoothstep(A-.045/max(d,.1),A,g)*step(r1,d)),e1=max(smoothstep(r1-.05,r1-.015,d)*step(A,g),smoothstep(A1-.045/max(d,.05),A1,g));e=max(c0*e0,c1*e1);f=a*step(d,max(k,r1*min(1.,k*1.6)));}
     else if(S<2.5){float z=p.y*.5+.5;float x=abs(p.x);a=1.;e=max(smoothstep(1.-.12/W,1.,x),max(smoothstep(1.-.12/L,1.,z),1.-smoothstep(0.,.12/L,z)));f=step(z,k);float ch=fract(z*L*.5-k*3.);f+=step(ch,.25)*.35;}
     else{a=step(d,1.)*step(r0,d);e=a*max(smoothstep(.95,.985,d),1.-smoothstep(r0,r0+.03,d));f=a*step(d,r0+(1.-r0)*k);}
     float o=a*(.13+f*.26)+e*.9;o*=.75+.25*H;vec3 q=mix(c,vec3(1.),H*.75);gl_FragColor=vec4(q*(1.+H),o);}`,
     {S:{value:0},k:{value:0},r0:{value:0},A:{value:1},L:{value:1},W:{value:1},H:{value:0},r1:{value:0}},{blend:THREE.NormalBlending}));m.renderOrder=2;m.position.y=.05;return m}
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
