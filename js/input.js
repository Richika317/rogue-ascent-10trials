// 操作: キーボードとコントローラーの割り当て(設定で変えられる)と, コントローラーでのメニュー操作
export const ACT=[['up','前へ動く','KeyW'],['down','後ろへ動く','KeyS'],['left','左へ動く','KeyA'],['right','右へ動く','KeyD'],['atk','攻撃','KeyJ',2],['guard','ガード','KeyK',5],['dodge','回避','ShiftLeft',1],['jump','ジャンプ','Space',0],['skA','スペシャル1','KeyQ',6],['skB','スペシャル2','KeyE',7],['heal','癒しの灯','KeyR',4],['form','大技','KeyC',10],['fate','宿命アクション','KeyF',3],['rev','蘇生（マルチ）','KeyG',3],['lock','注目の切り替え','Tab',8],['pause','一時停止','Escape',9]];
const MOVE=['up','down','left','right'],KEY='tounotou1_ctl',ALT={ShiftRight:'dodge',KeyL:'dodge',KeyP:'pause'},PALT={11:'form'},SHARE=['fate','rev'];
const def=()=>({k:Object.fromEntries(ACT.map(a=>[a[0],a[2]])),p:Object.fromEntries(ACT.filter(a=>a[3]!==undefined).map(a=>[a[0],a[3]]))});
export let C=def();try{const s=JSON.parse(localStorage.getItem(KEY)||'null');if(s)for(const g of ['k','p'])for(const n in C[g])if(typeof s[g]?.[n]===(g==='k'?'string':'number'))C[g][n]=s[g][n]}catch{}
const store=()=>{try{localStorage.setItem(KEY,JSON.stringify(C))}catch{}};
export const keyAct=code=>{const L=ACT.map(a=>a[0]).filter(n=>C.k[n]===code);return L.length?L:ALT[code]?[ALT[code]]:[]};
export const padAct=i=>{const L=Object.keys(C.p).filter(n=>C.p[n]===i);return L.length?L:PALT[i]?[PALT[i]]:[]};
export const held=(K,n)=>!!K[C.k[n]]||Object.keys(ALT).some(c=>ALT[c]===n&&K[c]&&keyAct(c).includes(n));
// 今つないでいるコントローラー(最後にさわった物)
let cur=-1,used='key';export const lastUsed=()=>used;const live=g=>g&&(g.buttons.some(b=>b.pressed)||Math.hypot(g.axes[0]||0,g.axes[1]||0)>.5);
export function gp(){const L=[...(navigator.getGamepads?.()||[])].filter(g=>g&&g.connected!==false&&g.buttons.length>5);for(const g of L)if(live(g)){cur=g.index;if(used!=='pad'){used='pad';label()}}return L.find(g=>g.index===cur)||L[0]||null}
export const keyUsed=()=>{if(used!=='key'){used='key';label()}};
const XB=['A','B','X','Y','LB','RB','LT','RT','View','Menu','L3','R3','十字↑','十字↓','十字←','十字→','Home'],PS=['×','○','□','△','L1','R1','L2','R2','Create','Options','L3','R3','十字↑','十字↓','十字←','十字→','PS','パッド'],NS=['B','A','Y','X','L','R','ZL','ZR','−','＋','L3','R3','十字↑','十字↓','十字←','十字→','Home'];
export const padName=i=>{const d=(gp()?.id||'').toLowerCase();return((/054c|dualsense|dualshock|playstation|^wireless controller/.test(d)?PS:/057e|nintendo|joy-con|pro controller/.test(d)?NS:XB)[i])||'ボタン'+(i+1)};
const KN={Space:'Space',ShiftLeft:'Shift',ShiftRight:'右Shift',ControlLeft:'Ctrl',ControlRight:'右Ctrl',AltLeft:'Alt',AltRight:'右Alt',Escape:'Esc',Enter:'Enter',Backspace:'BS',ArrowUp:'↑',ArrowDown:'↓',ArrowLeft:'←',ArrowRight:'→',Comma:',',Period:'.',Slash:'/',Semicolon:';',Quote:"'",BracketLeft:'[',BracketRight:']',Minus:'-',Equal:'=',Backquote:'`',Backslash:'\\',CapsLock:'Caps'};
export const keyName=c=>KN[c]||c.replace(/^(Key|Digit)/,'').replace(/^Numpad/,'テンキー');
const $=i=>document.getElementById(i);
// 画面の文字を, 使っているほう(キー/ボタン)に合わせる
export function label(){const f=n=>used==='pad'&&C.p[n]!==undefined?padName(C.p[n]):keyName(C.k[n]);for(const[id,n]of [['c_skA','skA'],['c_skB','skB'],['c_heal','heal'],['c_form','form'],['fate','fate'],['rev','rev']]){const e=$(id)?.querySelector('kbd');if(e){e.textContent=f(n);e.style.fontSize=e.textContent.length>3?'11px':''}}document.body.classList.toggle('pad',used==='pad');
  for(const e of document.querySelectorAll('[data-ctl]')){const n=e.dataset.ctl;e.textContent=keyName(C.k[n])+(C.p[n]!==undefined?' / '+padName(C.p[n]):'')}}
// ---- 操作の変更の画面 ----
let wait=null;export const waiting=()=>!!wait;
export function draw(){const g=gp();$('k_st').textContent=g?'コントローラー：つながっています':'コントローラー：つながっていません（つないで、どれかボタンを押してください）';const L=$('k_l');L.replaceChildren(...ACT.map(([n,t])=>{const r=document.createElement('div');r.className='kr';const s=document.createElement('span');s.textContent=t;r.append(s);for(const w of ['k','p']){const b=document.createElement('button');b.dataset.a=n;b.dataset.w=w;if(w==='p'&&C.p[n]===undefined){b.textContent='左スティック';b.disabled=true}else{b.textContent=w==='k'?keyName(C.k[n]):padName(C.p[n]);b.onclick=()=>{cancel();wait={n,w,e:b,up:false};b.textContent=w==='k'?'キーを押す':'ボタンを押す';b.classList.add('on')}}r.append(b)}return r}));label()}
export function cancel(){if(wait){wait=null;const a=document.activeElement?.dataset;draw();a?.a&&$('k_l').querySelector(`[data-a="${a.a}"][data-w="${a.w}"]`)?.focus()}}
function assign(v){const{n,w}=wait,m=C[w],old=m[n];for(const o in m)if(o!==n&&m[o]===v&&!(w==='p'&&SHARE.includes(o)&&SHARE.includes(n)))m[o]=old;m[n]=v;store();cancel()}
export function reset(){C=def();store();draw()}
addEventListener('keydown',e=>{if(!wait){keyUsed();return}e.preventDefault();e.stopImmediatePropagation();if(e.repeat)return;if(wait.w==='p'||e.code==='Escape'&&wait.n!=='pause'){cancel();return}if(/^(Meta|F\d|Arrow)/.test(e.code)||!e.code)return;assign(e.code)},true);
addEventListener('pointerdown',e=>{if(e.pointerType==='mouse')keyUsed();if(wait&&!e.target.closest('.kr'))cancel()},true);
addEventListener('gamepadconnected',()=>{if(!$('keys').hidden&&!wait)draw()});addEventListener('gamepaddisconnected',()=>{used='key';label();if(!$('keys').hidden&&!wait)draw()});
// ---- コントローラーでメニューを動かす ----
const prev={};let rep=0,dir0='';
const vis=e=>e.offsetParent!==null&&!e.disabled&&getComputedStyle(e).visibility!=='hidden';
export function menu(dt,back){const g=gp();if(!g)return;const hit=i=>{const d=!!g.buttons[i]?.pressed,r=d&&!prev[i];return r};const st=$('start');
  if(wait){if(wait.w==='p'){const any=g.buttons.findIndex(b=>b.pressed);if(!wait.up){if(any<0)wait.up=true}else if(any>=0&&any<20)assign(any)}for(let i=0;i<g.buttons.length;i++)prev[i]=g.buttons[i].pressed;return}
  const scr=st&&!st.hidden&&!st.classList.contains('off')?st:[...document.querySelectorAll('.scr')].filter(e=>!e.hidden&&e.id!=='load').pop();
  if(scr===st&&st){if([0,1,2,3,9].some(hit))st.click()}
  else if(scr){const L=[...scr.querySelectorAll('button,input')].filter(e=>vis(e)&&!e.closest('[inert]')&&!e.disabled);let f=document.activeElement;if(!L.includes(f))f=null;const first=()=>{const q=scr.querySelector('.pri2:not([hidden])');return scr.id!=='shop'&&q&&vis(q)?q:L.find(e=>e.classList.contains('pri2')&&e.closest('#sh_dlg'))||L[0]};const ax=g.axes[0]||0,ay=g.axes[1]||0,b=i=>g.buttons[i]?.pressed;let d=b(12)||ay<-.55?'u':b(13)||ay>.55?'d':b(14)||ax<-.55?'l':b(15)||ax>.55?'r':'';
    rep-=dt;if(d!==dir0){dir0=d;rep=0}if(d&&rep<=0){rep=rep===0||rep<-.3?.34:.13;if(!f)first()?.focus();else if(f.type==='range'&&(d==='l'||d==='r')){f.value=+f.value+(d==='r'?5:-5);f.dispatchEvent(new Event('input'));}
      else{const R=f.getBoundingClientRect(),cx=R.left+R.width/2,cy=R.top+R.height/2;let best=null,bs=1e9;for(const e of L){if(e===f)continue;const q=e.getBoundingClientRect(),x=q.left+q.width/2-cx,y=q.top+q.height/2-cy,m=d==='u'?-y:d==='d'?y:d==='l'?-x:x,o=d==='u'||d==='d'?Math.max(0,Math.abs(x)-(q.width+R.width)/2+8)+Math.abs(x)*.15:Math.abs(y);if(m<6)continue;const s=m+o*2.2;if(s<bs){bs=s;best=e}}best?.focus();best?.scrollIntoView({block:'nearest'})}document.body.classList.add('pad')}
    if(hit(0)){if(f&&f.tagName==='BUTTON')f.click();else if(!f)first()?.focus()}
    if(hit(1))back(scr);if(hit(9)&&scr.id==='pause')back(scr)}
  for(let i=0;i<g.buttons.length;i++)prev[i]=g.buttons[i].pressed}
export const sync=()=>{const g=gp();if(g)for(let i=0;i<g.buttons.length;i++)prev[i]=g.buttons[i].pressed};
