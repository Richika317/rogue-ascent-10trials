// シールドバッシュの盾: 光のガラスの盾。ふち・彫り模様・六角の文様・紋章は 全部シェーダーで描く。集まって組み上がる → 突進で残像を引く → 砕けて前へ飛ぶ
import * as THREE from 'three';
const {sin,cos,PI,min,max}=Math,V=(x,y,z)=>new THREE.Vector3(x,y,z),rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
const LOW=typeof matchMedia==='function'&&matchMedia('(pointer:coarse)').matches,ez=x=>{x=min(1,max(0,x));return 1-(1-x)**3},ss=x=>{x=min(1,max(0,x));return x*x*(3-2*x)};
const NS=`float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.5+ns(p*2.1+3.)*.27+ns(p*4.3+7.)*.15+ns(p*8.7)*.08;}`;
// 盾の形: 0より小さい所が内がわ
const SHP=`float shp(vec2 p){float x=abs(p.x),y=p.y,w=.74*pow(clamp((y+1.06)/1.42,0.,1.),.58)+.05*smoothstep(.2,.8,y);float top=.70+.20*exp(-x*x*26.)+.13*smoothstep(.44,.80,x)-.05*smoothstep(.1,.4,x)*(1.-smoothstep(.4,.7,x));return max(x-w,y-top);}
float sdS(vec2 p){float e=.004,d=shp(p);vec2 g=vec2(shp(p+vec2(e,0))-shp(p-vec2(e,0)),shp(p+vec2(0,e))-shp(p-vec2(0,e)))/(2.*e);return d/max(.75,length(g));}`;
const VS=`varying vec2 q;varying vec3 vP;void main(){q=position.xy;vec3 P=position;P.z=-(q.x*q.x*.42+q.y*q.y*.10);vec4 m=modelViewMatrix*vec4(P,1.);vP=m.xyz;gl_Position=projectionMatrix*m;}`;
const FS=NS+SHP+`varying vec2 q;varying vec3 vP;uniform float t,g,h,a,cr,gh;uniform vec3 c,c2;
float ln(float d,float w){float f=fwidth(d);return 1.-smoothstep(w,w+max(f*1.4,.0015),abs(d));}
vec3 hex(vec2 p){vec2 r=vec2(1.,1.732),k=r*.5,A=mod(p,r)-k,B=mod(p-k,r)-k;vec2 G=dot(A,A)<dot(B,B)?A:B;vec2 z=abs(G);float e=.5-max(dot(z,vec2(.5,.866)),z.x);return vec3(e,p-G);}
void main(){float d=sdS(q),i=-d;vec2 p=q-vec2(0.,.10);float r=length(p),an=atan(p.y,p.x),ax=abs(p.x);
 vec3 H=hex(q*9.);float hr=h1(H.yz+.7),hd=length(H.yz/9.-vec2(0.,.1));
 float bt=hd*.62+hr*.34,on=smoothstep(bt,bt+.05,g*1.12),ed=on*(1.-smoothstep(bt+.05,bt+.30,g*1.12));   // 六角のかけらごとに 中から組み上がる
 vec3 N=normalize(vec3(q.x*.95,q.y*.28,1.));float sw=q.x*.55+q.y,band=exp(-pow((sw-(fract(t*.55)*4.6-2.2))*5.,2.))+.5*exp(-pow((sw-(fract(t*.55)*4.6-2.45))*14.,2.));
 vec3 col=vec3(0.);float al=0.;float in_=smoothstep(.004,-.004,d);
 // ガラスの面
 float nb=fb(q*2.6+vec2(t*.22,-t*.35)),wave=exp(-pow((r-fract(t*.7)*1.5)*7.,2.));
 vec3 deep=mix(vec3(.015,.05,.16),c*.55,nb*.75+.22*smoothstep(-.9,.8,q.y));col+=deep*.95;al+=.62+.2*nb;
 float hx=ln(H.x,.012);col+=c*hx*(.16+.9*wave+.35*band);col+=c*.32*step(.83,hr)*(.45+.55*sin(t*5.+hr*40.));
 // 紋章: 二重の輪と目もり, 八つの光の星, 左右の翼
 float R1=ln(r-.345,.008)+ln(r-.315,.0025)+ln(r-.225,.004);float tk=step(.72,fract((an+t*.8)/6.2832*36.))*ln(r-.330,.010);float dt=step(.5,fract((an-t*.6)/6.2832*8.))*ln(r-.270,.016);
 float a8=abs(mod(an+.3927,.7854)-.3927),st=r*cos(a8)+r*sin(a8)*(3.2),S1=smoothstep(.215,.20,st);float a4=abs(mod(an+.7854,1.5708)-.7854),st4=r*cos(a4)+r*sin(a4)*5.2,S2=smoothstep(.31,.29,st4);
 float wg=0.;for(int k=0;k<4;k++){float f=float(k),x0=ax-.36,y0=p.y-(.20-f*.115)-(.62-f*.05)*pow(max(x0,0.),1.35),L=.30-f*.055;float w=.030*smoothstep(0.,.05,x0)*sqrt(max(0.,1.-x0/L));wg+=smoothstep(w+.004,w-.004,abs(y0))*step(0.,x0)*(.55+.45*smoothstep(-w,w,y0));}
 float em=max(max(S1*.75,S2),min(1.,wg));vec3 ice=mix(c2,vec3(1.),.55);col=mix(col,ice*(.85+.35*band),em*.92);al=max(al,em*.95);
 col+=c2*(R1*.9+tk*.8+dt*.7);al=max(al,min(1.,R1+tk+dt)*.9);col+=c2*exp(-r*7.)*.55*(1.+.4*sin(t*9.));
 // 下の剣形の飾り
 float yy=-(p.y+.40),sp=smoothstep(.004,-.004,abs(p.x)-.032*smoothstep(0.,.10,yy)*smoothstep(.42,.10,yy));col=mix(col,ice,sp*step(0.,yy)*.9);
 // ふち: 外の金属の帯 → 細い溝 → 彫り模様の帯 → 光の線
 float fr=smoothstep(.004,-.004,abs(i-.036)-.036),bv=clamp((i-.036)/.036,-1.,1.);vec2 gd=normalize(vec2(dFdx(d),dFdy(d))+1e-6);float lt=.5+.5*dot(normalize(vec3(sign(q.x)*.6*-bv,-bv*.6,.8)),normalize(vec3(-.4,.7,.7)));
 vec3 mt=mix(vec3(.05,.16,.42),mix(c2,vec3(1.),.35)*.92,pow(lt,2.4));mt+=vec3(.85,.97,1.)*pow(max(0.,1.-abs(bv+.35)*2.6),3.)*.55;mt+=vec3(.9,1.,1.)*band*.9;col=mix(col,mt,fr);al=max(al,fr);
 float gr=smoothstep(.003,-.003,abs(i-.080)-.008);col=mix(col,vec3(.01,.05,.14),gr*.85);
 float bn=smoothstep(.003,-.003,abs(i-.125)-.035);float u=(abs(q.x)>.001?atan(q.y+.15,q.x):1.5708)*15.;vec2 cl=vec2(fract(u)-.5,(i-.125)/.035);float dm=abs(cl.x)*2.3+abs(cl.y)*1.1,fl=ln(dm-.82,.07)+step(dm,.36)+ln(abs(cl.y)-.62-.22*cos(u*6.2832),.05);
 col=mix(col,deep*.55,bn*.55);col+=c2*fl*bn*(.60+.8*band+.35*sin(u*.42-t*7.));al=max(al,bn*.8);
 col+=c2*(ln(i-.092,.0035)*.7+ln(i-.166,.005)*(.9+.5*sin(t*6.)));
 // 四すみの宝石
 vec2 gp=vec2(ax*1.-.66,q.y-.66);float gm=max(abs(gp.x)*1.25+abs(gp.y)*.9-.075,-1.),g2=abs(q.x)*1.2+abs(q.y+.80)*.75-.085,g3=abs(q.x)*1.1+abs(q.y-.76)*.8-.080;float gg=min(gm,min(g2,g3)),G=smoothstep(.004,-.004,gg);col=mix(col,mix(c,vec3(.92,1.,1.),smoothstep(-.02,-.075,gg))*(1.1+.4*sin(t*8.)),G);col+=vec3(1.)*ln(gg,.006)*.8;al=max(al,G);
 col*=in_;al*=in_;
 // 当たった時: 波紋とひび
 float rp=exp(-pow((r-(1.-h)*1.5)*9.,2.))*h;col+=vec3(.75,.95,1.)*rp*2.2*in_;if(cr>0.){vec2 vc=q*5.;float cd=9.,c1=9.;vec2 ip=floor(vc);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 o=ip+vec2(x,y),z=o+vec2(h1(o),h1(o+9.))-vc;float l=length(z);if(l<c1){cd=c1;c1=l;}else cd=min(cd,l);}float ck=1.-smoothstep(.02,.07,cd-c1);col+=c2*ck*cr*1.1*in_;}
 // 組み上がり, まわりの光
 col=col*on+c2*ed*1.5*in_;al*=on;float o=max(0.,d);col+=c*(exp(-o*16.)*.55+exp(-o*5.)*.16)*(1.-in_)*g*g*(1.+h);
 float fz=pow(1.-abs(dot(N,normalize(-vP))),2.);col+=c*fz*.12*in_*on;
 col=mix(col,(c*.9+.1)*(fr+bn*fl*.6+em*.5+in_*.10),gh);al=mix(al,0.,gh);
 float en=smoothstep(1.24,1.0,max(abs(q.x)*1.12,abs(q.y)));col*=en;gl_FragColor=vec4(col*a,clamp(al,0.,1.)*a*.94);}`;
const blend=m=>{m.transparent=true;m.depthWrite=false;m.side=2;m.blending=THREE.CustomBlending;m.blendSrc=THREE.OneFactor;m.blendDst=THREE.OneMinusSrcAlphaFactor;return m};
let PG=null,WG=null,DG=null;const own=m=>{m.userData.own=1;m.frustumCulled=false;return m};
const mat=(c,c2,gh=0)=>blend(new THREE.ShaderMaterial({uniforms:{t:{value:0},g:{value:0},h:{value:0},a:{value:1},cr:{value:0},gh:{value:gh},c:{value:new THREE.Color(c)},c2:{value:new THREE.Color(c2)}},vertexShader:VS,fragmentShader:FS}));
// 前へ広がる衝撃の輪(立てた輪)
const WV=NS+`varying vec2 u;uniform float k,s,w;uniform vec3 c,c2;void main(){vec2 p=(u-.5)*2.;float r=length(p),an=atan(p.y,p.x),R=.93-.05*ns(vec2(an*5.+s,k*4.));float x=(r-R)/w;float b=exp(-x*x*9.)+step(x,0.)*exp(x*2.4)*(.35+.65*ns(vec2(an*16.+s,r*5.-k*7.)));float tk=step(.5,fract(an/6.2832*48.+s))*exp(-pow((r-.72)*42.,2.)),o=smoothstep(1.,.97,r)*pow(1.-k,1.3);vec3 col=mix(c,vec3(1.),exp(-x*x*40.)*.8)*b+c2*tk*.8;gl_FragColor=vec4(col*o*.62,0.);}`;
const waveM=(c,c2,w)=>blend(new THREE.ShaderMaterial({uniforms:{k:{value:0},s:{value:rnd(9)},w:{value:w},c:{value:new THREE.Color(c)},c2:{value:new THREE.Color(c2)}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:WV}));
// 透明な波のドーム: 六角の文様と 光る波の先が 外へ走る
const DV='varying vec3 n,v,o;void main(){o=position;n=normalize(normalMatrix*normal);vec4 m=modelViewMatrix*vec4(position,1.);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}',
DF=NS+`varying vec3 n,v,o;uniform float k;uniform vec3 c,c2;void main(){float f=pow(1.-abs(dot(normalize(n),normalize(v))),2.6),lat=o.y;vec2 u=vec2(atan(o.z,o.x)*3.8197,asin(clamp(o.y,-1.,1.))*4.2)*1.35;vec2 r=vec2(1.,1.732),h=r*.5,A=mod(u,r)-h,B=mod(u-h,r)-h,G=dot(A,A)<dot(B,B)?A:B,z=abs(G);float e=.5-max(dot(z,vec2(.5,.866)),z.x);vec2 id=u-G;float w=fwidth(e),l=1.-smoothstep(.02,.02+w*1.5+.02,e),rn=h1(id);
float bd=exp(-pow((lat-(1.1-k*1.5))*4.,2.)),o1=pow(1.-k,1.4);vec3 col=c*f*.85+c2*pow(f,3.)*.7+mix(c,c2,step(.6,rn))*l*(.10+.75*bd)+c*step(.80,rn)*bd*.35;col*=smoothstep(-.12,.02,lat);gl_FragColor=vec4(col*o1,0.);}`;
const domeM=(c,c2)=>{const m=blend(new THREE.ShaderMaterial({uniforms:{k:{value:0},c:{value:new THREE.Color(c)},c2:{value:new THREE.Color(c2)}},vertexShader:DV,fragmentShader:DF}));m.side=1;return m};
// かけら
const KV=`attribute float r;varying float vr;varying vec3 vn;varying vec3 vb;attribute vec3 bc;void main(){vr=r;vb=bc;mat3 m=mat3(instanceMatrix);vn=normalize(normalMatrix*m*vec3(0.,0.,1.));gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,
KF=`varying float vr;varying vec3 vn;varying vec3 vb;uniform float a;uniform vec3 c,c2;void main(){float e=min(vb.x,min(vb.y,vb.z)),l=1.-smoothstep(.03,.09,e),f=pow(abs(vn.z),6.);vec3 col=c*(.25+.3*vr)+c2*l*1.1+vec3(1.)*f*.75;gl_FragColor=vec4(col*a,.35*a);}`;
function shards(n,c,c2){const g=new THREE.InstancedBufferGeometry(),P=[0,.6,0,-.42,-.34,.05,.5,-.22,-.04, 0,.6,0,.5,-.22,-.04,.16,-.62,.03].map(x=>x*1);g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('bc',new THREE.Float32BufferAttribute([1,0,0,0,1,0,0,0,1,1,0,0,0,1,0,0,0,1],3));g.setAttribute('r',new THREE.InstancedBufferAttribute(new Float32Array(n).map(()=>Math.random()),1));
  const m=own(new THREE.InstancedMesh(g,blend(new THREE.ShaderMaterial({uniforms:{a:{value:1},c:{value:new THREE.Color(c)},c2:{value:new THREE.Color(c2)}},vertexShader:KV,fragmentShader:KF})),n));m.renderOrder=6;return m}
// 盾を出す。返り値: hit()=受けた, go(強さ)=突進を始める, smash(強さ)=当たって砕ける
export function tate(fx,p,{c='#38b6ff',c2='#b4ecff',life=1.5}={}){
  PG=PG||new THREE.PlaneGeometry(2.4,2.4,24,24);WG=WG||new THREE.PlaneGeometry(2,2);
  const G=new THREE.Group(),M=mat(c,c2),S=own(new THREE.Mesh(PG,M));S.renderOrder=5;G.add(S);const s={t0:0,h:0,go:-1,pw:1,sm:-1,T:0};
  // 集まってくる光のかけら
  const n=LOW?22:46,K=shards(n,c,c2),D=[],Q=new THREE.Object3D();for(let i=0;i<n;i++){const a=rnd(PI*2),r=rnd(1.3,2.9);D.push({a:V(cos(a)*r,sin(a)*r*.9+.1,rnd(-.9,1.6)),b:V(rnd(-.55,.55),rnd(-.7,.75),0),d:rnd(.10),s:rnd(.07,.20),w:V(rnd(9),rnd(9),rnd(9))})}G.add(K);
  const place=(o,d,sc)=>{const y=p.yaw;o.position.set(p.pos.x+sin(y)*d,p.pos.y+.98,p.pos.z+cos(y)*d);o.rotation.y=y;o.scale.setScalar(sc)};
  fx.sigil(p.pos,{r:2.3,c:'#2a94e6',life:1.05,inn:.14,spin:2.6,n:8});fx.sigil(p.pos,{r:1.25,c:c2,life:.95,inn:.18,spin:-3.6,n:6,y:.09});fx.ring(p.pos,{r:3,c,life:.4,w:.14});
  fx.add(G,life,k=>{const t=k*life;s.T=t;const go=s.go<0?0:t-s.go,sm=s.sm<0?0:t-s.sm,U=M.uniforms;s.h=max(0,s.h-(t-s.t0)*3.2);s.t0=t;
    U.t.value=t+2;U.g.value=ss(t/.20)*1.06;U.h.value=s.h;U.cr.value=s.sm<0?0:1;U.a.value=s.sm<0?1:max(0,1-sm/.09);
    const r=s.go<0?0:ez(go/.09),pop=1+.10*Math.exp(-max(0,t-.16)*16)*(t>.16?1:0);place(G,.66+.42*r,(1.02+.30*r*s.pw)*pop*(s.sm<0?1:1+.5*ez(sm/.1)));G.rotation.x=0;
    K.visible=t<.34;if(K.visible){for(let i=0;i<n;i++){const d=D[i],q=ss((t-d.d)/.17);Q.position.lerpVectors(d.a,d.b,q*q);Q.rotation.set(d.w.x+t*14,d.w.y+t*11,d.w.z);Q.scale.setScalar(d.s*(1-.75*q)*min(1,t/.03));Q.updateMatrix();K.setMatrixAt(i,Q.matrix)}K.instanceMatrix.needsUpdate=true;K.material.uniforms.a.value=max(0,1-max(0,t-.22)/.12)}});
  const fwd=(d,y=.98)=>V(p.pos.x+sin(p.yaw)*d,p.pos.y+y,p.pos.z+cos(p.yaw)*d);
  return{
    hit(){s.h=1;const q=fwd(1.0),g=V(p.pos.x,0,p.pos.z),f=V(sin(p.yaw),0,cos(p.yaw)),go='#ffd766',y0=p.yaw;   // ジャストガードの波動: 盾から前へ立てた輪, 体のまわりへ球と地面の大波。金色をまぜて ふつうの突進と見分けがつく
      fx.flash(q,{r:.8,c:go,life:.12});
      const B=own(new THREE.Mesh(DG=DG||new THREE.SphereGeometry(1,LOW?32:56,LOW?16:28),domeM(c,go)));B.renderOrder=6;fx.add(B,.80,k=>{const e=ez(k);B.position.set(g.x,p.pos.y+.6,g.z);B.scale.setScalar(.4+9*e);B.material.uniforms.k.value=k});
      fx.ring(g,{r:15,c,life:.75,w:.20});fx.ring(g,{r:11,c:go,life:.55,w:.09});fx.later(.07,()=>fx.ring(g,{r:17,c:c2,life:.8,w:.08}));fx.sigil(g,{r:5.2,c:go,life:.85,inn:.10,spin:4,n:8});
      const W=LOW?2:4;for(let i=0;i<W;i++)fx.later(.045*i,()=>{const m=own(new THREE.Mesh(WG,waveM(i%2?go:c,i%2?'#fff4cc':c2,.16)));m.renderOrder=6;m.rotation.y=y0;fx.add(m,.55,k=>{m.position.copy(q).addScaledVector(f,.1+.5*i*ez(k));m.scale.setScalar(.3+(4.6+.8*i)*ez(k));m.material.uniforms.k.value=k})});
      const n=LOW?16:36,K=shards(n,go,'#fff6d8'),D=[],Q=new THREE.Object3D();for(let i=0;i<n;i++){const a=i/n*PI*2+rnd(.2),v=rnd(7,15);D.push({v:V(cos(a)*v,rnd(-.6,3),sin(a)*v),s:rnd(.08,.2),w:V(rnd(6),rnd(6),rnd(6))})}
      fx.add(K,.6,k=>{const t=k*.6,d=(1-Math.exp(-t*4))/4;for(let i=0;i<n;i++){const e=D[i];Q.position.set(g.x+e.v.x*d,p.pos.y+1+e.v.y*d,g.z+e.v.z*d);Q.rotation.set(e.w.x+t*9,e.w.y+t*12,e.w.z);Q.scale.setScalar(e.s*(1-k*k));Q.updateMatrix();K.setMatrixAt(i,Q.matrix)}K.instanceMatrix.needsUpdate=true;K.material.uniforms.a.value=1-k*k});
      fx.burst(LOW?12:28,q,{c:go,v:11,up:2,life:.5,size:.24})},
    go(pw=1){s.go=s.T;s.pw=pw;s.from=p.pos.clone();s.h=.6;   // 突進: 盾の残像
      const n=LOW?2:4;for(let i=0;i<n;i++)fx.later(.018*(i+1),()=>{const m=own(new THREE.Mesh(PG,mat(c,c2,1)));m.renderOrder=3;place(m,.95,1.22);m.material.uniforms.g.value=1.1;const x=m.position.clone();fx.add(m,.30,k=>{m.position.copy(x);m.material.uniforms.t.value=k;m.material.uniforms.a.value=(1-k)**1.6*.62;m.scale.setScalar(1.22+.25*k)})});
      fx.burst(LOW?8:18,V(p.pos.x,p.pos.y+.3,p.pos.z),{c,v:3,up:1.6,g:-2,life:.45,size:.34})},
    smash(pw=1){s.sm=s.T;const y=p.yaw,o=fwd(1.35),f=V(sin(y),0,cos(y)),sd=V(cos(y),0,-sin(y));if(s.from)fx.streak(s.from,p.pos,{c,w:1.1,life:.5});
      // 立てた衝撃の輪が 前へ重なって広がる
      const W=LOW?2:4;for(let i=0;i<W;i++)fx.later(.028*i,()=>{const m=own(new THREE.Mesh(WG,waveM(c,c2,.20-.03*i)));m.renderOrder=6;m.rotation.y=y;const R=(1.7+.75*i)*(.8+.35*pw);fx.add(m,.42+.05*i,k=>{m.position.copy(o).addScaledVector(f,(.2+i*.55)+1.5*ez(k)*pw);m.scale.setScalar(.25+R*ez(k));m.material.uniforms.k.value=k})});
      // 盾のかけら: 前へ扇のように飛びちる
      const n=(LOW?34:84)*(pw>1?1.35:1)|0,K=shards(n,c,c2),D=[],Q=new THREE.Object3D();for(let i=0;i<n;i++){const x=rnd(-.75,.75),h=rnd(-.95,.85),v=rnd(3,15)*(.75+.4*pw);D.push({p:o.clone().addScaledVector(sd,x).add(V(0,h,0)),v:f.clone().multiplyScalar(v).addScaledVector(sd,x*rnd(4,12)).add(V(0,h*rnd(2,7)+rnd(1,4),0)),s:rnd(.08,.34)*(i%7===0?1.6:1),w:V(rnd(6.3),rnd(6.3),rnd(6.3)),r:V(rnd(-16,16),rnd(-16,16),rnd(-9,9))})}
      const L=.78;fx.add(K,L,k=>{const t=k*L,dr=(1-Math.exp(-t*3.4))/3.4;for(let i=0;i<n;i++){const d=D[i];Q.position.copy(d.p).addScaledVector(d.v,dr);Q.position.y=max(.05,Q.position.y-4.6*t*t);Q.rotation.set(d.w.x+d.r.x*dr,d.w.y+d.r.y*dr,d.w.z+d.r.z*dr);Q.scale.setScalar(d.s*(1-k**3));Q.updateMatrix();K.setMatrixAt(i,Q.matrix)}K.instanceMatrix.needsUpdate=true;K.material.uniforms.a.value=1-k**2.2});
      fx.flash(o,{r:pw>1?1.25:.85,c,life:.12});fx.burst(LOW?16:34*pw|0,o,{c,v:14,up:3,size:.26,life:.55});fx.burst(LOW?6:14,o,{c:c2,v:6,up:5,g:-3,size:.34,life:.8});
      const g=V(o.x,0,o.z);fx.ring(g,{r:pw>1?8.5:6,c,life:.5,w:.24});fx.ring(g,{r:pw>1?5.5:4,c:c2,life:.36,w:.12});fx.sigil(g,{r:pw>1?4.2:3,c:'#1f86d8',life:.7,inn:.08,spin:3,n:8});fx.crackle(g,{r:pw>1?3.4:2.4,life:1.2,c:'#0c2236'});
      for(let i=0;i<(LOW?4:8);i++){const a=(i/(LOW?4:8))*PI*2+rnd(.4),r=rnd(2.6,4.6)*pw,u=sd.clone().multiplyScalar(cos(a)).add(V(0,sin(a),0));fx.line(o.clone().addScaledVector(u,.5),o.clone().addScaledVector(u,r).addScaledVector(f,rnd(.6,2.4)),{c:i%2?c2:c,w:rnd(.03,.07),life:rnd(.16,.26)})}
      }}}
