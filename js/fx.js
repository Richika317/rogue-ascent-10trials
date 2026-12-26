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
  kill(i){this.s.remove(i.m);i.m.traverse?.(o=>{if(o.isMesh){o.material.dispose();if(o.userData.own)o.geometry.dispose()}})}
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
  spikes(p,{n=7,r=2,h=2.4,c='#8fe3ff',life=.9}={}){
    const G=new THREE.Group(),mt=new THREE.MeshToonMaterial({color:c,emissive:c,emissiveIntensity:.35});
    for(let i=0;i<n;i++){const m=new THREE.Mesh(this.gK,mt),a=rnd(6.28),q=Math.sqrt(Math.random())*r*.85;m.position.set(Math.cos(a)*q,0,Math.sin(a)*q);m.rotation.set(Math.sin(a)*.5*q/r,0,-Math.cos(a)*.5*q/r);const s=rnd(.6,1.1);m.scale.set(.32*s,h*s,.32*s);G.add(m)}
    G.position.set(p.x,0,p.z);this.add(G,life,k=>{const q=k<.12?k/.12:k>.7?1-(k-.7)/.3:1;G.scale.set(1,Math.max(.01,q),1)})}
  bolt(p,{c='#ffe96a',h=16,life=.28}={}){
    const n=12,vs=[];let x=0,z=0;const P=[];for(let i=0;i<=n;i++){P.push([x,h*(1-i/n),z]);x=(i==n-1)?0:rnd(-.9,.9);z=(i==n-1)?0:rnd(-.9,.9)}
    for(const [ax,az] of [[1,0],[0,1]])for(let i=0;i<n;i++){const a=P[i],b=P[i+1],w=.14;vs.push(a[0]-ax*w,a[1],a[2]-az*w,a[0]+ax*w,a[1],a[2]+az*w,b[0]+ax*w,b[1],b[2]+az*w,a[0]-ax*w,a[1],a[2]-az*w,b[0]+ax*w,b[1],b[2]+az*w,b[0]-ax*w,b[1],b[2]-az*w)}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(vs,3));const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(2.5),side:2,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.userData.own=1;m.position.set(p.x,0,p.z);
    this.add(m,life,k=>{m.material.opacity=(1-k)*(Math.random()<.25?.3:1)})}
  flash(p,{r=2,c='#fff',life=.18}={}){const m=new THREE.Mesh(this.gS,new THREE.MeshBasicMaterial({color:c,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.position.copy(p);this.add(m,life,k=>{m.scale.setScalar(r*(.4+k*.6));m.material.opacity=(1-k)*.55})}
  line(a,b,{c='#fff',w=.2,life=.35}={}){const m=new THREE.Mesh(this.gB,new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(1.6),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.position.copy(a);m.lookAt(b);const L=a.distanceTo(b);this.add(m,life,k=>{const q=w*(1-k);m.scale.set(q,q,L);m.material.opacity=1-k})}
  // 炎の玉: ゆらぐ炎の面と, 白く熱い芯
  fireball(c='#ff7a2a'){const n=FN,m=new THREE.Mesh(this.gF||(this.gF=new THREE.IcosahedronGeometry(1,5)),new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0},c:{value:new THREE.Color(c)}},
    vertexShader:n+`uniform float t;varying float f,h;varying vec3 o;void main(){vec3 p=position;o=p;float k=fb(p*1.7+vec3(0.,-t*2.4,0.));h=k;p*=.82+k*.42;p.y+=max(p.y,0.)*k*.35;vec4 v=modelViewMatrix*vec4(p,1.);f=abs(dot(normalize(normalMatrix*position),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}`,
    fragmentShader:n+`uniform vec3 c;uniform float t;varying float f,h;varying vec3 o;void main(){float s=fb(o*2.6+vec3(0.,-t*3.2,t)),k=f*.55+s*.75;vec3 q=mix(c*vec3(.55,.18,.12),c*vec3(1.,.8,.7),smoothstep(.30,.50,k));vec3 w1=c.b>.6?mix(c,vec3(1.),.35)*1.1:vec3(1.1,.62,.16),w2=c.b>.6?mix(c,vec3(1.),.75)*1.2:vec3(1.25,1.08,.62);q=mix(q,w1,smoothstep(.55,.74,k));q=mix(q,w2,smoothstep(.80,.98,k));gl_FragColor=vec4(q,smoothstep(.06,.30,f+h*.2));}`}));return m}
  // 炎の息: 口から広がってうねる炎の帯。at()=[口の場所, 向き先の場所]
  flame(at,{r=2.6,life=1.6}={}){const G=new THREE.Group(),n=FN;this.gN=this.gN||new THREE.CylinderGeometry(1,.07,1,40,40,true).rotateX(Math.PI/2).translate(0,0,.5);
    for(let i=0;i<3;i++){const m=new THREE.Mesh(this.gN,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{t:{value:0},a:{value:0},l:{value:0},i:{value:i}},
      vertexShader:n+`uniform float t,l,i;varying vec3 q;varying float z,f;void main(){vec3 p=position;z=p.z;q=vec3(p.xy*(1.6+i*.5),p.z*4.2-t*5.5+i*7.);float k=fb(q);p.xy*=(1.-i*.26)*(.55+.9*k)*(.45+.55*sqrt(z));p.x+=sin(z*5.-t*9.)*.10*z;p.y+=sin(z*4.-t*7.+2.)*.08*z+z*z*.10;p.z*=l;vec4 v=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;f=abs(dot(normalize(normalMatrix*vec3(position.xy,.0001)),normalize(-v.xyz)));}`,
      fragmentShader:n+`uniform float a,i;varying vec3 q;varying float z,f;void main(){float k=fb(q*1.5),e=k+(1.-z)*.42+i*.10-.30;vec3 c=mix(vec3(.72,.10,.05),vec3(1.05,.36,.08),smoothstep(.22,.42,e));c=mix(c,vec3(1.35,.86,.28),smoothstep(.42,.62,e));c=mix(c,vec3(1.5,1.38,1.0),smoothstep(.64,.86,e));float o=smoothstep(.12,.36,e+f*.12)*smoothstep(0.,.45,f)*(1.-smoothstep(.72,1.,z+.25*(.5-k)));gl_FragColor=vec4(c,o*a*.92);}`}));m.renderOrder=3+i;m.frustumCulled=false;G.add(m)}
    this.add(G,life,(k,dt)=>{const[A,B]=at(),L=A.distanceTo(B),T=k*life,on=Math.min(1,T/.16),off=Math.min(1,(1-k)*life/.3);G.position.copy(A);G.lookAt(B);G.scale.set(r,r,L);for(const m of G.children){const u=m.material.uniforms;u.t.value=T;u.a.value=off;u.l.value=on}
      if(dt){const d=B.clone().sub(A).normalize();for(let i=0;i<2;i++){const q=rnd(.15,.95),p=A.clone().lerp(B,q);this.burst(1,p,{c:q<.5?'#ffd070':'#ff7a30',v:1.5+q*3,up:1.5,g:1.5,life:.55,size:.5,spread:.2+q*r*.5,dir:d.clone().multiplyScalar(6)})}}})}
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
