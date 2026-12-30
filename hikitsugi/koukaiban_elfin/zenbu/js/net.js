// マルチ: 部屋・仲間・出来事の受け渡し。全部を自分の presence(今の状態) に載せるので、取りこぼしに強い
export const MAX=8;
const num=(v,d=0)=>typeof v==='number'&&isFinite(v)?v:d,str=(v,n=12)=>typeof v==='string'?v.replace(/[\u0000-\u001f\u200b-\u200f\u202a-\u202e]/g,'').slice(0,n):'';
const R2=v=>Math.round(v*100)/100;
// 送れる形に: 数は小数2桁, 関数は捨てる
const pack=v=>typeof v==='number'?(isFinite(v)?R2(v):0):v&&v.isColor?'#'+v.getHexString():v&&v.isVector3?{x:R2(v.x),y:R2(num(v.y)),z:R2(num(v.z))}:Array.isArray(v)?v.map(pack):v&&typeof v==='object'?Object.fromEntries(Object.entries(v).filter(([,q])=>typeof q!=='function'&&q!==undefined).map(([k,q])=>[k,pack(q)])):typeof v==='function'||v===undefined?null:v;
let ns=null,asked=null;
export const connect=()=>asked||(asked=(async()=>{try{ns=window.claude?.use?await window.claude.use('room')||null:await (await import('./fbroom.js')).openRooms()}catch(e){console.warn('通信につながりません',e);ns=null;asked=null}return ns})());
// 入口: 今ある部屋の一覧
export function lobby(cb,err){if(!ns)return()=>{};return ns.onPeers(({peers})=>{const L=[];for(const p of peers){const r=p.presence?.rm;if(!r||p.sameTab||typeof r.id!=='string'||!/^[a-z0-9]{4,12}$/.test(r.id))continue;L.push({id:r.id,host:p.peer,n:str(r.n)||'名無し',c:Math.max(1,Math.min(MAX,num(r.c,1)|0)),l:Math.max(0,Math.min(9,num(r.l)|0)),s:!!r.s})}cb(L)},err)}
export class Net{
  constructor(G){this.G=G;this.ev=[];this.id=1;this.last=new Map();this.d=[0,0];this.dl=new Map();this.st={};this.t=0;this.al=new Map();this.alive=true;this.lb={l:0,s:0,g:0,d:1}}
  async open(host,id,hostPeer,me){this.host=host;this.code=id;this.room=await ns.join('rg-'+id);if(!host){const n=this.room.peers().filter(p=>!p.sameTab).length;if(n>=MAX){this.room.leave();throw Error('full')}}
    this.hostPeer=hostPeer;this.me=me;this.join=Date.now();await this.room.presence({n:me.n,c:me.c,j:this.join,h:host?1:null});
    if(host)this.ad();
    this.off=this.room.onPeers(c=>this.peers(c),e=>this.end('通信が切れました'));
    this.offc=this.room.onConnection(on=>{clearTimeout(this.ct);if(!on)this.ct=setTimeout(()=>this.alive&&!this.room.connected()&&this.end('通信が切れました'),9000)},()=>{})}
  // 部屋主: 入口の一覧に載せる
  ad(){if(this.host)ns.presence({rm:{id:this.code,n:this.me.n,c:this.list().length,l:this.lb.l,s:this.lb.s?1:0}}).catch(()=>{})}
  meId(){return this.room.peers().find(p=>p.sameTab)?.peer||'me'}
  list(){const L=this.room.peers().filter(p=>p.kind==='viewer'&&(p.sameTab||p.presence?.n!==undefined)).map(p=>({id:p.peer,me:p.sameTab,host:this.host?p.sameTab:p.peer===this.hostPeer,n:str(p.presence?.n)||'名無し',c:p.presence?.c==='elfin'?'elfin':'astral',j:num(p.presence?.j),p:p.presence||{}}));L.sort((a,b)=>b.host-a.host||a.j-b.j);return L.slice(0,MAX)}
  peers(c){if(!this.alive)return;if(!this.host){const h=c.peers.find(p=>p.peer===this.hostPeer);if(h)this.seen=1;if(c.left.some(p=>p.peer===this.hostPeer)||!h&&this.seen){this.end('部屋主が部屋を閉じました');return}
      const lb=h?.presence?.lb;if(lb){const n={l:Math.max(0,Math.min(9,num(lb.l)|0)),s:num(lb.s),g:num(lb.g),d:Math.max(0,Math.min(2,num(lb.d,1)|0)),w:Array.isArray(lb.w)?lb.w:[]},o=this.lb;this.lb=n;if(n.s!==o.s){n.s?n.w.includes(this.meId())&&this.G.start(n):this.G.toRoom()}}}
    for(const p of [...c.joined,...c.updated]){if(p.sameTab||p.kind!=='viewer')continue;this.read(p)}
    for(const p of c.left){this.last.delete(p.peer);this.G.left(p.peer)}
    {const n=this.list().length;if(n!==this.cn){this.cn=n;this.ad()}}
    this.G.changed()}
  read(p){if(!this.on)return;const q=p.presence||{},host=p.peer===this.hostPeer;
    if(Array.isArray(q.E)){let S=this.last.get(p.peer);if(!S)this.last.set(p.peer,S=new Set());for(const e of q.E){if(!Array.isArray(e))continue;const i=num(e[0]);if(S.has(i))continue;S.add(i);if(S.size>600)S.delete(S.values().next().value);if(this.lb.s&&num(e[3])===this.lb.s)try{this.G.event(p.peer,host,e[1],Array.isArray(e[2])?e[2]:[])}catch(x){console.warn(x)}}}
    if(this.host&&Array.isArray(q.D)&&num(q.D[2])===this.lb.s&&this.lb.s){const o=this.dl.get(p.peer)||[0,0],a=Math.max(0,num(q.D[0])-o[0]),b=Math.max(0,num(q.D[1])-o[1]);if(a||b){this.dl.set(p.peer,[num(q.D[0]),num(q.D[1])]);this.G.damage(a,b)}}
    if(host&&q.B&&num(q.B.s)===this.lb.s)this.G.boss(q.B);
    if(q.P&&num(q.P.s)===this.lb.s)this.G.ally(p.peer,q.P,{n:str(q.n)||'名無し',c:q.c==='elfin'?'elfin':'astral'})}
  emit(n,...a){this.ev.push([this.id++,n,pack(a),this.lb.s]);if(this.ev.length>240)this.ev.shift()}
  hit(d,p){this.d[0]+=d;this.d[1]+=p}
  begin(){this.d=[0,0];this.dl.clear();this.ev=[];this.t=0}
  // 毎フレーム: 1秒に20回まで、今の状態を送る
  tick(dt,P,B){this.t-=dt;if(this.t>0)return;this.t=.05;const o={P:pack(P),D:[R2(this.d[0]),R2(this.d[1]),this.lb.s]};if(B)o.B=pack(B);
    // 大事な出来事 → まだ送っていない光(古い順) → 念のための送り直し の順に詰める。入りきらない光は次の回へ
    const enc=s=>new Blob([s]).size,now=performance.now();for(const e of this.ev)e.t=e.t||now;this.ev=this.ev.filter(e=>now-e.t<(!e.s?3000:['fx','bfx','sfx','shake','n'].includes(e[1])?800:1500));
    const lim=3700-enc(JSON.stringify(o))-enc(JSON.stringify([this.me,this.lb]))-60,pick=new Set();let n=0;
    const N=this.ev.length;for(const pass of [0,1,2])for(let j=0;j<N;j++){const e=this.ev[pass===1?j:N-1-j],lo=e[1]==='fx'||e[1]==='bfx'||e[1]==='sfx'||e[1]==='shake';if(pass!==(lo?e.s?2:1:0))continue;const k=e.k||(e.k=enc(JSON.stringify([...e]))+1);if(n+k<lim){n+=k;pick.add(e)}}
    o.E=this.ev.filter(e=>pick.has(e)).map(e=>[...e]);for(const e of pick)if(!e.s){e.s=1;this.sent=(this.sent||0)+1}this.room.presence(o).catch(()=>{})}
  setLb(q){Object.assign(this.lb,q);this.room.presence({lb:{...this.lb}}).catch(()=>{});this.ad()}
  setMe(q){Object.assign(this.me,q);this.room.presence({n:this.me.n,c:this.me.c}).catch(()=>{});this.ad()}
  idle(){this.room.presence({P:null,B:null,E:null,D:null,rd:null}).catch(()=>{})}
  ready(s){this.room.presence({rd:s}).catch(()=>{})}
  allReady(){return this.list().filter(m=>this.lb.w?.includes(m.id)).every(m=>m.me||num(m.p.rd)===this.lb.s)}
  notReady(){return this.list().filter(m=>this.lb.w?.includes(m.id)&&num(m.p.rd)!==this.lb.s).map(m=>m.me?this.me.n:m.n)}
  end(msg){if(!this.alive)return;this.leave();this.G.ended(msg)}
  leave(){if(!this.alive)return;this.alive=false;clearTimeout(this.ct);try{this.off?.();this.offc?.()}catch{}if(this.host)ns.presence({rm:null}).catch(()=>{});this.room.leave().catch(()=>{})}}
// 部屋番号は数字6けた
export const code=()=>String(100000+crypto.getRandomValues(new Uint32Array(1))[0]%900000);
export async function find(id,ms=12000){const t=performance.now();for(;;){const p=ns?.peers().find(p=>!p.sameTab&&p.presence?.rm?.id===id);if(p)return p.peer;if(performance.now()-t>ms)return null;await new Promise(r=>setTimeout(r,150))}}
