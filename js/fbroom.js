// GitHub で遊ぶときの通信。「ローグ・アセント オンライン」と同じ Firebase の中に, 専用の場所 live/t10_… を使う。
// net.js が使う room と同じ形 (presence / peers / onPeers / join / leave) にそろえてある
const SEND=70,BEAT=30000,OLD=100000,PRE='t10_';
const load=u=>new Promise((ok,ng)=>{const s=document.createElement('script');s.src=u;s.onload=ok;s.onerror=()=>ng(Error(u));document.head.append(s)});
const J=x=>JSON.parse(JSON.stringify(x));
export async function openRooms(){
  const base=new URL('../vendor/',import.meta.url).href;for(const f of ['app','auth','database'])await load(base+'firebase-'+f+'-compat.js');
  const {FB_CONFIG}=await import('./fbconfig.js'),fb=window.firebase,app=fb.apps.length?fb.app():fb.initializeApp(FB_CONFIG),auth=app.auth(),db=app.database();
  const user=await new Promise(r=>{const un=auth.onAuthStateChanged(u=>{un();r(u)},()=>r(null))})||(await auth.signInAnonymously()).user;
  let skew=0,on=false;const cs=new Set();db.ref('.info/serverTimeOffset').on('value',s=>{skew=s.val()||0});
  db.ref('.info/connected').on('value',s=>{on=!!s.val();for(const f of cs)try{f(on)}catch(e){console.warn(e)}});
  const parse=v=>{const o={};let at=0;for(const k in v||{}){if(k==='at'){at=v[k];continue}try{o[k]=JSON.parse(v[k])}catch(e){}}return{o,at}};
  const id=user.uid+'_'+Math.random().toString(36).slice(2,8);   // 入口でも部屋の中でも同じ番号(部屋主の見分けに使う)
  async function mk(name){
    const ref=db.ref('live/'+PRE+name),mine=ref.child(id),P=new Map(),L=new Set();let pr={},sent={},tm=0,last=0,beat=0,dead=false,used=false,sch=0,d={j:new Set(),u:new Set(),l:[]};
    const me=()=>({peer:id,isMe:true,sameTab:true,kind:'viewer',presence:pr}),fresh=p=>Date.now()+skew-p.at<OLD,all=()=>[me(),...[...P.values()].filter(fresh)],get=i=>i===id?me():P.get(i);
    const fl=()=>{sch=0;const c={peers:all(),joined:[...d.j].map(get).filter(Boolean),updated:[...d.u].filter(i=>!d.j.has(i)).map(get).filter(Boolean),left:d.l};d={j:new Set(),u:new Set(),l:[]};for(const f of [...L])try{f(c)}catch(e){console.error(e)}},q=()=>{if(!sch&&!dead)sch=setTimeout(fl,12)};
    const put=s=>{if(s.key===id)return;const {o,at}=parse(s.val()),nw=!P.has(s.key);P.set(s.key,{peer:s.key,isMe:false,sameTab:false,kind:'viewer',presence:o,at:at||Date.now()+skew});(nw?d.j:d.u).add(s.key);q()},del=s=>{const o=P.get(s.key);if(o){P.delete(s.key);d.l.push(o);q()}},er=e=>console.warn('通信',e.code||e.message);
    // はじめに今いる人をまとめて受け取る
    const first=await ref.once('value');first.forEach(s=>{put(s)});for(const [k,p] of [...P])if(!fresh(p)){P.delete(k);d.j.delete(k)}
    ref.on('child_added',put,er);ref.on('child_changed',put,er);ref.on('child_removed',del,er);
    function flush(){tm=0;if(dead||!on||!used)return;last=performance.now();const up={};for(const k in pr){const v=JSON.stringify(pr[k]);if(sent[k]!==v&&v.length<7900){sent[k]=v;up[k]=v}}for(const k in sent)if(!(k in pr)){delete sent[k];up[k]=null}
      if(Date.now()-beat>BEAT){beat=Date.now();up.at=fb.database.ServerValue.TIMESTAMP}if(Object.keys(up).length)mine.update(up).catch(er)}
    const re=async v=>{if(!v||dead)return;try{await mine.onDisconnect().remove()}catch(e){}sent={};beat=0;flush()};cs.add(re);if(on)await mine.onDisconnect().remove().catch(()=>{});
    const iv=setInterval(()=>{flush();let x=0;for(const [k,p] of [...P])if(!fresh(p)){P.delete(k);d.l.push(p);x=1}if(x)q()},8000),bye=()=>{try{mine.remove()}catch(e){}};addEventListener('pagehide',bye);
    return{name,async presence(x){const n={...pr,...J(x)};for(const k in n)if(n[k]===null)delete n[k];pr=n;used=true;d.u.add(id);q();if(!tm)tm=setTimeout(flush,Math.max(0,SEND-(performance.now()-last)))},
      peers:all,onPeers(f){L.add(f);d.j=new Set([id,...P.keys()]);q();return()=>L.delete(f)},connected:()=>on,onConnection(f){const g=v=>{if(!dead)f(v)};cs.add(g);setTimeout(()=>g(on),0);return()=>cs.delete(g)},
      async leave(){if(dead)return;dead=true;clearInterval(iv);clearTimeout(tm);cs.delete(re);removeEventListener('pagehide',bye);ref.off('child_added',put);ref.off('child_changed',put);ref.off('child_removed',del);L.clear();try{await Promise.all([mine.remove(),mine.onDisconnect().cancel()])}catch(e){}}}}
  // つながるまで少し待つ
  if(!on)await new Promise((ok,ng)=>{const t=setTimeout(()=>{cs.delete(f);ng(Error('timeout'))},12000),f=v=>{if(v){clearTimeout(t);cs.delete(f);ok()}};cs.add(f)});
  const lob=await mk('lobby');return{...lob,join:n=>mk(n)}}
