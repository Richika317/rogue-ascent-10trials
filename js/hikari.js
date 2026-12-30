// 本物らしい光・火花・煙・剣・魔法陣。
// 考え方: ぼんやり光らせるだけにしない。細かい模様(1回だけ作って使い回す画像)で 芯・すじ・ふち・消えぎわを描き, 色の濃い所は下を隠して 明るい背景でもくっきり見せる
import * as THREE from 'three';
import {iceGeo} from './ice.js';
const V=THREE.Vector3,PI=Math.PI,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),cl=(x,a=0,b=1)=>x<a?a:x>b?b:x;
// ---- 模様の画像 (くり返せる) R:もや G:細い光のすじ B:つぶ A:細かいざらざら
let NT=null;
export function noiseTex(){if(NT)return NT;const S=512,D=new Uint8Array(S*S*4),R=new Float32Array(4096);let sd=20261;for(let i=0;i<4096;i++)R[i]=(sd=(sd*16807)%2147483647)/2147483647;
  const lay=(n,o)=>{const F=new Float32Array(S*S),q=S/n;for(let y=0;y<S;y++){const v=y/q,j=v|0,f=v-j,fy=f*f*f*(f*(f*6-15)+10),j1=(j+1)%n;for(let x=0;x<S;x++){const u=x/q,i=u|0,g=u-i,fx=g*g*g*(g*(g*6-15)+10),i1=(i+1)%n,h=(a,b)=>R[(a*131+b*977+o*313)&4095],A=h(i,j),B=h(i1,j),C=h(i,j1),E=h(i1,j1);F[y*S+x]=A+(B-A)*fx+(C-A)*fy+(A-B-C+E)*fx*fy}}return F};
  const L=[4,8,16,32,64,128].map((n,i)=>lay(n,i+1)),M=[5,10,20,40].map((n,i)=>lay(n,i+11)),P=[];for(let j=0;j<16;j++)for(let i=0;i<16;i++)P.push([(i+R[i*17+j*3])*32,(j+R[i*7+j*29+900])*32,R[i+j*16+1800]]);
  const at=(F,x,y)=>F[((y&511)<<9)|(x&511)];
  for(let y=0;y<S;y++)for(let x=0;x<S;x++){const i=y*S+x,wx=x+((L[1][i]-.5)*46|0),wy=y+((at(L[1],x+170,y+90)-.5)*46|0);let f=0,a=.5,z=0;for(let k=0;k<6;k++){f+=a*at(L[k],wx,wy);z+=a;a*=.55}f/=z;let r=0,w=1,s=0;for(let k=0;k<4;k++){const v=1-Math.abs(2*at(M[k],wx,wy)-1);r=Math.max(r,Math.pow(v,[13,11,9,8][k])*[1,.8,.5,.28][k])}
    let d=1e9,id=0;const ci=x>>5,cj=y>>5;for(let dj=-1;dj<2;dj++)for(let di=-1;di<2;di++){const p=P[((cj+dj)&15)*16+((ci+di)&15)];let ex=Math.abs(p[0]-x),ey=Math.abs(p[1]-y);if(ex>256)ex=512-ex;if(ey>256)ey=512-ey;const q=ex*ex+ey*ey;if(q<d){d=q;id=p[2]}}
    const c=Math.max(0,1-Math.sqrt(d)/(7+13*id));D[i*4]=cl((f-.5)*1.75+.5)*255;D[i*4+1]=cl(r)*255;D[i*4+2]=c*255;D[i*4+3]=cl((L[4][i]*.45+L[5][i]*.3+L[3][i]*.25-.5)*1.7+.5)*255}
  NT=new THREE.DataTexture(D,S,S);NT.wrapS=NT.wrapT=THREE.RepeatWrapping;NT.magFilter=THREE.LinearFilter;NT.minFilter=THREE.LinearMipmapLinearFilter;NT.generateMipmaps=true;NT.anisotropy=4;NT.needsUpdate=true;return NT}
// 色の性格: 0 ふつうの光 1 炎 2 闇(黒い体に光るふち) 3 聖なる光
const HS={h:0,s:0,l:0};export const kind=c=>{new THREE.Color(c).getHSL(HS,THREE.SRGBColorSpace);const h=HS.h*360;return HS.s<.12||HS.l>.86?3:h>=8&&h<38?1:h>=38&&h<66?3:h>=252&&h<318||(h>=335||h<8)&&HS.l<.72?2:0};
const G0=`uniform sampler2D N;uniform float k,K;uniform vec3 c;vec4 T(vec2 u){return texture2D(N,u);}
vec3 heat(float h){if(K>.5&&K<1.5){vec3 o=mix(vec3(.20,.02,.01),vec3(.78,.13,.02),smoothstep(0.,.32,h));o=mix(o,c*vec3(1.05,1.,.8),smoothstep(.25,.52,h));o=mix(o,vec3(1.,.80,.30),smoothstep(.48,.74,h));return mix(o,vec3(1.,.97,.82),smoothstep(.72,1.,h));}vec3 d=K>2.5?c*vec3(.86,.74,.62):c*c;vec3 q=mix(d*.30,mix(d,c,.6),smoothstep(0.,.42,h));q=mix(q,mix(c,vec3(1.),K>1.5&&K<2.5?.24:.42),smoothstep(.42,.74,h));return mix(q,vec3(1.),smoothstep(.70,1.,h));}
float sq(float x){return x*x;}
`;
// 光の帯: こちらを向く四角。scale.x=太さ scale.z=長さ
const RV=`uniform float W0;varying vec2 u;varying float R;void main(){vec3 A=(modelMatrix*vec4(0.,0.,0.,1.)).xyz,B=(modelMatrix*vec4(0.,0.,1.,1.)).xyz;float L=distance(A,B),W=length(modelMatrix[0].xyz)*W0;vec3 d=(B-A)/max(L,1e-4),P=mix(A,B,position.z);W=max(W,distance(cameraPosition,P)*.004);P+=d*(position.z*2.-1.)*W*.5;vec3 e=normalize(cameraPosition-P),q=cross(d,e);q/=max(length(q),.12);P+=q*position.x*W;R=L/max(W,1e-4);u=vec2(position.x,position.z*(R+1.)-.5);gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`;
const RF=G0+`uniform float t,h,a,s,sf;varying vec2 u;varying float R;void main(){float y=u.y,x=u.x,cap=max(max(0.,-y),max(0.,y-R))*2.;if(cap>1.)discard;float ca=sqrt(1.-cap*cap);x/=max(ca,.05);if(abs(x)>1.)discard;
 vec4 A=T(vec2(y*.10-k*1.55+s,x*.30+s)),B=T(vec2(y*.045-k*.85,x*.22+s*1.7)+A.rg*.05);float wb=T(vec2(y*.035-k*.7,s)).r-.5,xx=x+wb*.16*(1.-sf),ax=abs(xx);
 float dk=step(1.5,K)*step(K,2.5),fr=step(.5,K)*step(K,1.5);
 float g1=T(vec2(y*.055-k*1.15,xx*.42+s)).g,g2=T(vec2(y*.12-k*1.9,xx*.75+s*2.)).g;
 float rE=.36+.42*(B.r-.5)+.16*(A.a-.5)+fr*.06,sh=smoothstep(rE,rE*.45,ax),lick=smoothstep(.66,.30,ax)*(g1*.9+g2*.45);
 float cr=(.060+.045*(A.r-.35))*(1.-.6*t),core=smoothstep(cr*1.7,cr*.7,ax)*(1.-sf),inn=exp(-ax*ax*95.);
 float p1=y*1.55-k*13.+s*6.,he=0.;for(int i=0;i<2;i++){float p=p1+float(i)*3.1416,z=cos(p);he+=smoothstep(.030,.006,abs(x-sin(p)*(.27+.05*B.r)))*(.45+.55*z)*step(-.35,z);}he*=1.-sf;
 float yr=mod(y+k*4.5+s,3.6)-1.8,er2=length(vec2(yr/.17,x/.60)),rg=smoothstep(.11,.03,abs(er2-1.))*(yr>0.?1.:.35)*(1.-sf)*smoothstep(1.2,2.6,R);
 float er=smoothstep(t*1.25-.28,t*1.25+.05,B.r*.7+A.a*.3),H=h*(R+1.),on=smoothstep(H+.02,H-.5,y),tp=exp(-sq(y-H+.35)*5.)*smoothstep(.5,.0,ax)*step(h,.995);
 float o=(1.-t*t)*a;sh*=er;lick*=er;
 float ht=mix(.16+.50*A.r+.30*A.a*(1.-ax),.05+.18*A.r,dk);
 vec3 q=heat(ht)*sh*.92;float al=sh*.90;
 float fil=max(lick,he*er);q=mix(q,heat(.52+.4*fil),clamp(fil*1.25,0.,1.));al=max(al,clamp(fil*1.1,0.,1.));
 q=mix(q,heat(.62+.38*inn),inn*er*mix(.95,.75,dk));al=max(al,inn*er);
 q=mix(q,heat(.80),rg*.85*er);al=max(al,rg*.7*er);
 q=mix(q,mix(heat(.62),vec3(1.),1.-smoothstep(.15,.6,t)),core);al=max(al,core*(1.-.35*t));q=mix(q,vec3(1.),tp*.8);al=max(al,tp*.8);
 float ha=pow(1.-min(1.,abs(x)),2.2)*.42*(.8+.2*sin(k*37.+s));
 gl_FragColor=vec4((q*al+mix(c*c,c,.5)*ha*(1.-al))*o*on,al*o*on);}`;
// 細い光の矢: 両はしが細い
const TF=G0+`uniform float t,h,a,s,sf;varying vec2 u;varying float R;void main(){float v=clamp((u.y+.5)/(R+1.),0.,1.),w=pow(sin(v*3.1416),.45)*(1.-.75*t);float x=abs(u.x)/max(w,.02);if(x>1.)discard;float n=T(vec2(v*R*.05-k*1.4+s,u.x*.3)).r,er=smoothstep(t*1.2-.3,t*1.2,n+.1);
 float co=smoothstep(.20,.08,x),bd=smoothstep(.48,.12,x)*(.55+.6*n),ha=pow(1.-x,2.5)*.5;vec3 q=mix(heat(.55+.3*n),vec3(1.),co);float al=max(co,bd*.85)*er,o=(1.-t*t)*a;gl_FragColor=vec4((q*al+c*ha*(1.-al))*o,al*o);}`;
// 床の照り返し
const SF=G0+`uniform float t,L,s;varying vec3 P;void main(){float x=abs(P.x),z=(1.-abs(P.z))*L;vec4 n=T(vec2(P.x*.35+s,P.z*L*.09-k*.5));float q=exp(-x*x*6.)*(1.-smoothstep(.6,1.,x))*smoothstep(0.,1.6,z)*sq(1.-t);float f=T(vec2(P.x*.5+s,P.z*L*.06)).g*exp(-x*x*9.)*(1.-t);gl_FragColor=vec4(mix(c*c,c,.4)*q*(.55+.6*n.r)+heat(.7)*f*.8*smoothstep(0.,1.,z),f*.35);}`;
const PV='varying vec3 P;varying vec2 u;void main(){P=position;u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
// 立ちのぼる柱: 0光 1炎 2闇 3聖
const CF=G0+`uniform float t,h,a,s,Y0;varying vec2 u;varying float R;void main(){float v=clamp((u.y+.5)/(R+1.),0.,1.),Y=v*Y0,x=u.x;float dk=step(1.5,K)*step(K,2.5),fr=step(.5,K)*step(K,1.5),ho=step(2.5,K);
 vec4 A=T(vec2(x*.30+s,Y*.13-k*1.35));float wp=(T(vec2(x*.16+s*2.,Y*.06-k*.8)).r-.5);float xx=x+wp*(.10+.75*v)*(1.-ho*.85);vec4 B=T(vec2(xx*.42+s,Y*(.075-.045*ho)-k*(1.6-.9*ho)));
 float w=mix(.50,mix(.44,.16,fr),v)*(1.-.55*t*t)*smoothstep(0.,.03+.05*t,h)+.07*exp(-v*14.),ax=abs(xx);float rag=(B.r-.5)*mix(.34,.10,ho);
 float bd=smoothstep(w+rag,(w+rag)*.62,ax),lim=smoothstep(w*.55,w*.93,ax)*bd,f=T(vec2(xx*.55+s,Y*.085-k*1.75)).g,ry=pow(T(vec2(xx*.55+s,k*.05+Y*.004)).r,3.)*2.2;
 float ed=v*1.02+t*.75,er=smoothstep(ed-.22,ed+.10,B.r*.75+A.a*.2+.34-.10*fr);er=mix(er,(1.-v)*(1.-v*.3)*(1.-t),ho);
 float co=exp(-sq(xx/(.10+.03*A.r)))*(1.-v)*(1.-t);
 float ht=mix(mix(.22+.45*A.r+.35*(1.-v)*(1.-ax/w)*B.r,.42+.5*ry,ho),.04+.14*A.r,dk);ht+=fr*(.20*(1.-v)-.12*lim);
 float al=bd*er*mix(.92,.42+.5*ry,ho),fi=clamp(f*1.5+lim*mix(.35,.55,max(dk,ho)),0.,1.)*bd*er;vec3 q=heat(ht);q=mix(q,heat(.66+.3*f),fi*mix(.75,.9,dk));q=mix(q,vec3(1.),co*mix(.9,.35,dk));al=max(al,max(fi*.8,co*er));
 float ha=exp(-sq(x/(w+.16)))*.30*(1.-v)*(1.-t)*(1.-smoothstep(.8,1.,abs(x))),o=a*smoothstep(1.,.80,t)*smoothstep(h+.001,h*.72,v);float fw=mix(.55,.12,smoothstep(3.,9.,R)),be=u.y-mix(.60,.40,smoothstep(3.,9.,R))*w*(1.-sqrt(max(0.,1.-sq(min(1.,ax/(w+.14))))));al*=smoothstep(-.02,fw,be+(A.r-.5)*fw*.9);ha*=smoothstep(0.,fw*1.6,be);gl_FragColor=vec4((q*al+mix(c*c,c,.5)*ha*(1.-al))*o,al*o);}`;
// 斬撃: かみそりのような刃先と, はけで引いたような細いすじ
const AF=G0+`uniform float t,r,w,f,A,s;varying vec3 P;varying vec2 u;void main(){float L=length(P.xz)/r,d=clamp((L-(1.-w))/w,0.,1.),b=atan(P.x,P.z)/A+.5;if(f>.5)b=1.-b;float h=t*1.95,tl=clamp((h-b)/.95,0.,1.),on=step(b,h),e=smoothstep(0.,.16,b)*smoothstep(1.,.84,b);
 float th=clamp((h-b)*5.,.03,1.)*mix(.35,1.,e);d=1.-(1.-d)/th;if(d<0.||on<.5)discard;float dk=step(1.5,K)*step(K,2.5);
 vec4 n=T(vec2(b*.55-t*.35+s,d*.85+s)),m=T(vec2(b*.16+s,d*1.9+s*2.));float st=smoothstep(.30,.75,m.r*.65+n.a*.35+d*.22),fi=T(vec2(b*.42-t*.6+s,d*.60)).g;
 float cut=smoothstep(tl*1.15-.18,tl*1.15+.04,m.r*.55+n.r*.25+d*.42),ed=smoothstep(.905,.945,d)*(1.-smoothstep(.975,.995,d))*(1.-smoothstep(.35,1.,tl)),e2=smoothstep(.020,.006,abs(d-.80))*.55*cut;
 float bd=pow(d,1.35)*cut*smoothstep(1.,.93,d*.98);float ht=mix(.18+.52*st*d,.03+.12*st,dk);vec3 q=heat(ht);float gl=clamp(fi*1.2*d+e2+smoothstep(.70,.93,d)*mix(.30,.75,dk)*st,0.,1.);q=mix(q,heat(.78),gl);float tip=exp(-sq((h-b)*15.))*d*d;
 q=mix(q,vec3(1.),clamp(ed+tip,0.,1.));float al=clamp(max(bd*(.62+.38*st)*.95,max(gl*cut*d,max(ed,tip))),0.,1.)*e*(1.-t*t*t);gl_FragColor=vec4(q*al+c*c*bd*.18*e*(1.-t),al);}`;
// 三日月の斬撃(36章): 一気に出て, 内がわから すじに沿って ちぎれて消える。色は 白→本色→こげた暗い色。奥ゆきだけ 少し手前に描いて, 大きい敵の体に かくれないようにする
const ZV=`uniform float t,r,A,w,h,bi;varying vec2 u;void main(){float b=uv.x,y=uv.y,e=pow(max(sin(3.1416*b),0.),.72),hd=h>.999?1.:smoothstep(0.,.22,h-b),W=w*r*e*hd,q=r*(1.+.05*(1.-exp(-t*4.)))-W*(1.-y),a=(b-.5)*A;u=uv;
 vec4 v=modelViewMatrix*vec4(sin(a)*q,sin(3.1416*y)*W*.30,cos(a)*q,1.);gl_Position=projectionMatrix*v;v.z=min(v.z+bi,-.3);vec4 g=projectionMatrix*v;gl_Position.z=g.z/g.w*gl_Position.w;}`;
const ZF=G0+`uniform float t,h,s,A,r;varying vec2 u;void main(){float b=u.x,y=u.y;if(b>h)discard;float X=b*A*r*.16+s,tp=pow(max(sin(3.1416*b),0.),.5);
 vec4 n=T(vec2(X*.62-t*.10,y*.42+s)),m=T(vec2(X*.24-t*.06,y*1.5+s*2.));float st=n.r*.5+m.a*.28+m.r*.22,q=t*t*(3.-2.*t);
 float f=y*.95+(st-.5)*mix(1.15,2.1,q)-(1.-tp)*.85+.42-q*1.62,al=smoothstep(.0,.10,f)*smoothstep(1.,.955,y);if(al<.01)discard;
 float hd=exp(-sq((b-.60)/.30)),x=.10+hd*(.34+.62*y*y)+(st-.5)*1.05-q*1.30+.8*smoothstep(.20,.0,h-b)*step(h,.999);
 vec3 dk=c*c*c*vec3(.30,.10,.07)+vec3(.03,.012,.012),dp=c*c*vec3(.95,.44,.18),c1=c*vec3(1.05,.86,.62);
 vec3 o=mix(dk,dp,smoothstep(.02,.26,x));o=mix(o,c1,smoothstep(.24,.48,x));o=mix(o,mix(c,vec3(1.),.55)*1.15,smoothstep(.48,.70,x));o=mix(o,vec3(1.7,1.62,1.5),smoothstep(.70,.98,x));
 float ed=smoothstep(.885,.925,y)*smoothstep(.985,.95,y)*tp*(1.-smoothstep(.25,.7,t)),l2=smoothstep(.030,.006,abs(y-.62-(m.r-.5)*.25))*tp*(1.-smoothstep(.2,.6,t));o=mix(o,vec3(1.6,1.55,1.45),clamp(ed+l2*.7,0.,1.));
 float bn=smoothstep(.0,.05,f)*(1.-smoothstep(.10,.24,f))*smoothstep(.10,.3,t);o=mix(o,c*vec3(1.5,1.0,.55),bn*.85);
 float a=al*mix(.42,.95,smoothstep(.0,.55,y+.4*x))*(1.-smoothstep(.82,1.,t));a=max(a,ed*al*(1.-t));gl_FragColor=vec4(o*a,a);}`;
// 当たった所で 交差する光の筋: 1本目は 切った向き。x2=あとの2本の長さ
const XV2=`uniform float S,x2;uniform vec3 D;varying vec2 u;void main(){vec4 v=modelViewMatrix*vec4(0.,0.,0.,1.);vec3 d=(viewMatrix*vec4(D,0.)).xyz;vec2 e=length(d.xy)>.05?normalize(d.xy):vec2(1.,0.);u=position.xy;v.xy+=(e*u.x+vec2(-e.y,e.x)*u.y)*S;gl_Position=projectionMatrix*v;}`;
const XF2=G0+`uniform float t,x2,q,wd;varying vec2 u;float sp(vec2 p,float a,float L,float w){float c1=cos(a),s1=sin(a);p=vec2(c1*p.x+s1*p.y,-s1*p.x+c1*p.y);float k=1.-abs(p.x)/max(L,.01);if(k<=0.)return 0.;return clamp(1.-abs(p.y)/(w*pow(k,1.25)+.0006),0.,1.);}
void main(){float th=mix(1.,.18,t*t),a=max(sp(u,0.,1.,wd*th),max(sp(u,1.24+q,x2,wd*.8*th),sp(u,-.92+q*.6,x2*.72,wd*.6*th)));float d=length(u),g=exp(-d*d*46.)*1.3*(1.-t)+exp(-d*7.)*.38*(1.-t);float w=smoothstep(.30,.72,a),o=1.-smoothstep(.72,1.,t);
 vec3 k0=mix(c*vec3(1.1,.80,.48),vec3(1.9,1.8,1.6),w);float A0=smoothstep(.02,.30,a)*o;g*=o*smoothstep(1.,.6,d);gl_FragColor=vec4(k0*A0+mix(c,vec3(1.),.35)*g*(1.-A0),A0+g*.35);}`;
// 地面を走る衝撃波
const WF=G0+`uniform float t,w,s;varying vec3 P;varying vec2 u;void main(){float d=length(P.xz);if(d>1.)discard;float an=atan(P.z,P.x)/6.2832;vec4 n=T(vec2(an*4.+s,d*.55-t*.7)),m=T(vec2(an*9.+s,d*.30-t*.35));float W=.10+w*.75,q=1.-t,dk=step(1.5,K)*step(K,2.5);
 float rr=.945+.030*(m.r-.5)*(.4+t),ed=smoothstep(rr-.020,rr-.004,d)*(1.-smoothstep(rr+.002,rr+.014,d)),bk=smoothstep(rr-W,rr,d)*(1.-smoothstep(rr-.004,rr+.006,d)),ry=pow(bk,1.5)*smoothstep(.36,.80,m.r*.6+n.a*.4+bk*.25-t*.25),fi=m.g*pow(bk,1.2),e2=smoothstep(.008,.002,abs(d-(rr-W*.45)))*.55*smoothstep(.35,.6,n.r);
 vec3 c1=heat(mix(.34+.4*n.r,.10,dk));float al=ry*.62*smoothstep(rr-W,rr-W*.25,d);c1=mix(c1,heat(.70),clamp(fi*1.3+e2,0.,1.));al=max(al,clamp(fi+e2,0.,1.)*.85);float E=ed*mix(1.,smoothstep(.25,.55,m.r+q*.3),.8);c1=mix(c1,heat(.62),smoothstep(rr-.09,rr-.01,d)*.8);al=max(al,smoothstep(rr-.075,rr-.01,d)*(1.-smoothstep(rr,rr+.006,d))*.75);c1=mix(c1,vec3(1.),E*.9);al=max(al,E);float o=q*sqrt(q);gl_FragColor=vec4((c1*al+c*c*bk*.22)*o,al*o);}`;
// 魔法陣: 文字の帯・星・小さい輪まで描く
export const SIG=`
float ln(float d,float w){float f=fwidth(d);return 1.-smoothstep(w,w+max(f,.0015)*1.3,abs(d));}
float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.55);}
float sg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,e=b-a;return length(q-e*clamp(dot(q,e)/dot(e,e),0.,1.));}
float gly(vec2 p,float id){float d=9.;vec2 P0[6];P0[0]=vec2(-.5,.9);P0[1]=vec2(.5,.9);P0[2]=vec2(-.5,0.);P0[3]=vec2(.5,0.);P0[4]=vec2(-.5,-.9);P0[5]=vec2(.5,-.9);
 if(hs(vec2(id,1.))>.25)d=min(d,sg(p,P0[0],P0[4]));if(hs(vec2(id,2.))>.62)d=min(d,sg(p,P0[1],P0[5]));if(hs(vec2(id,3.))>.45)d=min(d,sg(p,P0[0],P0[3]));if(hs(vec2(id,4.))>.5)d=min(d,sg(p,P0[2],P0[1]));if(hs(vec2(id,5.))>.5)d=min(d,sg(p,P0[2],P0[5]));if(hs(vec2(id,6.))>.7)d=min(d,sg(p,P0[4],P0[3]));if(hs(vec2(id,7.))>.75)d=min(d,abs(length(p-vec2(0.,.1))-.32));return d;}
vec2 rot(vec2 p,float a){float x=cos(a),y=sin(a);return vec2(p.x*x-p.y*y,p.x*y+p.y*x);}
// p:-1..1 g:描けた割合 A:回り n:星のかど → x:線 y:面のうす明かり
vec2 sigil(vec2 p,float g,float A,float n,float px){float r=length(p),z=0.,gl=0.;if(r>1.)return vec2(0.);vec2 a=rot(p,A*.35),b=rot(p,-A*.55),e=rot(p,A*.8);float an=atan(a.y,a.x),bn=atan(b.y,b.x);
 z=max(z,ln(r-.975,.0075));z=max(z,ln(r-.945,.0020));z=max(z,ln(r-.785,.0045));z=max(z,ln(r-.765,.0018));z=max(z,ln(r-.735,.0018)*.7);
 {float c0=bn*42./6.2832,i=floor(c0);vec2 q=vec2((fract(c0)-.5)*2.4,(r-.865)/.052);float d=gly(q*vec2(-1.,1.),i+n);z=max(z,1.-smoothstep(.10,.10+px*17.,d));}
 {float c0=an*96./6.2832;float l=step(mod(floor(c0),4.),.5);z=max(z,(1.-smoothstep(.07,.07+px*22.,abs(fract(c0)-.5)))*step(.735-l*.0,r)*step(r,.765)*(.6+.4*l));}
 float st=6.2832/n;for(float i=0.;i<9.;i++){if(i>=n)break;float f=i*st;vec2 u=vec2(cos(f),sin(f));z=max(z,ln(dot(a,u)-.735*cos(st),.0040)*step(r,.735));z=max(z,ln(dot(b,u)-.455*cos(st*.5),.0028)*step(r,.4555)*.9);
  vec2 k0=u*.735;float q=length(a-rot(k0,0.));vec2 k1=rot(vec2(.735,0.),f+st*.5);q=length(a-k1*.80);float in_=step(q,.105);z*=1.-in_*.96;z=max(z,ln(q-.105,.0040));z=max(z,ln(q-.083,.0016));vec2 w=rot(a-k1*.80,A*1.7+i);z=max(z,(1.-smoothstep(.12,.12+px*22.,gly(w/.046,i+7.)))*in_);}
 z=max(z,ln(r-.455,.0045));z=max(z,ln(r-.430,.0016));z=max(z,ln(r-.215,.0030));
 {float q=atan(e.y,e.x),pt=.215+.125*pow(abs(cos(q*n*.5)),1.6);z=max(z,ln((r-pt)*.8,.0030)*step(.2,r));z=max(z,ln(r-.10-.055*cos(q*n),.0026));z=max(z,1.-smoothstep(.030,.030+px,r));}
 gl=exp(-abs(r-.96)*26.)+exp(-abs(r-.775)*30.)*.7+exp(-abs(r-.44)*26.)*.6+exp(-r*r*40.)*.8;
 z*=mix(1.,.50,smoothstep(.010,.045,px));float sw=smoothstep(g*1.25-.12,g*1.25,mod(an+3.1416+r*2.,6.2832)/6.2832);return vec2(z,gl)*(1.-sw*step(g,.999))*step(r,g*1.6);}
`;
const MF=G0+SIG+`uniform float t,g,A,s,n,o;varying vec3 P;varying vec2 u;void main(){vec2 p=P.xz;float r=length(p);if(r>1.)discard;vec2 q=sigil(p,g,A,n,fwidth(p.x)+fwidth(p.y));float w=T(p*.35+vec2(k*.05,s)).r,fl=.72+.55*w,pu=exp(-sq((r-fract(k*.45)*1.1)*9.));
 float e=smoothstep(1.,.93,r);vec3 z=heat(.56+.26*fl)*q.x+heat(.42)*q.y*.40*fl+mix(c*c,c,.4)*pu*.35*e;float al=max(q.x*.95,e*.34*smoothstep(0.,.3,g));gl_FragColor=vec4((z+c*c*.10*e)*o,al*o);}`;
// ぱっと光る: 芯・細い光のとげ・四方にのびる線
const LV='uniform float s;varying vec2 u;void main(){u=position.xy;vec4 v=modelViewMatrix*vec4(0.,0.,0.,1.);v.xy+=position.xy*s;v.z+=.6;gl_Position=projectionMatrix*v;}';
const LF=G0+`uniform float t,a;varying vec2 u;void main(){float d=length(u);if(d>1.)discard;float an=atan(u.y,u.x)/6.2832;vec4 n=T(vec2(an*3.+a,.13+t*.05)),m=T(vec2(an*7.+a,.61));float q=1.-t,l=.25+.65*n.r+.35*m.a;float sp=smoothstep(l*q,0.,d)*pow(smoothstep(.40,.92,n.a*.5+m.r*.6),1.5);
 vec2 w=abs(vec2(u.x*cos(.5)-u.y*sin(.5),u.x*sin(.5)+u.y*cos(.5)));float X=smoothstep(.030*(1.-w.x),0.,w.y)*pow(1.-w.x,1.5)+smoothstep(.022*(1.-w.y),0.,w.x)*pow(max(0.,1.-w.y*1.35),1.5);X*=q;float co=exp(-d*d*mix(38.,90.,t))*q,rr=smoothstep(.030,.004,abs(d-(.25+.65*sqrt(t))))*q*q*.55*smoothstep(.3,.6,n.r);
 float al=clamp(co*1.3+sp*.75+X+rr,0.,1.);vec3 z=heat(clamp(.52+co*.6+X*.5+sp*.2,0.,1.));gl_FragColor=vec4(z*al+mix(c*c,c,.5)*exp(-d*d*7.)*.42*q*(1.-smoothstep(.8,1.,d)),al);}`;
// 光の弾: 白い芯・うずまく電気・ゆらぐふち
const OV='varying vec2 u;varying float D;void main(){u=position.xy;vec3 C=(modelMatrix*vec4(0.,0.,0.,1.)).xyz;float S=length(modelMatrix[0].xyz)*2.3;vec4 v=viewMatrix*vec4(C,1.);v.xy+=position.xy*S;gl_Position=projectionMatrix*v;}';
const OF=G0+`uniform float s,o;varying vec2 u;void main(){float d=length(u);if(d>1.)discard;float an=atan(u.y,u.x)/6.2832,lg=log(max(d,.02));vec4 A=T(vec2(an*2.+lg*.22-k*.55+s,lg*.30+k*.65)),B=T(vec2(an*3.-lg*.35+k*.40,lg*.42+k*.9+s));float dk=step(1.5,K)*step(K,2.5);
 float R=.46+.05*sin(k*17.+s),ed=R+.15*(B.r-.5)+.07*(A.a-.5),bd=smoothstep(ed,ed-.10,d),rim=smoothstep(ed-.20,ed-.05,d)*bd,fi=A.g*bd,li=B.g*smoothstep(.86,.38,d)*(1.-bd);float z=sqrt(max(0.,1.-sq(d/R)));
 float cr=.15+.05*A.r,co=smoothstep(cr*1.25,cr*.55,d),gw=exp(-sq(d/.21));vec3 q=heat(mix(.25+.45*A.r*z,.05+.10*A.r,dk));q=mix(q,heat(.72),clamp(fi*1.5+rim*.75*(.5+B.r),0.,1.));q=mix(q,heat(.86),gw*.8);q=mix(q,vec3(1.),co);float al=max(max(bd*.94,clamp(li*1.2,0.,1.)),co);q=mix(q,heat(.7),step(bd,.01)*li);
 float ha=pow(max(0.,1.-d),2.)*.55;gl_FragColor=vec4((q*al+mix(c*c,c,.5)*ha*(1.-al))*o,al*o);}`;
// 炎の玉: 上へちぎれる舌
const PF=G0+`uniform float t,s;varying vec2 u;void main(){vec2 p=u;p.y+=.10;float up=smoothstep(-.2,.9,p.y);vec4 A=T(p*.26+vec2(s,s*1.7-t*.75)),B=T(p*.62+vec2(s*2.+A.r*.10,-t*1.35));p.x+=(A.r-.5)*.55*up;float d=length(p*vec2(1.+.55*up,p.y>0.?.80:1.12));float D=1.-d*1.62+(A.r-.5)*(.55+.7*up)+(B.r-.5)*(.38+.4*up);float al=smoothstep(.02,.17,D);float fi=B.g*smoothstep(.0,.3,D)*smoothstep(.9,.4,D),h=clamp(D*.98+.06+.20*fi+(B.a-.5)*.10,0.,1.);
 float li=T(p*.9+vec2(s,-t*1.9)).b*smoothstep(.95,.5,length(u))*(1.-al);float ha=pow(max(0.,1.-length(u)),2.)*.6;vec3 q=heat(h);al=max(al,li);q=mix(q,heat(.70),step(al,li)*li);gl_FragColor=vec4(q*al+mix(c*c,c,.5)*ha*(1.-al),al);}`;
// つむじ風
const NV='uniform float t;varying float h,f,a0;void main(){vec3 p=position;h=p.y;float r=.30+.70*pow(h,1.3);p.xz*=r;p.x+=sin(h*4.+t*5.)*.16*h;p.z+=cos(h*3.4+t*4.3)*.16*h;a0=atan(position.x,position.z)/6.2832;vec4 v=modelViewMatrix*vec4(p,1.);vec3 n=normalize(normalMatrix*vec3(position.x,-.2,position.z));f=abs(dot(n,normalize(-v.xyz)));gl_Position=projectionMatrix*v;}';
const NF=G0+`uniform float t,s;varying float h,f,a0;void main(){float A=a0*2.+h*.9+t*(1.5+s*.3);vec4 a=T(vec2(A*.5+s,h*.55-t*.35)),b=T(vec2(A+s,h*1.6-t*.6));float ln=smoothstep(.45,.85,a.g+b.g*.6),dn=smoothstep(.40,.72,a.r*.6+b.r*.4+(1.-f)*.25);float al=clamp(dn*.62+ln*.8,0.,1.)*smoothstep(1.,.72,h)*smoothstep(0.,.05,h)*smoothstep(.0,.35,f+.15);gl_FragColor=vec4(heat(clamp(.26+.4*b.r*dn+.45*ln,0.,1.))*al,al*.9);}`;
// 床をひろがる低い光のかべ (とびこえる)
const KV='uniform float H;varying float h,a0;void main(){vec4 w=modelMatrix*vec4(position.x,0.,position.z,1.);w.y=.04+position.y*H;h=position.y;a0=atan(position.x,position.z)/6.2832;gl_Position=projectionMatrix*viewMatrix*w;}';
const KF=G0+`uniform float s;varying float h,a0;void main(){vec4 a=T(vec2(a0*9.+s,h*.35-k*.7)),b=T(vec2(a0*17.,h*.6-k*1.3+s));float tp=.35+.75*a.r,bd=smoothstep(tp,tp-.35,h),ln=smoothstep(.4,.85,a.g+b.g*.5)*bd,ba=smoothstep(.10,.03,h);float al=clamp(bd*.60*(1.-h*.6)+ln+ba,0.,1.);gl_FragColor=vec4(heat(clamp(.34+.3*b.r+.4*ln+.6*ba,0.,1.))*al,al*.85);}`;
// 煙・土けむり・爆発のけむり: 光の当たるもくもく
const DV=`attribute vec4 a,b;uniform float t,L,U,G,Z;varying vec2 u,sc;varying float q,sd,ag,wy;void main(){float ti=max(0.,t*L-b.y),l=b.z;ag=clamp(ti/l,0.,1.);sd=a.w;float D=(1.-exp(-3.2*ti))/3.2;vec3 p=vec3(a.xyz*D);p.y+=U*ti*.5*(1.+b.w)-G*ti*ti;p.y=max(p.y,b.x*.25);vec4 v=modelViewMatrix*vec4(p,1.);float S=b.x*(.35+Z*(1.-exp(-3.*ti)));float r=sd*6.28+ti*(sd-.5)*1.6,x=cos(r),y=sin(r);u=position.xy;sc=vec2(x,y);vec2 of=vec2(u.x*x-u.y*y,u.x*y+u.y*x)*S;v.xy+=of;wy=((modelMatrix*vec4(p,1.)).y+dot(viewMatrix[1].xy,of))/(b.x*.45);q=t*L<b.y?0.:1.;gl_Position=q*projectionMatrix*v;}`;
const DF=G0+`uniform vec3 c2;uniform float H,o;varying vec2 u,sc;varying float q,sd,ag,wy;void main(){float r=dot(u,u);if(r>1.||ag>=1.)discard;vec2 w=u*.23+vec2(sd*7.3,sd*3.1),z=(T(w*.8+ag*.10).rg-.5)*.07;vec4 A=T(w+z+vec2(0.,-ag*.06)),B=T(w*2.7+z*2.+sd);float D=A.r*.62+B.r*.26+B.a*.16-r*.50,th=.16+.50*ag*ag;float al=smoothstep(th,th+.24,D);if(al<.004)discard;
 vec2 l=vec2(sc.x*-.45+sc.y*.85,sc.y*.45+sc.x*.85)*.035;vec4 E=T(w+z+l+vec2(0.,-ag*.06));float sh=clamp(.55+(A.r-E.r)*2.6+(B.a-.5)*.25,0.,1.);vec3 col=mix(c2*.42,c2*1.12,sh);float ho=H*(1.-smoothstep(.05,.62,ag))*smoothstep(.10,.55,D-ag*.35);ho=smoothstep(.12,.55,ho);col=mix(col,heat(clamp((D*1.25-ag*.75+.20*H)*(.35+.65*ho),0.,1.)),ho);
 al*=o*(1.-smoothstep(.55,1.,ag))*smoothstep(0.,1.,wy);gl_FragColor=vec4(col*al,al);}`;
// 爆発のまく
const BV='varying vec3 P;varying float f;void main(){P=position;vec4 v=modelViewMatrix*vec4(position,1.);f=abs(dot(normalize(normalMatrix*position),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}';
const BF=G0+`uniform float t,s;varying vec3 P;varying float f;void main(){vec2 w=vec2(atan(P.x,P.z)/6.2832*3.,P.y*.55);vec4 A=T(w+vec2(s,-t*.35)),B=T(w*2.3+vec2(t*.2,s));float e=pow(1.-clamp(f,0.,1.),2.6),fi=max(A.g,B.g*.6),er=smoothstep(t*1.2-.35,t*1.2,A.r*.7+B.a*.3),q=1.-t;float al=clamp(e*1.1+fi*(.30+.7*e),0.,1.)*er*q;gl_FragColor=vec4(heat(clamp(.35+.55*e+.4*fi,0.,1.))*al,al*.85);}`;
// 岩・黒曜石: 割れ目が光る
const IV=`attribute vec3 e;varying vec3 vE,vP,vN,vV;varying float vY;uniform float uG;void main(){mat4 I=mat4(1.);
#ifdef USE_INSTANCING
I=instanceMatrix;
#endif
vec3 s2=vec3(dot(I[0].xyz,I[0].xyz),dot(I[1].xyz,I[1].xyz),dot(I[2].xyz,I[2].xyz));float S=fract(I[3].x*7.31+I[3].z*3.17);float g=clamp((uG-length(I[3].xz)*.035-S*.03)/.10,0.,1.);g=g<1.?g*(2.-g)*1.07:1.;vec3 p=position;p.y*=g;p.xz*=mix(.45,1.,g);vec4 w=modelMatrix*I*vec4(p,1.);vP=position*sqrt(s2)*length(modelMatrix[0].xyz)+S*9.;vN=mat3(modelMatrix)*(mat3(I)*(normal/s2));vV=cameraPosition-w.xyz;vY=w.y;vE=e;gl_Position=projectionMatrix*viewMatrix*w;}`;
const QF=G0+`uniform float uO,hot;uniform vec3 b;varying vec3 vE,vP,vN,vV;varying float vY;vec4 T3(vec3 p,vec3 w){return T(p.zy)*w.x+T(p.xz)*w.y+T(p.xy)*w.z;}void main(){vec3 n=normalize(vN),v=normalize(vV);if(dot(n,v)<0.)n=-n;vec3 w=n*n;vec4 A=T3(vP*.16,w),B=T3(vP*.55,w);n=normalize(n+(vec3(B.r,B.a,A.r)-.5)*.55);float m=min(min(vE.x,vE.y),vE.z),ed=1.-smoothstep(0.,fwidth(m)*1.2+.010,m);
 float li=.30+.62*max(0.,dot(n,normalize(vec3(-.45,.75,.5))))+.16*max(0.,n.y);vec3 q=b*(.55+.75*A.r+.35*(B.a-.5))*li;float sp=pow(max(0.,dot(reflect(-v,n),normalize(vec3(-.45,.75,.5)))),26.);q+=sp*.35+ed*.13*(b+.25);
 float cr=smoothstep(.42,.85,A.g)+smoothstep(.55,.95,B.g)*.35,fl=.65+.5*sin(k*3.+A.r*9.);q=mix(q,heat(clamp(.45+.5*cr*fl,0.,1.)),clamp(cr*hot,0.,1.));q+=c*hot*(.22*smoothstep(1.3,0.,vY)+.18*pow(1.-max(0.,dot(n,v)),3.));gl_FragColor=vec4(q*uO,uO);}`;
// 剣: 金属の映りこみ・はけ目・文字の光・消えぎわの火の粉
const XV='attribute float mt,ex;varying vec3 P,Nw,E;varying float M,X;void main(){P=position;M=mt;X=ex;Nw=mat3(modelMatrix)*normal;vec4 w=modelMatrix*vec4(position,1.);E=cameraPosition-w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';
const XF=G0+SIG+`uniform float D,s,hot;uniform vec3 b;varying vec3 P,Nw,E;varying float M,X;void main(){vec3 n=normalize(Nw),e=normalize(E);if(dot(n,e)<0.)n=-n;float ds=T(vec2(P.x*.45+s,P.y*.22)).r*.75+T(P.xy*1.3).a*.25;float dc=ds-D*1.25+.12;if(dc<0.)discard;
 vec4 A=T(vec2(P.x*.55,P.y*.05+s)),B=T(vec2(P.x*.35+P.z,P.y*.30));n=normalize(n+vec3(A.a-.5,(B.a-.5)*.3,A.r-.5)*.10);vec3 r=reflect(-e,n);float up=r.y+(A.r-.5)*.18;
 vec3 en=mix(vec3(.10,.09,.15),vec3(.42,.42,.55),smoothstep(-.7,.05,up));en=mix(en,vec3(1.05,1.02,1.08),smoothstep(.12,.34,up)*(1.-smoothstep(.45,.75,up)*.55));en+=pow(max(0.,dot(r,normalize(vec3(-.4,.55,.72)))),42.)*1.5;float fr=pow(1.-max(0.,dot(n,e)),4.);
 bool bl=M<.5,go=M>.5&&M<1.5,gr=M>1.5&&M<2.5;vec3 bs=bl?mix(b*1.25,vec3(.86,.88,.96),.16):go?vec3(1.,.74,.36):gr?b*.45+vec3(.05,.02,.04):c;vec3 q=bs*en*(bl?1.05:1.)+bs*.12+fr*.35*mix(c,vec3(1.),.5);
 if(bl){float da=sin((A.r*3.+B.r*5.+P.y*2.)*9.);q*=.94+.06*da;q=mix(q,vec3(1.),smoothstep(.80,.97,X)*.85);q+=c*smoothstep(.45,1.,X)*.42+c*fr*.5;
  float fx=P.x/.052,cy=(P.y-.34)*7.2,id=floor(cy);if(abs(fx)<1.4&&P.y>.40&&P.y<1.98){float g=gly(vec2(fx*.9,(fract(cy)-.5)*2.5),id+floor(s*9.)),pw=.60+.40*sin(k*5.-P.y*4.);q=mix(q*.55,heat(.92),(1.-smoothstep(.10,.24,g))*pw);q+=c*exp(-g*5.)*.55*pw;}
  q+=heat(.75)*hot*exp(-P.y*3.4)*(.6+.6*B.r);}
 else if(go)q*=.80+.35*B.r+.25*smoothstep(.45,.8,A.g);else if(gr)q*=.7+.5*step(.5,fract(P.y*13.+P.x*2.));else{q=mix(heat(.40),heat(.95),pow(max(0.,dot(n,e)),3.)*.65+.35*en.g*.6);}
 q=mix(heat(.96),q,smoothstep(0.,.075,dc+(1.-step(.001,D))));gl_FragColor=vec4(q,1.);}`;
// 火花: 飛ぶ向きにのびる, 白→色→暗い色と 冷めていく
const YV='attribute vec3 iP,iV,iC;attribute vec2 iS;uniform vec2 px;varying vec2 u;varying vec3 col;varying float a,z,B;void main(){a=iS.y;col=iC;vec4 v=viewMatrix*vec4(iP,1.);vec3 d3=(viewMatrix*vec4(iV,0.)).xyz;vec2 d=d3.xy-v.xy*(d3.z/v.z);float sp=length(d),S=iS.x;if(S<=0.||a<=0.){gl_Position=vec4(9.,9.,9.,1.);return;}vec2 e=sp>.05?d/sp:vec2(0.,1.);float w=max(S*.15,-v.z*px.x*1.6),l=min(sp*.050,1.9);z=smoothstep(.10,.55,l/w*.1+.0);B=1.-smoothstep(1.2,3.5,l/w);float ww=w*mix(1.9,4.2,B),ll=mix(l+w,ww,B);u=position.xy;v.xy+=e*(u.y*ll-(1.-B)*l*.8)+vec2(e.y,-e.x)*u.x*ww;gl_Position=projectionMatrix*v;}';
const YF='uniform float k;varying vec2 u;varying vec3 col;varying float a,z,B;void main(){float x=abs(u.x),y=u.y;vec3 hc=mix(col*col*.7,mix(col,vec3(1.),.72),smoothstep(.35,1.,a)*smoothstep(.75,.0,x*2.2));float q,g;{float tp=smoothstep(-1.,.55,y)*smoothstep(1.,.75,y),xx=x/max(.08,tp);q=smoothstep(.42,.12,xx)*step(xx,1.);g=pow(max(0.,1.-xx),2.)*.45*tp;}if(B>.5){float d=length(u);float st=smoothstep(.060*(1.-abs(u.y)),0.,x)*pow(1.-abs(u.y),2.)+smoothstep(.060*(1.-x),0.,abs(u.y))*pow(1.-x,2.);q=smoothstep(.20,.09,d)+st*.75;g=pow(max(0.,1.-d),3.)*.55;}float o=smoothstep(0.,.30,a);q=min(q,1.)*o;gl_FragColor=vec4(hc*q+col*g*o,q*.85);}';

// ---- 剣の形: 刃(みぞ・段つき)・つば・にぎり・宝石
let SW=null;function swordGeo(){if(SW)return SW;const P=[],M=[],X=[],tri=(a,b,c,m)=>{for(const p of[a,b,c]){P.push(p[0],p[1],p[2]);M.push(m);X.push(p[3]||0)}},loft=(R,m,cap=1)=>{for(let j=0;j<R.length-1;j++){const A=R[j],B=R[j+1],n=A.length;for(let i=0;i<n;i++){const k=(i+1)%n;tri(A[i],B[i],B[k],m);tri(A[i],B[k],A[k],m)}}if(cap)for(const [A,f] of[[R[0],0],[R[R.length-1],1]])for(let i=1;i<A.length-1;i++)f?tri(A[0],A[i],A[i+1],m):tri(A[0],A[i+1],A[i],m)};
  const sec=(y,w,d,f)=>[[w,y,0,1],[w*.72,y,d*.62,.55],[f,y,d,.1],[f*.55,y,d*.42,0],[-f*.55,y,d*.42,0],[-f,y,d,.1],[-w*.72,y,d*.62,.55],[-w,y,0,1],[-w*.72,y,-d*.62,.55],[-f,y,-d,.1],[-f*.55,y,-d*.42,0],[f*.55,y,-d*.42,0],[f,y,-d,.1],[w*.72,y,-d*.62,.55]],B=[];
  for(let i=0;i<=26;i++){const t=i/26,y=t*2.30,w=y<.5?.004+.200*Math.pow(y/.5,.72):.204-.045*Math.sin((y-.5)/1.8*PI)+.012*(y-.5),d=.010+.036*Math.min(1,y/.45),f=Math.min(w*.6,.060)*(y<.36?Math.max(.05,(y-.12)/.24):1);B.push(sec(y,w,d,f))}loft(B,0);
  // 根もとの返し刃
  for(const s of[-1,1])loft([0,.35,.7,1].map(t=>{const x=s*(.19+.13*Math.sin(t*PI*.5)),y=2.24-.34*t+.10*t*t,w=.052*(1-t)+.002,d=.026*(1-t)+.002;return[[x-s*.02,y+w*1.7,0,.2],[x,y,d,.4],[x+s*.01,y-w*1.3,0,1],[x,y,-d,.4]]}),0);
  // つば: 翼の形に3枚ずつ
  const arm=(s,L,h,w,ph,z=0)=>loft(Array.from({length:12},(_,i)=>{const t=i/11,x=s*(.05+L*t),y=2.40+ph+h*Math.sin(t*2.2)-.10*t*t,q=w*Math.pow(1-t,.65)*(1+.25*Math.sin(t*9))+.003,d=.055*(1-t*.8)+.004;return[[x,y+q,z],[x+s*q*.3,y+q*.3,z+d],[x+s*q*.2,y-q*.7,z+d*.6],[x,y-q,z],[x+s*q*.2,y-q*.7,z-d*.6],[x+s*q*.3,y+q*.3,z-d]]}),1);
  for(const s of[-1,1]){arm(s,.66,-.20,.075,.00);arm(s,.50,-.02,.055,.075);arm(s,.34,.12,.042,.14)}
  const ring=(y,r,n=10,sx=1,sz=1)=>Array.from({length:n},(_,i)=>[Math.cos(-i/n*2*PI)*r*sx,y,Math.sin(-i/n*2*PI)*r*sz]);
  loft([ring(2.26,.05),ring(2.31,.115,10,1,.75),ring(2.46,.13,10,1,.75),ring(2.54,.075)],1);loft([ring(2.54,.052),ring(2.66,.060),ring(2.80,.055),ring(2.95,.048)],2);
  for(const y of[2.555,2.74,2.93])loft([ring(y-.012,.066),ring(y,.074),ring(y+.012,.066)],1);loft([ring(2.95,.05),ring(2.99,.085),ring(3.05,.095),ring(3.11,.06),ring(3.22,.004)],1);
  // 宝石
  for(const z of[-1,1]){const o=(y,r,q)=>Array.from({length:8},(_,i)=>[Math.cos(i/8*2*PI)*r,y+Math.sin(i/8*2*PI)*r*1.25,z*q]);const a=o(2.385,.082,.095),b=o(2.385,.050,.135),c=[0,2.385,z*.142];for(let i=0;i<8;i++){const k=(i+1)%8;tri(a[i],a[k],b[k],3);tri(a[i],b[k],b[i],3);tri(b[i],b[k],c,3)}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('mt',new THREE.Float32BufferAttribute(M,1));g.setAttribute('ex',new THREE.Float32BufferAttribute(X,1));g.computeVertexNormals();return SW=g}

export function hikari(FX){const Q=FX.prototype;
  // 材質の使い回し (毎回作ると カクつく)
  const VSF={ray:[RV,RF],thin:[RV,TF],col:[RV,CF],streak:[PV,SF],arc:[PV,AF],wave:[PV,WF],sig:[PV,MF],lens:[LV,LF],orb:[OV,OF],fire:[OV,PF],tor:[NV,NF],wall:[KV,KF],puff:[DV,DF],bub:[BV,BF],rock:[IV,QF],sword:[XV,XF],zan:[ZV,ZF],kiru:[XV2,XF2]},opaque={rock:1,sword:1};
  Q.hm=function(key,c,u={}){this.fp=this.fp||{};const L=this.fp[key]||(this.fp[key]=[]);let m=L.pop();if(!m){const o=opaque[key];m=new THREE.ShaderMaterial({transparent:!o||key==='rock',depthWrite:!!o,side:2,depthTest:key!=='lens'&&key!=='kiru',blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{N:{value:noiseTex()},k:this.clk,K:{value:0},c:{value:new THREE.Color()}},vertexShader:VSF[key][0],fragmentShader:VSF[key][1]});m.userData.fp=key}
    const U=m.uniforms;U.c.value.set(c);U.K.value=kind(c);for(const n in u){const v=u[n];if(U[n])U[n].value=v&&v.isColor&&U[n].value.copy?U[n].value.copy(v):v;else U[n]={value:v}}return m};
  const MS=(g,m,o=0)=>{const e=new THREE.Mesh(g,m);e.userData.own=o;e.frustumCulled=false;return e};
  Q.initH=function(){noiseTex();const N=this.N,g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(2,2);g.index=q.index;g.setAttribute('position',q.attributes.position);const A=(n,a,k)=>g.setAttribute(n,new THREE.InstancedBufferAttribute(a,k).setUsage(THREE.DynamicDrawUsage));A('iP',this.pp,3);A('iV',this.pv,3);A('iC',this.pc,3);A('iS',this.pz,2);g.instanceCount=N;
    this.pm=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{k:this.clk,px:{value:new THREE.Vector2(.0011,0)},h:{value:700}},vertexShader:YV,fragmentShader:YF});const m=new THREE.Mesh(g,this.pm);m.frustumCulled=false;m.renderOrder=5;this.s.add(m);this.pts=m;this.gL=new THREE.PlaneGeometry(2,1).rotateX(PI/2).translate(0,0,.5);this.gQ=new THREE.PlaneGeometry(2,2);this.gG=this.gG||new THREE.IcosahedronGeometry(1,30);this.gg=new THREE.IcosahedronGeometry(1,12)};
  // 先に1回だけ描いて, 戦いの途中で止まらないようにする
  Q.warm=function(render){if(this.wd)return;this.wd=1;const v=new V(0,1,0),u=new V(3,1,0),c='#a050ff';this.line(v,u,{c,w:.5});this.line(v,u,{c,w:.1});this.pillar(v,{c});this.slash(v,0,{c});this.slash(v,0,{c,z:[0,1,0]});this.ring(v,{c});this.flash(v,{c});this.flash(v,{c,x:[1,0,0]});this.puff(v,{c});this.chips(v,{c});this.sigil(v,{c});this.fallsword(v,{c,d:0,T:.01});this.nova(v,{r:4,c});this.crackle(v,{});this.feathers(v,{n:3});this.bolt(v,{});for(const m of [this.orbM(c),this.torM(c),this.wallM(c),this.fireball(c)])this.add(m,1);this.update(1/60);this.update(1/60);for(const i of this.items)i.m.visible=true;render();this.clear()};
  // ---- ビーム
  Q.rayM=function(c='#fff',{soft=0,W=1.9,thin=0}={}){return MS(this.gL,this.hm(thin?'thin':'ray',c,{t:0,h:1,a:1,s:rnd(9),sf:soft,W0:W*(thin?1:1.75)}))};
  Q.streak=function(a,b,{c='#fff',w=1,life=.4}={}){const L=a.distanceTo(b)/2,m=MS(this.gR,this.hm('streak',c,{t:0,L,s:rnd(9)}));m.position.set((a.x+b.x)/2,.05,(a.z+b.z)/2);m.rotation.y=Math.atan2(b.x-a.x,b.z-a.z);m.scale.set(w,1,L);this.add(m,life,k=>{m.material.uniforms.t.value=k})};
  Q.line=function(a,b,{c='#fff',w=.2,life=.35}={}){const L=a.distanceTo(b),big=w>=.24&&life<1.2,m=this.rayM(c,{thin:!big,W:big?1.9:2.6}),U=m.material.uniforms;m.position.copy(a);m.lookAt(b);const nm=Math.min(60,L*2.2);
    this.add(m,life,k=>{const T=k*life,q=Math.max(.02,w*1.5*(big?(T<.10?.35+.95*Math.sin(Math.min(1,T/.10)*PI*.62):1)*(1-k*k*.75):1));m.scale.set(q,q,L);U.t.value=k<.35?0:(k-.35)/.65;U.h.value=big?Math.min(1,(T+.012)/.075):1});if(!big)return;
    const low=a.y<2.4&&b.y<2.4;if(low)this.streak(a,b,{c,w:w*5,life:life*1.3});const d=b.clone().sub(a),n=d.clone().normalize();this.flash(a,{r:w*2.6,c,life:.2});this.flash(b,{r:w*3.6,c,life:.26});
    if(L>3)for(let i=0;i<(w>.5?2:1);i++){const o=()=>new V(rnd(-w,w)*.5,rnd(-w,w)*.5,rnd(-w,w)*.5);this.zap(a.clone().add(o()),b.clone().add(o()),{c,w:.030+.02*w,life:Math.min(.4,life*.9),br:4,j:.022})}
    this.burst(14+w*14|0,b,{c,v:9+w*6,up:4,g:-14,life:.55,size:.42,dir:{x:-n.x*3,y:0,z:-n.z*3}});this.puff({x:b.x,y:Math.max(.1,b.y-.4),z:b.z},{n:5,c,r:w*1.3,size:w*1.5,v:3,hot:.8,life:.6});
    for(let i=0;i<nm;i++){const u=rnd();this.burst(1,{x:a.x+d.x*u,y:a.y+d.y*u,z:a.z+d.z*u},{c,v:2.6,up:low?1.8:.4,g:i%3?-3:0,life:.5,size:.26+w*.10,spread:w*.45,dir:{x:n.x*7,y:n.y*7,z:n.z*7}})}};
  // ---- 光・炎の柱
  Q.pillar=function(p,{r=1.2,h=9,c='#ffd98a',life=.55}={}){const m=MS(this.gL,this.hm('col',c,{t:0,h:0,a:1,s:rnd(9),W0:1.95,Y0:h/r})),U=m.material.uniforms,K=U.K.value;m.position.set(p.x,-.05,p.z);m.rotation.x=-PI/2;this.add(m,life,k=>{const T=k*life,g=Math.min(1,T/.11);m.scale.set(r*(1+.18*Math.exp(-T*14)),1,h);U.t.value=k;U.h.value=1-(1-g)**2});
    this.glow(p,{r:r*2.4,c,life});this.ring({x:p.x,y:0,z:p.z},{r:r*2.2,c,life:Math.min(.45,life),w:.5});const n=Math.min(14,4+r*5|0);this.burst(n,{x:p.x,y:.3,z:p.z},{c,v:2.2,up:K===1?7:9,g:K===1?1:-3,life:Math.max(.5,life*1.1),size:.34,spread:r*.55});if(r>.9&&K!==3)this.puff({x:p.x,y:.1,z:p.z},{n:K===1?6:4,c,r:r*.7,size:r*.95,v:r*2.2,up:.8,hot:K===1?1:.35,life:Math.max(.55,life)})};
  // ---- 斬撃
  // z=[切る面の向き] の時は 三日月(アストラル)。出る速さは いつも同じ(.05秒), 消える時間だけ life で変わる
  Q.zan=function(p,yaw,{r=2.6,c='#ffe2a0',life=.4,ang=2.7,w=.36,z,up=.72,bi=1.05,sp=1}={}){this.gZ=this.gZ||new THREE.PlaneGeometry(1,1,56,5);const m=MS(this.gZ,this.hm('zan',c,{t:0,h:0,r,w,A:ang,bi:r*bi,s:rnd(9)})),U=m.material.uniforms,y=new V(...z).normalize(),q=new V(0,0,1).addScaledVector(y,-y.z).normalize(),q0=q.clone(),x=new V().crossVectors(y,q);q.multiplyScalar(Math.cos(up)).addScaledVector(y,Math.sin(up)*(y.y<0?-1:1)).normalize();y.crossVectors(q,x);   // 切る向き(x)は そのままに, 面だけ 上へ起こす。真横から見えて 線になるのを ふせぐ
    m.renderOrder=4;m.position.copy(p).add(q0.sub(q).multiplyScalar(r*.62).applyAxisAngle(new V(0,1,0),yaw));m.position.y=Math.max(m.position.y,.35);
    m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,q)).premultiply(new THREE.Quaternion().setFromAxisAngle(new V(0,1,0),yaw));m.updateMatrix();const o=new V(),d=new V(),N=Math.round((w>.4?16:9)*sp);let j=0;
    this.add(m,life+.05,k=>{const T=k*(life+.05),h=1-(1-Math.min(1,T/.05))**2.2;U.h.value=h;U.t.value=Math.max(0,(T-.05)/life);while(j<N&&h>=(j+1)/N){const b=((j+.5)/N-.5)*ang*.86;o.set(Math.sin(b)*r*.98,0,Math.cos(b)*r*.98).applyMatrix4(m.matrix);d.set(Math.cos(b)+Math.sin(b)*.5,0,-Math.sin(b)+Math.cos(b)*.5).transformDirection(m.matrix);this.burst(1,o,{c,v:1.4,up:.5,g:-5,life:.42,size:.30,spread:.06,dir:{x:d.x*7,y:d.y*7,z:d.z*7}});j++}})};
  Q.slash=function(p,yaw,{r=2.4,c='#ffe2a0',tilt=0,life=.24,ang=2.6,w=.42,flip=false,pitch=0,n=null,z=null,up=.72,bi=1.05,sp=1}={}){if(z&&z.length===3)return this.zan(p,yaw,{r,c,life,ang,w,z,up,bi,sp});if(n)flip=false;w=Math.min(.62,w*1.15);const g=new THREE.RingGeometry(r*(1-w),r*1.02,48,1,-ang/2,ang).rotateX(-PI/2).rotateY(-PI/2),m=MS(g,this.hm('arc',c,{t:0,r,w,f:flip?1:0,A:ang,s:rnd(9)}),1);m.position.copy(p);
    if(n){const y=new V(...n).normalize(),z=new V(0,0,1).addScaledVector(y,-y.z).normalize(),x=new V().crossVectors(y,z);m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z)).premultiply(new THREE.Quaternion().setFromAxisAngle(new V(0,1,0),yaw))}else m.rotation.set(pitch,yaw,tilt,'YXZ');
    m.updateMatrix();const o=new V(),tg=new V();let j=0;const N=Math.min(10,4+r*1.6|0);this.add(m,life*1.15,k=>{m.material.uniforms.t.value=k;while(j<N&&k*1.95>j/N){let b=(j+.5)/N-.5;if(flip)b=-b;b*=ang;o.set(Math.sin(b)*r*.97,0,Math.cos(b)*r*.97).applyMatrix4(m.matrix);tg.set(Math.cos(b),0,-Math.sin(b)).multiplyScalar(flip?-1:1).transformDirection(m.matrix);this.burst(1,o,{c,v:1.6,up:.3,g:-3,life:.32,size:.26,spread:.04,dir:{x:tg.x*9,y:tg.y*9,z:tg.z*9}});j++}})};
  // ---- 衝撃波・ひかり
  Q.ring=function(p,{r=5,c='#fff',life=.5,w=.18,r0=0,y=.06}={}){if((this.busy||0)>.5&&y<.5&&!(p.y>.5)){w*=.45;life*=.6}   // 予兆が出ている間は 地面の飾りの輪を ひかえめに
    const m=MS(this.gR,this.hm('wave',c,{t:0,w:Math.min(.55,w),s:rnd(9)}));m.position.set(p.x,y+(p.y>.5?p.y:0),p.z);m.rotation.y=rnd(6.28);this.add(m,life*1.15,k=>{m.scale.setScalar(Math.max(.01,r0+(r*1.05-r0)*(1-(1-k)**3)));m.material.uniforms.t.value=k})};
  // x=[切った向き] の時は 交差する光の筋。x2=あとの2本の長さ(0〜1)
  Q.kiru=function(p,{r=1.4,c='#ffe2a0',life=.26,x,x2=.4}={}){const m=MS(this.gQ,this.hm('kiru',c,{t:0,S:.1,x2,wd:Math.min(.09,.13/r),q:rnd(-.35,.35),D:new V(...x)})),U=m.material.uniforms;m.renderOrder=7;m.position.copy(p);this.add(m,life,k=>{const T=k*life;U.S.value=r*(.25+.75*(1-(1-Math.min(1,T/.045))**3))*(1+.12*k);U.t.value=Math.max(0,(T-.045)/(life-.045))})};
  Q.flash=function(p,{r=2,c='#fff',life=.18,x=null,x2=.4}={}){if(x&&x.length===3)return this.kiru(p,{r,c,life,x,x2});const m=MS(this.gQ,this.hm('lens',c,{t:0,a:rnd(9),s:1}));m.renderOrder=7;m.position.copy(p);this.add(m,life*1.5,k=>{m.material.uniforms.t.value=k;m.material.uniforms.s.value=r*(1.25+.55*k)})};
  // ---- 煙
  Q.puff=function(p,{n=6,c='#ffb070',c2=null,r=.6,v=3,up=1,size=1,hot=0,life=.9,g=0,grow=.95,o=.9,flat=0}={}){const q=new THREE.InstancedBufferGeometry(),A=new Float32Array(n*4),B=new Float32Array(n*4);q.index=this.gQ.index;q.setAttribute('position',this.gQ.attributes.position);for(let i=0;i<n;i++){const a=i/n*6.283+rnd(.8),s=v*rnd(.45,1.15),e=flat?rnd(.05,.25):rnd(.1,.9);A.set([Math.sin(a)*s*Math.sqrt(1-e*e*.8)*1.6,e*s*(flat?.6:1.2),Math.cos(a)*s*Math.sqrt(1-e*e*.8)*1.6,rnd()],i*4);B.set([size*rnd(.7,1.25),rnd(.05),life*rnd(.6,1),rnd()],i*4)}
    q.setAttribute('a',new THREE.InstancedBufferAttribute(A,4));q.setAttribute('b',new THREE.InstancedBufferAttribute(B,4));q.instanceCount=n;const k=new THREE.Color(c),K=kind(c),d=c2?new THREE.Color(c2):K===2?k.clone().multiplyScalar(.13).add(new THREE.Color(.05,.03,.07)):K===1?new THREE.Color('#3b2c30'):k.clone().lerp(new THREE.Color('#cfc8d8'),.6);const m=MS(q,this.hm('puff',c,{c2:d,t:0,L:life+.05,U:up,G:g,Z:grow,H:hot,o}),1);m.position.set(p.x,p.y||0,p.z);m.renderOrder=3;this.add(m,life+.05,t=>{m.material.uniforms.t.value=t})};
  // ---- 飛びちる石
  Q.chips=function(p,{n=8,c='#ff8a3a',b='#5b5262',r=.4,v=7,up=7,s=.22,life=.95,hot=.5}={}){const G=iceGeo().sh,M=this.hm('rock',c,{uO:1,uG:99,hot,b:new THREE.Color(b)}),I=new THREE.InstancedMesh(G,M,n),o=new THREE.Object3D(),A=Array.from({length:n},(_,i)=>{const a=i/n*6.283+rnd(.6),w=v*rnd(.4,1);return{x:Math.sin(a)*r,z:Math.cos(a)*r,vx:Math.sin(a)*w,vz:Math.cos(a)*w,vy:up*rnd(.5,1.1),s:s*rnd(.5,1.3),a:rnd(6),b:rnd(-9,9),c:rnd(-9,9)}});I.userData.own=0;I.frustumCulled=false;I.position.set(p.x,p.y||0,p.z);
    this.add(I,life,k=>{const t=k*life;A.forEach((q,i)=>{const T=(q.vy+Math.sqrt(q.vy*q.vy))/19,u=Math.min(t,T);o.position.set(q.x+q.vx*u,Math.max(.03,.1+q.vy*u-9.5*u*u),q.z+q.vz*u);o.rotation.set(q.a+q.b*u,q.c*u,q.a);const z=q.s*(k>.75?(1-k)*4:1);o.scale.set(z,z,z);o.updateMatrix();I.setMatrixAt(i,o.matrix)});I.instanceMatrix.needsUpdate=true})};
  // ---- ワープ: 光にほどけて消え, 出る所には先に魔法陣が開く。a=消える所(なければ出るだけ) b=出る所
  Q.later=function(t,f){let e=0;this.add(new THREE.Group(),t+.04,k=>{if(!e&&k*(t+.04)>=t){e=1;f()}})};
  Q.warp=function(a,b,{c='#a050ff',h=4,r=1.4}={}){if(a){const x=a.x,z=a.z,m=h*.5;this.sigil({x,z},{r:r*1.7,c,life:.55,inn:.08,spin:-7});this.pillar({x,z},{r:r*.75,h:h*1.9,c,life:.34});this.flash({x,y:m,z},{r:h*.42,c,life:.16});
      for(let i=0;i<7;i++){const t=rnd(6.28),d=r*rnd(.2,1);this.line(new V(x+Math.sin(t)*d,rnd(.1,h*.3),z+Math.cos(t)*d),new V(x+Math.sin(t)*d*.4,h*rnd(1.1,1.8),z+Math.cos(t)*d*.4),{c,w:rnd(.05,.12),life:rnd(.18,.34)})}
      for(let i=0;i<44;i++){const t=rnd(6.28),d=r*rnd(.1,.9),y=rnd(.1,h);this.burst(1,{x:x+Math.sin(t)*d,y,z:z+Math.cos(t)*d},{c,v:.6,up:rnd(1,5),g:1.5,life:rnd(.4,.9),size:rnd(.25,.5),dir:{x:Math.cos(t)*3,y:0,z:-Math.sin(t)*3}})}this.puff({x,y:.2,z},{n:6,c,size:r*.9,v:1.6,up:2.4,hot:.35,life:.7})}
    const x=b.x,z=b.z;if(a){const d=Math.hypot(x-a.x,z-a.z);if(d>1.5)this.zap(new V(a.x,h*.45,a.z),new V(x,h*.45,z),{c,w:.05,life:.22,br:3,j:.06})}
    this.sigil({x,z},{r:r*2,c,life:.85,inn:.13,spin:6});this.later(a?.13:.05,()=>{this.flash({x,y:h*.5,z},{r:h*.6,c,life:.2});this.pillar({x,z},{r:r*.95,h:h*2.1,c,life:.42});this.ring({x,y:0,z},{r:r*3.2,c,life:.42,w:.34});this.burst(30,{x,y:h*.45,z},{c,v:8,up:2.5,g:-6,life:.6,size:.42,spread:r*.5});this.puff({x,y:.1,z},{n:7,c,size:r*.8,v:r*3,up:.4,life:.6,flat:1,o:.75});for(let i=0;i<3;i++){const t=rnd(6.28);this.zap(new V(x,h*rnd(.2,.8),z),new V(x+Math.sin(t)*r*1.6,.1,z+Math.cos(t)*r*1.6),{c,w:.035,life:.24,br:2})}})};
  // ---- 床からつき出る岩のとげ
  Q.stoneSpikes=function(p,{n=7,r=2,h=2.4,c='#8fe3ff',life=.9}={}){const W=new THREE.Group(),S=iceGeo().S,M=this.hm('rock',c,{uO:1,uG:0,hot:.95,b:new THREE.Color(c).lerp(new THREE.Color('#38303e'),.86)}),I=S.map((g,k)=>new THREE.InstancedMesh(g,M,Math.max(1,Math.ceil((n-k)/4)))),o=new THREE.Object3D(),C=[0,0,0,0];
    for(let i=0;i<Math.max(n,4);i++){const a=i/n*6.283*1.62+rnd(.5),q=Math.sqrt((i+.4)/n)*r*.82,s=(1.18-.58*q/r)*rnd(.7,1.2),w=(.25*s+.09)*rnd(.85,1.25)*Math.min(1.5,Math.max(.7,r*.5)),k=i%4;if(C[k]>=I[k].count)continue;o.position.set(Math.cos(a)*q,-.06,Math.sin(a)*q);o.rotation.set(Math.sin(a)*.42*q/r,rnd(6.28),-Math.cos(a)*.42*q/r);o.scale.set(w,h*s,w);o.updateMatrix();I[k].setMatrixAt(C[k]++,o.matrix)}
    I.forEach((m,k)=>{m.count=C[k];m.userData.own=0;m.frustumCulled=false;W.add(m)});W.position.set(p.x,0,p.z);let e=0;const end=Math.max(.2,life-.18);this.add(W,life,k=>{const t=k*life;M.uniforms.uG.value=t;if(t>=end&&!e){e=1;W.visible=false;this.chips(p,{n:14,c,r:r*.6,v:4,up:4.5,s:.24});this.puff(p,{n:6,c,r,size:r*.55,v:2,up:.6,life:.7,o:.75})}});
    this.crackle(p,{r:r*1.5,life:life+.8,g:c});this.chips(p,{n:Math.min(12,n+3),c,r:r*.4,v:5,up:6,s:.16});this.puff(p,{n:7,c2:'#a89c96',c,r,size:r*.6,v:r*2.2,up:.5,life:.8,flat:1,o:.8});this.burst(Math.min(16,n+5),{x:p.x,y:.3,z:p.z},{c,v:5,up:6,g:-13,life:.6,size:.32,spread:r*.4})};
  const sp0=Q.spikes;Q.spikes=function(p,o={}){return o.ice?sp0.call(this,p,o):this.stoneSpikes(p,o)};
  // ---- 魔法陣
  Q.sigil=function(p,{r=3,c='#ff3348',life=1,y=.07,n=0,tilt=0,spin=1,inn=.28}={}){const m=MS(this.gR,this.hm('sig',c,{t:0,g:0,A:0,s:rnd(9),n:n||[5,6,7,8][rnd(4)|0],o:1})),U=m.material.uniforms,a0=rnd(6);m.position.set(p.x,y,p.z);m.rotation.x=tilt;m.renderOrder=1;this.add(m,life,k=>{const t=k*life,q=Math.min(1,t/inn);U.g.value=1-(1-q)**2;U.A.value=a0+t*spin;U.o.value=Math.min(1,(1-k)*life/.25)*(y<1?1-.72*(this.busy||0):1);m.scale.setScalar(r*(.86+.14*(1-(1-q)**3)))});return m};
  Q.seal=function({x=0,z=0},{r=20,c='#ff7a2a',life=2.4}={}){this.sigil({x,z},{r,c,life,inn:.55,spin:.7,n:8});this.sigil({x,z},{r:r*.42,c,life:life*.92,y:.10,inn:.4,spin:-1.6,n:6});for(let i=0;i<8;i++){const a=i*PI/4;this.pillar({x:x+Math.sin(a)*r*.93,z:z+Math.cos(a)*r*.93},{r:.8,h:30,c,life:life*.8})}
    for(let i=0;i<70;i++){const a=rnd(6.28),d=r*Math.sqrt(rnd());this.burst(1,{x:x+Math.sin(a)*d,y:.2,z:z+Math.cos(a)*d},{c,v:.4,up:rnd(3,10),g:2,life:rnd(.8,1.8),size:.5})}};
  // ---- 大爆発
  Q.nova=function({x=0,z=0},{r=20,c='#ff7a2a',life=1.1}={}){const K=kind(c);for(let i=0;i<2;i++){const m=MS(this.gG,this.hm('bub',c,{t:0,s:rnd(9)}));m.position.set(x,0,z);m.rotation.y=i*2;this.add(m,life*(1-i*.25),k=>{m.material.uniforms.t.value=k;m.scale.setScalar(Math.max(.01,r*(1-i*.3)*(1-(1-k)**3)))})}
    this.flash({x,y:r*.16,z},{r:r*.95,c,life:.32});for(let i=0;i<2;i++)this.ring({x,y:0,z},{r:r*(1.15+i*.4),c:i?c:'#ffffff',life:life*(.7+i*.25),w:.42});this.crackle({x,z},{r:r*.6,life:life+1,g:c});
    this.puff({x,y:r*.05,z},{n:16,c,r:r*.2,size:r*.34,v:r*.95,up:r*.18,hot:1,life:life*1.15});this.puff({x,y:.2,z},{n:14,c,r:r*.4,size:r*.20,v:r*1.9,up:.4,hot:.25,life:life*1.2,flat:1,o:.8});
    this.chips({x,z},{n:18,c,r:r*.15,v:r*.95,up:12,s:.10+r*.022,life:1.2,hot:1});for(let i=0;i<6;i++){const a=i*1.047+rnd(.4),d=r*rnd(.45,.9);this.pillar({x:x+Math.sin(a)*d,z:z+Math.cos(a)*d},{r:rnd(.8,1.7),h:rnd(12,26),c,life:rnd(.6,1.0)})}
    this.burst(90,{x,y:1.2,z},{c,v:r*1.25+6,up:9,g:-11,life:1.2,size:.75,spread:r*.12});this.burst(30,{x,y:1.2,z},{c:'#ffffff',v:r*1.5+6,up:6,g:-4,life:.6,size:.5,spread:.3})};
  // ---- 光の弾 (うしろに尾)
  Q.orbM=function(c='#a050ff',dir=null){const G=new THREE.Group(),m=MS(this.gQ,this.hm('orb',c,{s:rnd(9),o:1}));m.renderOrder=4;G.add(m);if(dir!==null){const t=this.rayM(c,{soft:1,W:1.0});t.scale.set(.80,.80,4.2);t.rotation.y=dir+PI;t.renderOrder=3;G.add(t)}return G};
  Q.orbHit=function(p,{c='#a050ff',s=.4}={}){this.flash(p,{r:s*4,c,life:.2});this.burst(16,p,{c,v:8,up:2,g:-9,life:.5,size:.4});this.puff(p,{n:4,c,size:s*1.7,v:2.5,hot:.8,life:.5})};
  Q.wallM=function(c,H=1){const m=MS(this.gC,this.hm('wall',c,{s:rnd(9),H}));return m};
  Q.torM=function(c){const G=new THREE.Group();for(let i=0;i<3;i++){const m=MS(this.gCT=this.gCT||new THREE.CylinderGeometry(1,1,1,40,18,true).translate(0,.5,0),this.hm('tor',c,{t:0,s:rnd(3)}));m.scale.set(1-i*.27,1,1-i*.27);G.add(m)}return G};
  const fb0=Q.fireball;Q.fireball=function(c='#ff7a2a',big=0){if(big)return fb0.call(this,c,big);const m=MS(this.gQ,this.hm('fire',c,{t:0,s:rnd(9)}));m.renderOrder=4;return m};
  Q.orbBig=function(c){const m=MS(this.gQ,this.hm('orb',c,{s:rnd(9),o:1}));m.scale.setScalar(.95);return m};
  Q.rockM=function(c,hot=.9){return this.hm('rock',c,{uO:1,uG:99,hot,b:new THREE.Color('#5a4a4c')})};
  // ---- 光輪: 金属のとげ + 光る文字の輪
  Q.halo=function({x=0,z=0},{y=11,r=8,c='#ffd890',life=3,n=12,spin=.5}={}){const G=new THREE.Group(),M=this.hm('sword',c,{D:0,s:rnd(9),hot:0,b:new THREE.Color('#ffd890')}),at=g=>{if(!g.attributes.mt){const N=g.attributes.position.count;g.setAttribute('mt',new THREE.Float32BufferAttribute(new Float32Array(N).fill(1),1));g.setAttribute('ex',new THREE.Float32BufferAttribute(new Float32Array(N),1))}return g};
    if(!this.gHa){const T=(R,a,b)=>{const s=new THREE.Shape([[-a,0],[-a*.4,b],[a*.4,b],[a,0],[a*.4,-b],[-a*.4,-b]].map(v=>new THREE.Vector2(...v))),P=[],q=s.getPoints(),N=96,g=new THREE.BufferGeometry();for(let i=0;i<N;i++)for(let j=0;j<6;j++){const V2=(i,j)=>{const t=i/N*6.28319,p=q[j%6],w=1+.35*Math.sin(t*24)*.3;return[Math.sin(t)*(R+p.x*w),p.y*w,Math.cos(t)*(R+p.x*w)]},A=V2(i,j),B=V2(i+1,j),C=V2(i+1,j+1),D=V2(i,j+1);P.push(...A,...B,...C,...A,...C,...D)}g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();return at(g)};
      const th=(L,w,b)=>{const P=[],R=8,S=(t)=>{const q=w*Math.pow(1-t,.8)*(1+.5*Math.sin(t*7)*(1-t))+.002,cx=b*Math.sin(t*2.4)*t;return Array.from({length:4},(_,i)=>{const a=i*PI/2;return[cx+Math.cos(a)*q,Math.sin(a)*q*.7,t*L]})};for(let j=0;j<R;j++){const A=S(j/R),B=S((j+1)/R);for(let i=0;i<4;i++){const k=(i+1)%4;P.push(...A[i],...A[k],...B[k],...A[i],...B[k],...B[i])}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();return at(g)};this.gHa=[T(1,.045,.03),T(.86,.016,.016),T(.62,.024,.02),th(.52,.058,.05),th(.24,.034,.05),th(.17,.026,-.03)]}
    const H=this.gHa,add=(g,a=0,R=0,sx=1)=>{const m=MS(g,M);m.position.set(Math.sin(a)*R,0,Math.cos(a)*R);m.rotation.y=a;m.scale.x=sx;G.add(m);return m};add(H[0]);add(H[1]);add(H[2]);for(let i=0;i<n*3;i++){const a=i*2*PI/(n*3),k=i%3;add(H[k?4:3],a,1.03,i%2?1:-1);if(!k)add(H[5],a+PI,-.62,1)}
    const d=MS(this.gR,this.hm('sig',c,{t:0,g:0,A:0,s:rnd(9),n:8,o:1})),w=this.wallM(c,.0);d.scale.setScalar(.985);d.position.y=-.01;G.add(d);G.position.set(x,y,z);const U=d.material.uniforms;
    this.add(G,life,(k,dt)=>{const t=k*life,o=Math.min(1,t*3)*Math.min(1,(1-k)*life*3);G.scale.setScalar(Math.max(.01,r*o));G.rotation.y=t*spin;G.rotation.x=.10*Math.sin(t*.9);U.g.value=Math.min(1,t/.6);U.A.value=-t*spin*3;U.o.value=o;if(dt&&Math.random()<.6){const a=rnd(6.283);this.burst(1,{x:x+Math.sin(a)*r*rnd(.6,1.05),y,z:z+Math.cos(a)*r*rnd(.6,1.05)},{c,v:.3,up:-.8,g:-.5,life:1.1,size:.4})}})};
  // ---- 羽の矢
  Q.quill=function(a,b,{c='#ff3a50',c2='#1a0a18',d=.5,T=.16,s=1.5}={}){a=a.clone();b=b.clone();const G=new THREE.Group(),m=MS(this.featherG(),new THREE.MeshBasicMaterial({color:c2,vertexColors:true,side:2})),f2=MS(this.featherG(),m.material),h=this.rayM(c,{soft:1,W:.8}),dir=b.clone().sub(a).normalize(),q=new THREE.Quaternion().setFromUnitVectors(new V(0,1,0),dir),sp=rnd(6.28);f2.rotation.y=PI/2;f2.scale.setScalar(.8);const bb=(this.featherG().computeBoundingBox(),this.featherG().boundingBox),lo=bb.min.y,H=bb.max.y-lo;h.rotation.x=PI/2;h.position.y=bb.max.y+.05;h.renderOrder=-1;G.add(m,f2,h);let e=0;
    this.add(G,d+T+.5,k=>{const t=k*(d+T+.5),u=cl((t-d)/T),z=cl((t-d-T)/.5);G.quaternion.copy(q);G.rotateY(sp+t*(u>0?22:2));G.position.lerpVectors(a,b,u*u*(3-2*u));if(u<=0)G.position.y+=Math.sin(t*6+sp)*.12;G.scale.setScalar(s*Math.min(1,t*7)*(z>.6?(1-z)*2.5:1));const L=u>0&&u<1?H*4.2:H*1.02;h.scale.set(.30,.30,L);h.material.uniforms.a.value=.95*(1-z);if(u>0&&!e){e=1;this.line(a,b,{c,w:.10,life:.22})}if(u>=1&&e===1){e=2;this.flash(b,{r:s*.55,c,life:.16});this.burst(10,b,{c,v:6,up:3,g:-9,life:.45,size:.34});this.feathers?.(b,{n:3,c,c2,v:2,life:.8,s:.5})}})};
  // ---- 空から落ちて ささる剣
  Q.fallsword=function(p,{c='#ff2a48',T=.3,s=1,life=1.1,d=0,h0=14,k0='#6a5f78'}={}){const G=new THREE.Group(),M=this.hm('sword',c,{D:0,s:rnd(9),hot:0,b:new THREE.Color(k0)}),U=M.uniforms,m=MS(swordGeo(),M),h=this.rayM(c,{soft:1,W:1}),hU=h.material.uniforms,x=p.x+0,z=p.z+0,top=h0*.86+3*s;m.castShadow=false;h.rotation.x=-PI/2;h.position.y=1.6;h.renderOrder=-1;G.add(m,h);let e=0,f=0,yw=rnd(-.55,.55),st=0;const tx=rnd(-.13,.13),tz=rnd(-.13,.13);G.visible=false;
    m.onBeforeRender=(r,sc,cam)=>{if(!st){st=1;yw+=Math.atan2(cam.position.x-x,cam.position.z-z)}};const pt=Math.min(.42,d+.05);
    this.add(G,d+T+life,k=>{const t=k*(d+T+life)-d;if(t>=-pt&&!f){f=1;const q=this.sigil({x,z},{r:1.25*s,c,life:pt+T+.25,y:h0*.93,inn:Math.min(.22,pt),spin:3,n:6});q.renderOrder=2}
      if(t<-pt*.55)return;G.visible=true;const u=cl(t/T),pre=t<0?-t/(pt*.55):0;G.position.set(x,(h0*(1-u*u*u)+pre*1.6*s)-.55*s,z);G.scale.setScalar(s*(1-.75*pre));const T2=t-T,wo=T2>0?Math.exp(-T2*7)*Math.sin(T2*46)*.075:0;G.rotation.set(tx+wo,yw,tz+wo*.7);
      const v=t>0&&u<1?1:Math.max(0,1-T2/.16);h.visible=t>0&&v>0;h.scale.set(.62*v+.02,.62*v+.02,Math.max(1,Math.min(6.5,h0/s*u)));hU.a.value=v*.95;U.hot.value=T2>0?Math.max(0,1-T2/.55):.25;U.D.value=T2>0?cl((T2-(life-.55))/.5):0;
      if(U.D.value>0&&Math.random()<.8)this.burst(2,{x:x+rnd(-.2,.2)*s,y:rnd(.1,2.6)*s,z:z+rnd(-.2,.2)*s},{c,v:.7,up:1.8,g:1,life:.7,size:.24+.06*s,spread:.12*s});
      if(u>=1&&!e){e=1;const S=Math.sqrt(s);this.flash({x,y:.25*s,z},{r:1.5*s,c,life:.2});this.ring({x,y:0,z},{r:2.5*s,c,life:.45,w:.4});this.crackle({x,z},{r:1.55*s,life:life+.5,g:c});this.puff({x,y:.05,z},{n:6,c,c2:'#b3a8ae',size:.62*s,v:3.2*S,up:.5,life:.75,flat:1,o:.8});this.chips({x,z},{n:s>1.4?9:5,c,r:.2*s,v:4.5*S,up:5.5*S,s:.12*s});this.burst(16,{x,y:.2,z},{c,v:7*S,up:7,g:-15,life:.6,size:.38})}})};
  // ---- 飛ぶ三日月
  Q.crescent=function(p,yaw,{c='#ff2a48',spd=22,len=16,s=1}={}){const A=2.5,g=this.gCr||(this.gCr=new THREE.RingGeometry(.5,1.02,56,1,-A/2,A).rotateX(-PI/2).rotateY(-PI/2)),m=MS(g,this.hm('arc',c,{t:.52,r:1,w:.5,f:0,A,s:rnd(9)})),m2=MS(g,this.hm('arc',c,{t:.52,r:1,w:.5,f:1,A,s:rnd(9)})),G=new THREE.Group(),L=len/spd;m2.scale.set(.93,1,.93);m2.position.y=.1;G.add(m,m2);G.rotation.y=yaw;const X=p.x,Z=p.z,Y=p.y,sx=Math.sin(yaw),sz=Math.cos(yaw);let q0=0;
    this.add(G,L,k=>{const d=k*len,q=2.3*s*(.7+.5*k);G.position.set(X+sx*d,Y,Z+sz*d);G.scale.set(q,1,q);const o=Math.min(1,(1-k)*4),tt=.52+.40*(1-o);m.material.uniforms.t.value=tt;m2.material.uniforms.t.value=tt+.02;m.material.uniforms.s.value-=.02;const a=rnd(-1.1,1.1),b=yaw+a;this.burst(2,{x:G.position.x+Math.sin(b)*q*.95,y:Math.max(.15,Y),z:G.position.z+Math.cos(b)*q*.95},{c,v:2,up:2.4,g:-6,life:.45,size:.3,dir:{x:-sx*4,y:0,z:-sz*4}});if(Y<1.6&&d-q0>1.6){q0=d;this.puff({x:G.position.x,y:.05,z:G.position.z},{n:3,c,size:.6*s,v:1.6,up:.4,life:.55,flat:1,o:.6})}})};
}
