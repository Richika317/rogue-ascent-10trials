// 音: audio/manifest.json にある音源(ElevenLabs)を使う。作り方は boss/oto.py(録音の重ね + 物の鳴り方の計算)
let C,master,sfxBus,musBus,buf={},man={},mus={},mbuf={},noise;
const VAR={mr0:['mr0','mr0b'],mr1:['mr1','mr1b'],mr2:['mr2','mr2b'],mr3:['mr3','mr3b','mr3c'],mh0:['mh0','mh0b'],mh1:['mh1','mh1b'],mh2:['mh2','mh2b'],fth:['fth1','fth2','fth3'],fta:['fta1','fta2','fta3'],ftp:['ftp1','ftp2','ftp3'],hit:['hit1','hit2','hit3','hit4'],swing:['sw1','sw2','sw5'],heavy:['sw4'],spin:['sw3'],st:['st1','st2'],sth:['sth1','sth2'],step:['step1','step2','step3','step4'],guard:['guard','guard2'],dodge:['dodge','dodge2'],bswing:['bswing','bswing2'],slam:['slam','slam2'],quake:['quake','quake2'],fire:['fire','fire2'],ice:['ice','ice2'],thunder:['thunder','thunder2']},vi={};
export const vol={sfx:.8,bgm:.6};
export async function init(){
  if(C){C.resume();return}
  C=new (window.AudioContext||window.webkitAudioContext)();master=C.createDynamicsCompressor();master.connect(C.destination);
  sfxBus=C.createGain();musBus=C.createGain();sfxBus.connect(master);musBus.connect(master);setVol();
  noise=C.createBuffer(1,C.sampleRate*2,C.sampleRate);const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
  try{const j=await(await fetch('audio/manifest.json')).json();man=j.sfx||{};mus=j.bgm||{}}catch{man={}}
  ready=true;if(want){const w=want;want=null;cur=null;bgm(w.n,w.boss)}
  for(const k in man)fetch('audio/'+man[k]).then(r=>r.arrayBuffer()).then(b=>C.decodeAudioData(b)).then(b=>{buf[k]=b}).catch(()=>{});
}
export function setVol(){if(!C)return;sfxBus.gain.value=vol.sfx;musBus.gain.value=vol.bgm}
export const idle=()=>!C||C.state==='suspended'&&!paused;let paused=false,ready=false;
export function suspend(on){paused=!!on;if(C)on?C.suspend():C.resume()}
export function muffle(on){}
// 仮の効果音: [種類,開始Hz,終了Hz,長さ,音量,...]
const S={swing:[['n',1800,500,.16,.35]],heavy:[['n',1200,200,.32,.5],['s',300,90,.25,.2]],hit:[['n',900,200,.09,.7],['q',240,70,.1,.35]],crit:[['n',1400,120,.3,.8],['s',160,40,.35,.8],['t',1400,500,.2,.2]],
 jguard:[['t',2100,2080,.7,.4],['t',3170,3150,.5,.25],['n',5000,2000,.06,.6],['s',220,60,.18,.5]],guard:[['q',220,120,.12,.35],['n',700,200,.1,.5]],jdodge:[['s',700,90,.7,.45],['t',1800,2600,.5,.12]],dodge:[['n',700,2200,.16,.3]],
 warn:[['t',1760,1760,.22,.34],['t',2637,2637,.16,.14]],warnred:[['w',330,310,.34,.26],['w',466,440,.34,.2]],heal:[['t',660,990,.5,.22],['t',990,1480,.8,.16]],dash:[['n',600,4200,.22,.45],['s',220,900,.18,.2]],burst:[['s',120,900,.6,.4],['n',400,5000,.7,.35],['t',880,1760,1,.16]],
 break:[['n',6000,600,.8,.7],['s',110,40,1.2,.9],['t',523,515,1.4,.3]],slam:[['s',120,32,.5,1],['n',500,70,.5,.8]],bswing:[['n',500,120,.35,.55]],fire:[['n',900,90,.7,.8],['s',90,40,.4,.5]],ice:[['n',7000,2500,.35,.4],['t',2300,1500,.3,.2],['t',3100,1900,.4,.15]],thunder:[['n',4000,80,.7,.9],['q',90,40,.4,.4]],
 laser:[['w',900,180,.6,.25],['n',2500,900,.6,.3]],shot:[['s',900,300,.16,.25]],warp:[['s',200,1400,.14,.25],['s',1400,120,.2,.25]],roar:[['w',110,55,1.1,.5],['n',500,150,1.1,.55]],charge:[['w',70,330,1.6,.22],['n',200,1800,1.6,.22]],hurt:[['q',180,60,.2,.5],['n',600,120,.16,.6]],ok:[['t',880,880,.2,.22],['t',1320,1320,.34,.16]],lose:[['s',220,82,1.8,.4]],win:[['t',523,523,.9,.2],['t',659,659,1.2,.2],['t',784,784,1.6,.2],['t',1046,1046,2.2,.2]],jump:[['n',900,1700,.1,.18]]};
const T={s:'sine',t:'triangle',q:'square',w:'sawtooth'},alt={heavy:['dash',.8],jguard:null,bswing:null,jump:['dodge',1.3]};
const last={},run={},live={};
// 同じ音が すばやく続く時(氷の柱が並んで出る など): 1発目だけ はっきり、あとは間をあけて やわらかく小さく。「かかかか」を防ぐ
const GAP={mh3:.09,st:.15,step:.17,fth:.2,fta:.18,ftp:.15,ice:.17,thunder:.17,fire:.17,slam:.16,quake:.18,shot:.1,laser:.2,warn:.32,warnred:.32,warnlow:.32,warnwide:.4,guard:.09,jguard:.09,hit:.06,crit:.09,triple:.07,sth:.08,stb:.12,shatter:.25,frost:.4,lightning:.16,burst:.2,charge:.25,bswing:.12,dash:.1,warp:.12,crack:.1};
export function sfx(n,{v=1,rate=1}={}){window.__sl?.(n,v,rate);
  if(!C||C.state!=='running')return;const now=C.currentTime,k0=n,gap=now-(last[n]??-9),mn=GAP[n]||.035;if(gap<mn)return;last[n]=now;const rep=run[n]=!/^(st$|step|ft|bswing)/.test(n)&&gap<mn*3.2&&mn>.05?(run[n]||0)+1:0;rate*=.95+Math.random()*.1;if(VAR[n]&&buf[VAR[n][0]]){vi[n]=((vi[n]||0)+1)%VAR[n].length;n=VAR[n][vi[n]]}
  if(buf[n]){const s=C.createBufferSource(),g=C.createGain();s.buffer=buf[n];s.playbackRate.value=rate;g.gain.value=v;let q=s;if(rep&&(mn>=.1)){const f=C.createBiquadFilter(),u=v*Math.max(.34,.62-rep*.05);f.type='lowpass';f.frequency.value=2600-Math.min(rep,5)*260;g.gain.setValueAtTime(0,now);g.gain.linearRampToValueAtTime(u,now+.035);s.connect(f);q=f}q.connect(g).connect(sfxBus);const l=live[k0]||(live[k0]=[]);l.push(g);if(l.length>4){const o=l.shift();o.gain.cancelScheduledValues(now);o.gain.setTargetAtTime(0,now,.05)}s.onended=()=>{const i=l.indexOf(g);if(i>=0)l.splice(i,1)};s.start();return}
  if(man[n])return; // 録音がある音は 読みこみ前に 機械の音で代わりをしない
  for(const [k,a,b,l,q] of S[n]||S.hit){const g=C.createGain();g.gain.setValueAtTime(q*v*.6,now);g.gain.exponentialRampToValueAtTime(.001,now+l);g.connect(sfxBus);
    if(k==='n'){const s=C.createBufferSource(),f=C.createBiquadFilter();s.buffer=noise;f.type='bandpass';f.Q.value=.8;f.frequency.setValueAtTime(a*rate,now);f.frequency.exponentialRampToValueAtTime(b*rate,now+l);s.connect(f).connect(g);s.start(now,Math.random());s.stop(now+l)}
    else{const o=C.createOscillator();o.type=T[k];o.frequency.setValueAtTime(a*rate,now);o.frequency.exponentialRampToValueAtTime(b*rate,now+l);o.connect(g);o.start(now);o.stop(now+l)}}
}
let cur=null,want=null;
export function stopBgm(f=1){if(!cur)return;const c=cur;cur=null;clearInterval(c.iv);c.g.gain.cancelScheduledValues(C.currentTime);c.g.gain.setValueAtTime(c.g.gain.value,C.currentTime);c.g.gain.linearRampToValueAtTime(0,C.currentTime+f);setTimeout(()=>{c.src?.forEach(s=>{try{s.stop()}catch{}});c.g.disconnect()},f*1000+100)}
// 曲は端を重ねて繋ぐ
export function bgm(n,boss=0){
  if(!C||!ready){want={n,boss};return}if(cur&&cur.n===n&&cur.boss===boss)return;stopBgm(.8);want={n,boss};
  if(mus[n]&&!mbuf[n]){const me=cur={n,boss,g:C.createGain(),src:[]};fetch('audio/'+mus[n]).then(r=>r.arrayBuffer()).then(b=>C.decodeAudioData(b)).then(b=>{for(const k in mbuf)if(k!=='title')delete mbuf[k];mbuf[n]=b;if(cur===me){cur=null;bgm(n,boss)}}).catch(()=>{delete mus[n];if(cur===me){cur=null;bgm(n,boss)}});return}
  const g=C.createGain();g.gain.value=0;g.gain.linearRampToValueAtTime(1,C.currentTime+.6);g.connect(musBus);const me=cur={n,boss,g,src:[]};
  if(mbuf[n]){want=null;const b=mbuf[n],X=1.6;let at=C.currentTime+.05;const go=()=>{while(at<C.currentTime+4){const s=C.createBufferSource(),q=C.createGain();s.buffer=b;q.gain.setValueAtTime(0,at);q.gain.linearRampToValueAtTime(1,at+(me.src.length?X:.05));q.gain.setValueAtTime(1,at+b.duration-X);q.gain.linearRampToValueAtTime(0,at+b.duration);s.connect(q).connect(g);s.start(at);me.src.push(s);at+=b.duration-X}};go();me.iv=setInterval(go,1000);return}
  // 仮BGM(簡易シーケンサ)
  const title=n==='title',bpm=title?76:138+boss*5,st=60/bpm/4,root=[38,40,41,43,36,42,39,37,38,40][boss%10],prog=[[0,3,-4,-2],[0,-2,-4,-5],[0,5,3,-2]][boss%3],sc=[0,2,3,5,7,8,10,12,14,15];
  let i=0,at=C.currentTime+.1,seed=boss*7+3;const R=()=>(seed=(seed*16807)%2147483647)/2147483647,mel=Array.from({length:32},()=>R()<.62?sc[Math.floor(R()*10)]:null);
  const no=(m,t,l,ty,v,cut=3000)=>{const o=C.createOscillator(),q=C.createGain(),f=C.createBiquadFilter();o.type=ty;o.frequency.value=440*2**((m-69)/12);f.type='lowpass';f.frequency.value=cut;q.gain.setValueAtTime(v,t);q.gain.exponentialRampToValueAtTime(.001,t+l);o.connect(f).connect(q).connect(g);o.start(t);o.stop(t+l)};
  const dr=(t,a,l,v)=>{const s=C.createBufferSource(),q=C.createGain(),f=C.createBiquadFilter();s.buffer=noise;f.type='highpass';f.frequency.value=a;q.gain.setValueAtTime(v,t);q.gain.exponentialRampToValueAtTime(.001,t+l);s.connect(f).connect(q).connect(g);s.start(t,Math.random());s.stop(t+l)};
  me.iv=setInterval(()=>{while(at<C.currentTime+.3){const s=i%16,ch=root+prog[Math.floor(i/32)%4];
    if(title){if(s%4===0)no(ch+24+sc[(i/4)%5*1|0],at,1.4,'triangle',.12);if(s===0)no(ch,at,3,'sine',.22);if(s%8===6)no(ch+36+(mel[i/2%32|0]||0),at,1.8,'sine',.07)}
    else{if(s%4===0){const o=C.createOscillator(),q=C.createGain();o.frequency.setValueAtTime(150,at);o.frequency.exponentialRampToValueAtTime(42,at+.1);q.gain.setValueAtTime(.5,at);q.gain.exponentialRampToValueAtTime(.001,at+.2);o.connect(q).connect(g);o.start(at);o.stop(at+.2)}
      if(s%8===4)dr(at,1600,.16,.24);dr(at,7000,.04,s%2?.05:.09);if(s%2===0)no(ch,at,.16,'sawtooth',.18,700);if([0,3,6,10,12].includes(s))for(const k of [12,15+(boss%3===1),19])no(ch+k,at,.2,'sawtooth',.045,1800);
      const m=mel[(i>>1)%32];if(s%2===0&&m!==null&&(i>>7)%2)no(ch+36+m,at,.3,'square',.05,2600);no(ch+24+sc[(i*3+(i>>4))%8],at,.1,'triangle',.05)}
    at+=st;i++}},80);
}
export const missing=()=>Object.keys(S).filter(k=>!man[k]);
