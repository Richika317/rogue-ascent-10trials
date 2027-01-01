// 斬りの型で 胴(腰→腹→胸)を 剣より先に回す。腕・足・頭の 世界での向き(=剣の通り道)は 変えない
// node koshi_saki.mjs 'k2:腰,腹,胸(秒)' 'k4:..' … motion.js の CUT を書きかえる
import fs from 'fs';import * as THREE from '/home/claude/game/lib/three.js';
const F='/home/claude/game/js/motion.js';let s=fs.readFileSync(F,'utf8');const i0=s.indexOf('{',s.indexOf('CUT=')),i1=s.indexOf('for(const n in CUT)');const body=s.slice(i0,s.lastIndexOf('}',i1)+1),CUT=eval('('+body+')');const D=Math.PI/180;
const q4=v=>new THREE.Quaternion().setFromEuler(new THREE.Euler((v[0]||0)*D,(v[1]||0)*D,(v[2]||0)*D)),ev=q=>{const e=new THREE.Euler().setFromQuaternion(q);return[e.x/D,e.y/D,e.z/D].map(x=>+x.toFixed(1))},sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
const TO=['hips','chest','up'],KO=['armR','armL','head'],LE=['legR','legL'];
for(const a of process.argv.slice(2)){const [n,z]=a.split(':'),S=z.split(',').map(Number),K=CUT[n],T=K.map(k=>k[0]),tp=S[3];
  const at=(j,t)=>{let i=0;while(i<T.length-2&&t>T[i+1])i++;const u=Math.min(1,Math.max(0,(t-T[i])/(T[i+1]-T[i]||1)));return q4(K[i][1][j]||[0,0,0]).slerp(q4(K[i+1][1][j]||[0,0,0]),u)};
  const num=(j,t)=>{let i=0;while(i<T.length-2&&t>T[i+1])i++;const u=Math.min(1,Math.max(0,(t-T[i])/(T[i+1]-T[i]||1))),A=K[i][1][j],B=K[i+1][1][j];if(Array.isArray(A))return A.map((v,e)=>+(v+(B[e]-v)*u).toFixed(3));return +((A||0)+((B||0)-(A||0))*u).toFixed(3)};
  const W=(t,t2=t,t3=t)=>{const h=at('hips',t),c=at('hips',t2).multiply(at('chest',t2)),u=at('hips',t3).multiply(at('chest',t3)).multiply(at('up',t3));return[h,c,u]};
  const w=t=>sm((t-T[0])/.05)*(1-sm((t-tp-.03)/.14)),out=[];const TT=[...T];for(let i=0;i<T.length-1;i++)if(T[i+1]-T[i]>.022&&T[i]<tp+.1){const m=Math.ceil((T[i+1]-T[i])/.02);for(let k=1;k<m;k++)TT.push(+(T[i]+(T[i+1]-T[i])*k/m).toFixed(4))}TT.sort((a,b)=>a-b);
  for(const t of TT){const I=T.indexOf(t),o=I>=0?{...K[I][1]}:{};if(I<0)for(const j in K[0][1])o[j]=(Array.isArray(K[0][1][j])&&K[0][1][j].length===3&&j!=='M')?ev(at(j,t)):num(j,t);
    const k=w(t),O=W(t),N=W(t+S[0]*k,t+S[1]*k,t+S[2]*k),iv=q=>q.clone().invert();o.hips=ev(N[0]);o.chest=ev(iv(N[0]).multiply(N[1]));o.up=ev(iv(N[1]).multiply(N[2]));
    for(const j of KO)o[j]=ev(iv(N[2]).multiply(O[2]).multiply(I>=0?q4(K[I][1][j]):at(j,t)));for(const j of LE)o[j]=ev(iv(N[0]).multiply(O[0]).multiply(I>=0?q4(K[I][1][j]):at(j,t)));out.push([t,o])}
  CUT[n]=out;console.log(n,T.length,'→',out.length,'コマの形')}
const js=v=>Array.isArray(v)?'['+v.map(js).join(',')+']':typeof v==='object'?'{'+Object.entries(v).map(([k,x])=>k+':'+js(x)).join(',')+'}':String(v);
fs.writeFileSync(F,s.slice(0,i0)+'{'+Object.entries(CUT).map(([k,v])=>k+':'+js(v)).join(',\n')+'}'+s.slice(i0+body.length));
