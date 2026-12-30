// 本物らしい氷: 半透明の材質・自然な結晶の形・霜・くだけるかけら
import * as THREE from 'three';
export const NS=`float hh(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5);}float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
const VS=`attribute vec3 e;varying vec3 vE,vP,vN,vV;varying float vS,vY;uniform float uG;
void main(){mat4 I=mat4(1.);
#ifdef USE_INSTANCING
I=instanceMatrix;
#endif
vec3 s2=vec3(dot(I[0].xyz,I[0].xyz),dot(I[1].xyz,I[1].xyz),dot(I[2].xyz,I[2].xyz));vS=fract(I[3].x*7.31+I[3].z*3.17)*9.;
float g=clamp((uG-length(I[3].xz)*.035-fract(vS)*.03)/.10,0.,1.);g=g<1.?g*(2.-g)*1.07:1.;vec3 p=position;p.y*=g;p.xz*=mix(.45,1.,g);
vec4 w=modelMatrix*I*vec4(p,1.);vP=position*sqrt(s2)*length(modelMatrix[0].xyz);vN=mat3(modelMatrix)*(mat3(I)*(normal/s2));vV=cameraPosition-w.xyz;vY=w.y;vE=e;gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS=NS+`varying vec3 vE,vP,vN,vV;varying float vS,vY;uniform float uO,uF,uK;
float crk(vec3 x){return pow(max(0.,1.-abs(2.*ns(x)-1.)),11.);}
void main(){vec3 n=normalize(vN),v=normalize(vV);if(dot(n,v)<0.)n=-n;
 float w1=ns(vP*4.3+vS),w2=ns(vP*4.3+vS+11.);n=normalize(n+vec3(w1-.5,w2-.5,w1-w2)*.30);
 float dv=max(dot(n,v),0.),fr=pow(clamp(1.-dv,0.,1.),3.);vec3 r=reflect(-v,n),d=refract(-v,n,.76);
 // 中: 奥のにごりと, ひびの面
 vec3 a=vP+d*.22,b=vP+d*.60;float cl=ns(b*1.9+vS)*.65+ns(b*4.6+vS)*.35,c1=crk(a*vec3(2.1,1.0,2.1)+vS),c2=crk(b*vec3(3.4,1.7,3.4)+vS*2.+5.);
 vec3 c=mix(vec3(.035,.20,.42),vec3(.36,.68,.87),smoothstep(.25,.75,cl));c=mix(c,vec3(.80,.94,1.),smoothstep(.62,.86,cl)*.7);float fine=crk(b*vec3(9.,3.,9.)+vS)*smoothstep(.45,.7,ns(a*1.3+vS+3.));c+=(c1*.26+c2*.20+fine*.30)*vec3(.82,.95,1.);
 // 表: 空の映りこみと日の光
 float up=r.y+(w2-.5)*.5;vec3 en=mix(vec3(.16,.32,.54),vec3(.66,.84,.97),smoothstep(-.4,.45,up));en=mix(en,vec3(1.04),smoothstep(.55,.80,up));c=mix(c,en,.16+.74*fr);
 float sp=pow(max(dot(r,normalize(vec3(-.42,.72,.55))),0.),120.);c+=sp*2.2;
 float m=min(min(vE.x,vE.y),vE.z),ed=1.-smoothstep(0.,fwidth(m)*1.1+.003,m);ed*=smoothstep(.25,.75,w1);c+=ed*.30;
 // 床に近い所の霜
 float fz=uF*smoothstep(.95,.0,vY+(ns(vP*6.+vS)-.5)*.9);c=mix(c,vec3(.88,.95,1.)*(.86+.2*w1),fz*.85);
 
 float o=clamp(uK+(1.-uK)*fr+ed*.25+c1*.25+smoothstep(.5,.9,cl)*.22+fz*.4+sp,0.,1.);gl_FragColor=vec4(c,o*uO);
 #include <colorspace_fragment>
}`;
export const iceMat=()=>{const m=new THREE.ShaderMaterial({transparent:true,side:THREE.DoubleSide,uniforms:{uO:{value:1},uF:{value:1},uG:{value:99},uK:{value:.6}},vertexShader:VS,fragmentShader:FS});m.userData.pool=1;return m};
// 形: 面(多角形)の集まり → 辺の光る三角形
const rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;
function poly(F){const P=[],E=[],N=[],A=new THREE.Vector3(),B=new THREE.Vector3(),C=new THREE.Vector3();for(const f of F)for(let i=1;i<f.length-1;i++){const t=[f[0],f[i],f[i+1]];A.set(...t[0]);B.set(...t[1]).sub(A);C.set(...t[2]).sub(A);B.cross(C).normalize();const y=i+1===f.length-1?0:1,z=i===1?0:1;t.forEach((p,k)=>{P.push(...p);N.push(B.x,B.y,B.z);E.push(k===0?1:0,(k===1?1:0)+y,(k===2?1:0)+z)})}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('e',new THREE.Float32BufferAttribute(E,3));return g}
/** 1本の結晶: n 角の柱が, 段ちがいに けずれて とがる */
function crys(R,n,o=[0,0,0],k=[1,1,1],lean=[0,0]){const at=(x,y,z)=>[o[0]+x*k[0]+lean[0]*y*k[1],o[1]+y*k[1],o[2]+z*k[2]+lean[1]*y*k[1]],a0=R()*6.28,A=Array.from({length:n},(_,i)=>a0+(i+(R()-.5)*.55)/n*6.283),r=A.map(()=>.78+R()*.42),h=A.map(()=>.42+R()*.36),T=at((R()-.5)*.55,1,(R()-.5)*.55),lo=A.map((a,i)=>at(Math.cos(a)*r[i]*.86,-.04,Math.sin(a)*r[i]*.86)),hi=A.map((a,i)=>at(Math.cos(a)*r[i]*(1.02-h[i]*.28),h[i],Math.sin(a)*r[i]*(1.02-h[i]*.28))),F=[];
 for(let i=0;i<n;i++){const j=(i+1)%n;F.push([lo[i],hi[i],hi[j],lo[j]],[hi[i],T,hi[j]])}return F}
let G=null;
export function iceGeo(){if(G)return G;const S=[3,17,41,88].map((s,q)=>{const R=rng(s*977+5),F=crys(R,5+q%3);for(let i=0;i<2+q%2;i++){const a=R()*6.28,h=.22+R()*.26;F.push(...crys(R,5,[Math.cos(a)*.8,0,Math.sin(a)*.8],[.46+R()*.2,h,.46+R()*.2],[Math.cos(a)*1.1,Math.sin(a)*1.1]))}return poly(F)});
 // つらら: なめらかで, 節がある。先が下
 const cone=(R,x,z,L,w,y0)=>{const n=8,m=9,P=[],a0=R()*6;for(let j=0;j<=m;j++){const t=j/m,r=w*((.18*t+.82*Math.pow(t,1.35))*(1+.07*Math.sin(t*31+a0))+.004);P.push(Array.from({length:n},(_,i)=>{const a=i/n*6.283+a0+t*.5,q=r*(1+.16*Math.sin(i*2.4+a0+t*3));return[x+Math.cos(a)*q+.05*Math.sin(t*5+a0),y0+t*L+(j===m?(Math.sin(i*3.7+a0)*.16):0),z+Math.sin(a)*q]}))}return P};
 const Rr=rng(77),pos=[],idx=[];for(const c of [cone(Rr,0,0,4.0,.34,0),cone(Rr,.27,.10,2.5,.17,1.45),cone(Rr,-.24,.18,1.9,.15,2.0),cone(Rr,.05,-.27,2.2,.16,1.75),cone(Rr,-.20,-.16,1.4,.11,2.5),cone(Rr,.20,-.2,1.0,.08,2.9)]){const n=8,b=pos.length/3;c.forEach(r=>r.forEach(p=>pos.push(...p)));for(let j=0;j<c.length-1;j++)for(let i=0;i<n;i++){const A=b+j*n+i,B=b+j*n+(i+1)%n;idx.push(A,A+n,B,B,A+n,B+n)}const top=pos.length/3,q=c[c.length-1];pos.push(q.reduce((s,p)=>s+p[0],0)/n,q[0][1]+.22,q.reduce((s,p)=>s+p[2],0)/n);for(let i=0;i<n;i++)idx.push(b+(c.length-1)*n+i,top,b+(c.length-1)*n+(i+1)%n)}
 const ic=new THREE.BufferGeometry();ic.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));ic.setIndex(idx);ic.computeVertexNormals();ic.setAttribute('e',new THREE.Float32BufferAttribute(new Float32Array(pos.length).fill(1),3));
 // かけら と 光弾
 const R2=rng(4242),bi=(R,n,k,o=[0,0,0],d=[0,0,1])=>{const Q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),new THREE.Vector3(...d).normalize()),v=new THREE.Vector3(),at=(x,y,z)=>{v.set(x*k[0],y*k[1],z*k[2]).applyQuaternion(Q);return[v.x+o[0],v.y+o[1],v.z+o[2]]},A=Array.from({length:n},(_,i)=>{const a=(i+(R()-.5)*.6)/n*6.283,r=.75+R()*.5;return at(Math.cos(a)*r,(R()-.5)*.5-.12,Math.sin(a)*r)}),T=at(0,1,0),D=at(0,-.72,0),F=[];for(let i=0;i<n;i++){const j=(i+1)%n;F.push([A[i],T,A[j]],[A[j],D,A[i]])}return F};
 const sh=poly(bi(R2,4,[.42,1,.3],[0,0,0],[0,1,0])),B=bi(R2,6,[.40,1.9,.40]);for(let i=0;i<7;i++){const a=i/7*6.283+R2(),f=.25+R2()*.7;B.push(...bi(R2,5,[.17,.62+R2()*.5,.17],[Math.cos(a)*.16,Math.sin(a)*.16,-.35+R2()*.5],[Math.cos(a),Math.sin(a),f]))}
 return G={S,ic,sh,shot:poly(B)}}
// 床の霜と, 広がる冷たい霧
export const FROST=NS+`uniform float a;float rd(vec3 p){return 1.-abs(2.*ns(p)-1.);}void main(){float d=length(P.xz),g=atan(P.z,P.x);vec2 u2=P.xz;
 // 霜: 中心から外へのびる 細い羽の形 + こまかい粒
 float sw=ns(vec3(u2*3.,1.))*2.-1.,br=pow(rd(vec3(g*7.+sw*1.2,d*2.4,3.)),4.),fe=pow(rd(vec3(g*19.+sw*2.+d*5.,d*7.,9.)),3.),gr=ns(vec3(u2*38.,5.))*.6+ns(vec3(u2*75.,8.))*.4,cl=ns(vec3(u2*4.2,2.))*.6+ns(vec3(u2*9.,6.))*.4;
 float e=.70+.30*ns(vec3(cos(g)*5.,sin(g)*5.,4.)),k=min(1.,t*7.),in_=1.-smoothstep(e*k*.45,e*k,d);float fz=in_*clamp(.34*smoothstep(.25,.7,cl)+.42*br+.34*fe*smoothstep(.3,.6,gr)+.55*smoothstep(.62,.80,gr)*smoothstep(.35,.6,cl)+(1.-smoothstep(.0,.55,d))*.35,0.,1.);
 float R=.25+t,mi=(1.-smoothstep(.0,.42,abs(d-R*.8)))*smoothstep(.34,.80,ns(vec3(u2*2.6-u2*t*2.,t*2.2))*.6+ns(vec3(u2*6.,t*3.))*.4)*(1.-t)*(1.-smoothstep(.75,1.,d));
 float o=max(fz*(1.-smoothstep(.72,1.,t))*.90,mi*.55);gl_FragColor=vec4(mix(vec3(.74,.88,.98),vec3(.98,1.,1.),clamp(gr+mi*.5,0.,1.)),o);}`;

// 大きな氷塊: 相手をまるごと閉じこめる(半径1・高さ1)。面は大きく割れた氷、足もとと肩から結晶がつき出る
let BK=null;
export function iceBlock(){if(!BK){const R=rng(9091),n=9,Y=[-.02,.20,.47,.74,.93,1.03],Q=[1.10,1.14,1.08,1.00,.84,.46],a0=R()*6,A=Array.from({length:n},(_,i)=>a0+(i+(R()-.5)*.5)/n*6.283),L=Y.map((y,j)=>A.map((a,i)=>{const q=Q[j]*(1+(R()-.5)*(j===0?.10:.17)),t=a+(R()-.5)*.16;return[Math.cos(t)*q,y+(j&&j<5?(R()-.5)*.11:j===5?(R()-.5)*.07:0),Math.sin(t)*q]})),F=[];
  for(let j=0;j<5;j++)for(let i=0;i<n;i++){const k=(i+1)%n,a=L[j][i],b=L[j+1][i],c=L[j+1][k],d=L[j][k];if(R()<.5)F.push([a,b,c],[a,c,d]);else F.push([a,b,d],[b,c,d])}
  F.push(L[5].slice().reverse().reverse());
  const C=[];for(let i=0;i<13;i++){const a=i/13*6.283+R()*.3,h=.20+R()*.26,w=.15+R()*.10;C.push(...crys(R,5+(i%2),[Math.cos(a)*1.0,-.02,Math.sin(a)*1.0],[w,h,w],[Math.cos(a)*.75,Math.sin(a)*.75]))}
  for(let i=0;i<6;i++){const a=i/6*6.283+R(),h=.20+R()*.16,w=.10+R()*.06;C.push(...crys(R,5,[Math.cos(a)*.62,.70+R()*.12,Math.sin(a)*.62],[w,h,w],[Math.cos(a)*.7,Math.sin(a)*.7]))}
  BK=[poly(F),poly(C)]}
  const G=new THREE.Group(),mk=(g,side,k,o,f)=>{const m=iceMat();m.side=side;m.depthWrite=false;m.uniforms.uK.value=k;m.uniforms.uF.value=f;m.userData.o=o;const q=new THREE.Mesh(g,m);q.userData.own=0;q.frustumCulled=false;G.add(q);return q};
  mk(BK[0],THREE.BackSide,.20,.75,.5).renderOrder=2;mk(BK[1],THREE.DoubleSide,.55,1,.8).renderOrder=3;mk(BK[0],THREE.FrontSide,.13,.9,.7).renderOrder=4;return G}
