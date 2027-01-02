// モデルを軽くする: node karuku.mjs 入.glb 出.glb [こまかさ=.0004] [影用=.003]
// 見た目が変わらない範囲で三角形をまとめ、影と遠く用のさらに粗い並び(extras.lod)も入れる。骨・色・表情の変化が大きい所は残す
import fs from 'fs'; import {MeshoptSimplifier as S,MeshoptEncoder as Enc} from 'meshoptimizer';
const [,,IN,OUT,E0=.0004,E1=.003]=process.argv; await S.ready;await Enc.ready;S.useExperimentalFeatures=true;
const d=fs.readFileSync(IN),n=d.readUInt32LE(12),J=JSON.parse(d.subarray(20,20+n)),B=d.subarray(28+n);
const CT={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},NC={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16},MX={5120:127,5121:255,5122:32767,5123:65535};
const raw=i=>{const a=J.accessors[i],T=CT[a.componentType],c=NC[a.type],o=new T(a.count*c);const put=(bv,off,cnt,cc,T,cb)=>{const v=J.bufferViews[bv],bs=T.BYTES_PER_ELEMENT,st=v.byteStride||cc*bs,b0=(v.byteOffset||0)+(off||0);for(let k=0;k<cnt;k++){const s=new T(new Uint8Array(B.subarray(b0+k*st,b0+k*st+cc*bs)).buffer);cb(k,s)}};
  if(a.bufferView!==undefined)put(a.bufferView,a.byteOffset,a.count,c,T,(k,s)=>o.set(s,k*c));if(a.sparse){const q=a.sparse,ix=[];put(q.indices.bufferView,q.indices.byteOffset,q.count,1,CT[q.indices.componentType],(k,s)=>ix[k]=s[0]);put(q.values.bufferView,q.values.byteOffset,q.count,c,T,(k,s)=>o.set(s,ix[k]*c))}return o};
const flt=i=>{const a=J.accessors[i],r=raw(i);if(!a.normalized)return Float32Array.from(r);const m=MX[a.componentType];return Float32Array.from(r,x=>x/m)};
// 全体の大きさ
let y0=1e9,y1=-1e9;for(const m of J.meshes)for(const p of m.primitives){const a=J.accessors[p.attributes.POSITION];const P=raw(p.attributes.POSITION);for(let i=1;i<P.length;i+=3){y0=Math.min(y0,P[i]);y1=Math.max(y1,P[i])}}const H=+process.env.H||y1-y0;
const bins=[],bv=[],acc=[];let off=0;const addBV=(u,t)=>{while(off%4){bins.push(Buffer.alloc(1));off++}bins.push(Buffer.from(u.buffer,u.byteOffset,u.byteLength));bv.push({buffer:0,byteOffset:off,byteLength:u.byteLength,...(t?{target:t}:{})});off+=u.byteLength;return bv.length-1};
const keep=new Map(),cp=i=>{if(i===undefined)return i;if(keep.has(i))return keep.get(i);const {bufferView,byteOffset,sparse,...a}=J.accessors[i];acc.push({...a,bufferView:addBV(raw(i))});keep.set(i,acc.length-1);return acc.length-1};
let rs=7;const rnd=()=>(rs=(rs*16807)%2147483647)/2147483647-.5;const RJ=Array.from({length:4096},()=>Array.from({length:6},()=>rnd()*2));
let t0=0,t1=0,t2=0,v0=0,v1=0;const cache=new Map();
for(const m of J.meshes)for(const p of m.primitives){const mat=J.materials?.[p.material]?.name||'',A=p.attributes,key=JSON.stringify([A,p.indices,p.targets]);
  const P=raw(A.POSITION),N=P.length/3;let I=p.indices!==undefined?Uint32Array.from(raw(p.indices)):Uint32Array.from({length:N},(_,i)=>i);t0+=I.length/3;v0+=N;
  const small=I.length/3<1500||/^(face|line|glow)/.test(mat)&&(process.env.LN||I.length/3<20000);let L0=I,L1=I;
  const cols=[],wt=[];const add=(f,c,w,mul=1)=>{for(let e=0;e<c;e++){cols.push(k=>f[k*c+e]*mul);wt.push(w)}};
  if(A.NORMAL!==undefined)add(flt(A.NORMAL),3,.009);if(A.COLOR_0!==undefined){const a=J.accessors[A.COLOR_0];const c=NC[a.type],f=flt(A.COLOR_0),g=new Float32Array(N*3);for(let i=0;i<N;i++)for(let e=0;e<3;e++)g[i*3+e]=f[i*c+e];add(g,3,+process.env.C||.03)}if(A.TEXCOORD_0!==undefined)add(flt(A.TEXCOORD_0),2,.15);
  if(A.JOINTS_0!==undefined){const j=raw(A.JOINTS_0),w=flt(A.WEIGHTS_0),g=new Float32Array(N*6);for(let i=0;i<N;i++)for(let e=0;e<4;e++){const r=RJ[j[i*4+e]],x=w[i*4+e];for(let q=0;q<6;q++)g[i*6+q]+=r[q]*x}add(g,6,.02)}
  if(p.targets){const g=new Float32Array(N*6);for(const t of p.targets){if(t.POSITION===undefined)continue;const f=raw(t.POSITION),R=[0,1,2].map(()=>Array.from({length:6},()=>rnd()*2));for(let i=0;i<N;i++)for(let e=0;e<3;e++)for(let q=0;q<6;q++)g[i*6+q]+=f[i*3+e]/H*R[e][q]}add(g,6,.8)}
  const c=cols.length,AT=new Float32Array(N*c);for(let i=0;i<N;i++)for(let e=0;e<c;e++)AT[i*c+e]=cols[e](i);
  const FB=process.env.FB?.split(',').map(Number);const run=(I,err,sp)=>{if(I.length<6||!N)return I;const lock=new Uint8Array(N),seen=new Set(),pk=i=>P[i*3]+','+P[i*3+1]+','+P[i*3+2],LS=new Set();const s=H*sp;for(let i=0;i<N;i++){const k=Math.floor(P[i*3]/s)+','+Math.floor(P[i*3+1]/s)+','+Math.floor(P[i*3+2]/s);if(!seen.has(k)){seen.add(k);LS.add(pk(i))}}for(let i=0;i<N;i++)if(LS.has(pk(i))||(FB&&err<.004&&P[i*3]>FB[0]&&P[i*3]<FB[1]&&P[i*3+1]>FB[2]&&P[i*3+1]<FB[3]&&P[i*3+2]>FB[4]&&P[i*3+2]<FB[5]))lock[i]=1;
    const ext=S.getScale(P,3);return S.simplifyWithAttributes(I,P,3,AT,c,wt.map(w=>w*H/ext),lock,3,err*H/ext,[])[0]};
  const EM=JSON.parse(process.env.EM||'[]').find(([r])=>new RegExp(r).test(mat));      // 材料ごとの こまかさ
  if(!small){L0=EM&&EM[1]===0?I:run(I,EM?EM[1]:+E0,.024);L1=run(L0,+E1,.06)}else if(I.length/3>1500)L1=run(I,+E1,.06);
  // 並べ直し
  L0=Uint32Array.from(L0);L1=Uint32Array.from(L1);const re=new Int32Array(N).fill(-1),od=[];for(const I of[L0,L1])for(let i=0;i<I.length;i++){const k=I[i];if(re[k]<0){re[k]=od.length;od.push(k)}I[i]=re[k]}
  const M=od.length;v1+=M;t1+=L0.length/3;t2+=L1.length/3;const pick=(f,c)=>{const o=new f.constructor(M*c);for(let i=0;i<M;i++)for(let e=0;e<c;e++)o[i*c+e]=f[od[i]*c+e];return o};
  const at={};for(const n in A){const a=J.accessors[A[n]],c=NC[a.type];let f=pick(raw(A[n]),c),x={componentType:a.componentType,count:M,type:a.type,...(a.normalized?{normalized:true}:{})};
    if((n==='NORMAL'||n==='COLOR_0'||n==='WEIGHTS_0')&&f instanceof Float32Array){const u=n!=='NORMAL',T=u?Uint16Array:Int16Array,cc=4,q=new T(M*4),mm=u?65535:32767;for(let i=0;i<M;i++)for(let e=0;e<c;e++)q[i*4+e]=Math.round(Math.max(u?0:-1,Math.min(1,f[i*c+e]))*mm);if(n==='COLOR_0'&&c===3)for(let i=0;i<M;i++)q[i*4+3]=65535;
      x={componentType:u?5123:5122,count:M,type:n==='NORMAL'?'VEC3':'VEC4',normalized:true};acc.push({...x,bufferView:addBV(q,34962)});if(n==='NORMAL')bv.at(-1).byteStride=8;at[n]=acc.length-1;continue}
    if(n==='COLOR_0'&&process.env.C8&&f instanceof Uint16Array&&c===4){f=Uint8Array.from(f,v=>Math.round(v/257));x.componentType=5121}
    if(n==='POSITION'){const lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let i=0;i<f.length;i++){lo[i%3]=Math.min(lo[i%3],f[i]);hi[i%3]=Math.max(hi[i%3],f[i])}x.min=lo;x.max=hi}
    const bs=f.BYTES_PER_ELEMENT;if(c*bs%4){const c4=Math.ceil(c*bs/4)*4/bs,g=new f.constructor(M*c4);for(let i=0;i<M;i++)for(let e=0;e<c;e++)g[i*c4+e]=f[i*c+e];f=g}const v=addBV(f,34962);if(c*bs%4)bv[v].byteStride=Math.ceil(c*bs/4)*4;acc.push({...x,bufferView:v});at[n]=acc.length-1}
  p.attributes=at;if(p.targets)p.targets=p.targets.map(t=>{const o={};for(const n in t){const f=pick(raw(t[n]),3),x={componentType:5126,count:M,type:'VEC3'};if(n==='POSITION'){const lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let i=0;i<f.length;i++){lo[i%3]=Math.min(lo[i%3],f[i]);hi[i%3]=Math.max(hi[i%3],f[i])}x.min=lo;x.max=hi}
    const ix=[];for(let i=0;i<M;i++)if(f[i*3]||f[i*3+1]||f[i*3+2])ix.push(i);if(!ix.length){acc.push(x)}else if(ix.length<M*.7){const g=new Float32Array(ix.length*3);ix.forEach((k,j)=>g.set(f.subarray(k*3,k*3+3),j*3));acc.push({...x,sparse:{count:ix.length,indices:{bufferView:addBV(Uint32Array.from(ix)),componentType:5125},values:{bufferView:addBV(g)}}})}else acc.push({...x,bufferView:addBV(f,34962)});o[n]=acc.length-1}return o});
  const all=new Uint32Array(L0.length+L1.length);all.set(L0);all.set(L1,L0.length);const u=M<65536?Uint16Array.from(all):all;acc.push({bufferView:addBV(u,34963),componentType:M<65536?5123:5125,count:u.length,type:'SCALAR'});p.indices=acc.length-1;p.extras={...(p.extras||{}),n0:L0.length};
  if(process.env.V)console.log(' ',mat.padEnd(10),I.length/3,'→',L0.length/3,'影',L1.length/3)}
for(const s of J.skins||[])s.inverseBindMatrices=cp(s.inverseBindMatrices);for(const a of J.animations||[])for(const s of a.samplers){s.input=cp(s.input);s.output=cp(s.output)}
for(const im of J.images||[])if(im.bufferView!==undefined){const v=J.bufferViews[im.bufferView];im.bufferView=addBV(new Uint8Array(B.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength)))}
J.accessors=acc;J.bufferViews=bv;while(off%4){bins.push(Buffer.alloc(1));off++}J.buffers=[{byteLength:off}];J.extensionsUsed=[...new Set([...(J.extensionsUsed||[]),'KHR_mesh_quantization'])];J.extensionsRequired=[...new Set([...(J.extensionsRequired||[]),'KHR_mesh_quantization'])];
let js=Buffer.from(JSON.stringify(J));js=Buffer.concat([js,Buffer.alloc((4-js.length%4)%4,32)]);const h=Buffer.alloc(20),h2=Buffer.alloc(8);h.write('glTF');h.writeUInt32LE(2,4);h.writeUInt32LE(28+js.length+off,8);h.writeUInt32LE(js.length,12);h.write('JSON',16);h2.writeUInt32LE(off,0);h2.write('BIN\0',4);fs.writeFileSync(OUT,Buffer.concat([h,js,h2,...bins]));
console.log(IN.split('/').pop(),'高さ',H.toFixed(2),'三角',t0,'→',t1,'影',t2,'頂点',v0,'→',v1,(d.length/1e6).toFixed(1)+'MB →',((28+js.length+off)/1e6).toFixed(1)+'MB');
