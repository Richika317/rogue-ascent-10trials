// 宿命札: 戦い方が変わる札。効果はここにまとめる。main.js から 当てた時/ジャスト/回復 などの合図をもらう
import * as THREE from 'three';
const V=(x,y,z)=>new THREE.Vector3(x,y,z),rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),{sin,cos,PI}=Math;
// k:印 n:名前 d:説明 i:絵 c:色 h:そのキャラだけ
export const FUDA=[
 {k:'rai',n:'雷返し',d:'ジャスト回避すると、敵に雷が落ちる',i:'paralysis'},
 {k:'kagami',n:'鏡の盾',d:'ジャストガードすると、光がはね返って体幹を大きくけずる',i:'spw4_v2'},
 {k:'ren',n:'連なる刃',d:'12回当てるたびに、光の刃がとんで追いうちする',i:'spw4_r1'},
 {k:'kage',n:'影の反撃',d:'ジャストのあとの反撃が、もう一度当たる',i:'gravity'},
 {k:'hoshi',n:'流れ星',d:'空中の攻撃を当てると、星が落ちてくる',i:'spw4_a1'},
 {k:'tomoshi',n:'灯の光',d:'癒しの灯の光が広がって、まわりの敵にも当たる。使うMPもへる',i:'heal'},
 {k:'gake',n:'崖っぷち',d:'HPが30%以下の間、攻撃力が1.4倍になる',i:'attack'},
 {k:'fushi',n:'不死鳥',d:'倒れても1回だけ、HP30%で立ち上がる（1戦に1回）',i:'spw4_p2'},
 {k:'utage',n:'崩しの宴',d:'体幹を崩している間、すべての攻撃に追いうちがつく',i:'atkdown'},
 {k:'michi',n:'星の導き',d:'ジャストを3回出すたびに、QとEがすぐ使える',i:'magic'},
 {k:'oi',n:'追いかける竜巻',d:'竜巻が消えたあと、もう1つ生まれて敵を追いかける',i:'magup',h:'elfin'},
 {k:'kudaki',n:'氷くだき',d:'凍った敵に雷か竜巻を当てると、氷がくだけて大ダメージ。氷はとける',i:'spw4_m3',h:'elfin'},
 {k:'raiu',n:'五つの雷',d:'エクスライトニングの雷が、3本から5本になる',i:'spw4_m2',h:'elfin'},
 {k:'hinoko',n:'消えない火',d:'火の玉が当たると、敵が3秒もえつづける',i:'spw4_m1',h:'elfin'},
 {k:'yon',n:'四つ目の太刀',d:'トリプルラッシュの最後に、大きな十字斬りが出る',i:'spw4_w2',h:'astral'},
 {k:'toge',n:'盾のとげ',d:'盾で攻撃を受けると、敵にはね返す',i:'spw4_w3',h:'astral'},
 {k:'honoo',n:'もえる剣',d:'通常攻撃の最後の一撃で、炎がふき上がる',i:'atkup',h:'astral'}];
// 店で鍛えた時(2回まで): 追いうちは 1回ごとに +35%。save.lv[k]=回数, st.k[k]=1+回数
export const MAXLV=2;const W1='追いうちの威力 +35%',W2='追いうちの威力 +70%';
export const LV={rai:['雷の威力 +35%','雷の威力 +70%'],kagami:['はね返す光の威力 +35%','はね返す光の威力 +70%'],ren:['光の刃の威力 +35%','光の刃の威力 +70%'],kage:[W1,W2],hoshi:['星の威力 +35%','星の威力 +70%'],tomoshi:['光の威力 +35%','光の威力 +70%'],gake:['攻撃力が 1.5倍になる','攻撃力が 1.6倍になる'],fushi:['HP50%で立ち上がる','HP70%で立ち上がる'],utage:[W1,W2],michi:['QとEに加えて MPも15回復','ジャスト2回ごとに発動（MPも15回復）'],oi:['竜巻の威力 +35%','竜巻の威力 +70%'],kudaki:['氷がくだける威力 +35%','氷がくだける威力 +70%'],raiu:['増えた雷の威力 +35%','増えた雷の威力 +70%'],hinoko:['もえる威力 +35%','もえる威力 +70%'],yon:['十字斬りの威力 +35%','十字斬りの威力 +70%'],toge:[W1,W2],honoo:['炎の威力 +35%','炎の威力 +70%']};
export const BASE=100;   // save.cards の番号: 100+ が この札(0〜10は 前の数字の札)
const by=Object.fromEntries(FUDA.map(f=>[f.k,f]));
// まだ持っていない札から3枚
export function draw3(cards,hero){const L=FUDA.map((f,i)=>i).filter(i=>(!FUDA[i].h||FUDA[i].h===hero)&&!cards.includes(BASE+i));for(let i=L.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[L[i],L[j]]=[L[j],L[i]]}
  // 自分のキャラだけの札が残っていれば 1枚は出す
  const own=L.findIndex(i=>FUDA[i].h);if(own>2)[L[0],L[own]]=[L[own],L[0]];return L.slice(0,3).map(i=>BASE+i)}
export const cardOf=i=>FUDA[i-BASE];
export const cardHTML=(f)=>`<img src="img/fn_${f.i}.webp" alt=""><b${f.i.startsWith('spw4')?' class="sp"':''}>${f.n}</b><span>${f.d}</span>`;
// 光だけ(仲間の画面でも使う)
export const honooFx=(fx,b)=>{for(let i=0;i<7;i++){const m=fx.fireball(),a=i/7*6.283,R=b.radius*rnd(.5,1.1),L=rnd(.4,.65);fx.add(m,L,k=>{m.position.set(b.pos.x+cos(a+k)*R,.3+k*b.h*.9,b.pos.z+sin(a+k)*R);m.scale.setScalar(Math.max(.01,(1-k*k)*.75));m.material.uniforms.t.value=k*L+i})}};
export const starFx=(fx,a,z,hit)=>{const m=fx.fireball('#ffd84a');m.scale.setScalar(.42);let e=0;fx.add(m,.34,k=>{const g=Math.min(1,k/.8);m.position.lerpVectors(a,z,g);fx.burst(2,m.position,{c:'#fff0a8',v:1,up:0,g:0,life:.35,size:.4});if(g>=1&&!e){e=1;m.visible=false;fx.burst(22,z,{c:'#ffe27a',v:9,up:3,life:.5,size:.5});fx.flash(z,{r:1.6,c:'#ffe9a0',life:.16});hit?.()}})};
export class Fuda{
  constructor(X){this.X=X;this.reset()}
  reset(){this.q=[];this.n=0;this.j=0;this.used=0;this.burn=0;this.bt=0}
  has(k){return !!this.X.st?.k?.[k]}
  pw(k){return 1+.35*((this.X.st?.k?.[k]||1)-1)}
  late(t,f){this.q.push({t,f})}
  on(){const {X}=this;return X.mode==='fight'&&X.b&&X.b.hp>0&&!X.b.out}
  dmg(m,po=0,o={}){if(this.on())this.X.dmg(m,po,{x:1,...o})}
  step(dt){const {X}=this;for(const e of [...this.q]){e.t-=dt;if(e.t<=0){this.q.splice(this.q.indexOf(e),1);if(this.on())e.f()}}
    if(this.burn>0&&this.on()){const b=X.b;this.burn-=dt;this.bt-=dt;X.fx.burst(2,V(b.pos.x+rnd(-1,1)*b.radius*.8,b.pos.y+rnd(.2,b.h*.8),b.pos.z+rnd(-1,1)*b.radius*.8),{c:Math.random()<.5?'#ff9a3a':'#ff5a1a',v:.8,up:2.6,g:-1,life:.5,size:.55});if(this.bt<=0){this.bt=.5;this.dmg(.24*this.pw('hinoko'),0,{snd:0})}}}
  // 攻撃が当たった
  hit(m,big,c){const {X}=this,{p,b,fx}=X;
    if(this.has('ren')&&++this.n>=12){this.n=0;this.late(.1,()=>{const M=X.mid();for(let i=0;i<3;i++)fx.slash(M,p.yaw+(i-1)*.5,{r:b.radius+3-i*.4,tilt:[.9,-.8,.05][i],flip:i===1,c:['#ffe9a8','#a8dcff','#ffffff'][i],life:.34,ang:3.2,w:.4});fx.burst(30,M,{c:'#ffe9a8',v:12,up:2,life:.5});X.au.sfx('triple',{v:.8,rate:1.15});this.dmg(1.7*this.pw('ren'),4,{big:true,snd:0})})}
    if(this.has('utage')&&b.broken>0)this.late(.16,()=>{const M=X.mid();M.x+=rnd(-1,1);M.y+=rnd(-1,1);fx.slash(M,rnd(6),{r:1.8,tilt:rnd(-1,1),c:'#ffd36a',life:.2,w:.3});this.dmg(m*.3*this.pw('utage'),0,{snd:0})});
    if(this.has('kage')&&c==='ctr'&&p.st==='ctr')this.late(.3,()=>{const M=X.mid();for(const s of [-1,1])fx.slash(M,p.yaw,{r:b.radius+2.8,tilt:s*.9,flip:s>0,c:'#b48aff',life:.4,ang:3.2,w:.5});fx.burst(34,M,{c:'#9a6aff',v:11,up:2,life:.6,size:.45});X.au.sfx('triple',{v:.9,rate:.85});this.dmg(3*this.pw('kage'),6,{big:true,snd:0})});
    if(this.has('hoshi')&&p.st==='atk'&&p.pos.y>.4&&X.T-(this.ht||-9)>.7){this.ht=X.T;for(let i=0;i<3;i++)this.star(i*.09)}
    if(this.has('honoo')&&big&&p.st==='atk')this.late(.12,()=>{X.tell?.('honoo');fx.pillar(b.pos,{r:b.radius+.4,h:7,c:'#ff7a2a',life:.55});honooFx(fx,b);fx.burst(40,V(b.pos.x,.4,b.pos.z),{c:'#ff9a3a',v:7,up:9,life:.7,size:.55});X.au.sfx('fire',{v:.8});this.dmg(1.5*this.pw('honoo'),2,{big:true,snd:0})});
    if(this.has('kudaki')&&big&&b.frz>0&&b.frz<4.7&&!this.kd){this.kd=1;this.late(.02,()=>{this.kd=0;fx.flash(X.mid(),{r:b.radius+2,c:'#dff6ff',life:.25});X.thaw();this.dmg(9*this.pw('kudaki'),10,{big:true,c:'ctr',snd:0})})}}
  star(d){const {X}=this;this.late(.05+d,()=>{const {b,fx}=X,z=V(b.pos.x+rnd(-1,1)*b.radius*.7,b.pos.y+b.h*.5,b.pos.z+rnd(-1,1)*b.radius*.7),a=V(z.x+rnd(-4,4),z.y+11,z.z+rnd(-4,4));X.tell?.('star',a,z);starFx(fx,a,z,()=>{X.au.sfx('shot',{v:.7,rate:1.2});this.dmg(.75*this.pw('hoshi'),2,{snd:0})})})}
  // エルフィンの魔法が当たった: 0火 3竜巻
  el(k,i,n){const {X}=this,{b,fx}=X;if(k===0&&this.has('hinoko')){this.burn=3;this.bt=Math.min(this.bt||.5,.5)}
    if(k===3&&i===n-1&&this.has('oi'))this.late(.25,()=>{const a=rnd(6.28),s=V(b.pos.x+cos(a)*6,.6,b.pos.z+sin(a)*6);fx.spell(3,s,V(b.pos.x,1,b.pos.z),{T:.5,s:.8,at:()=>V(b.pos.x,b.pos.y+1,b.pos.z),hit:(i,n)=>{if(!i)X.au.sfx('mh3',{v:.7});this.dmg(.17*this.pw('oi'),.4,{snd:0})}})})}
  just(kind){const {X}=this,{p,b,fx}=X;
    if(this.has('rai')&&kind==='d')this.late(.18,()=>{fx.bolt({x:b.pos.x,z:b.pos.z},{c:'#ffe14a',h:20,life:.5,w:.12});fx.flash(X.mid(),{r:2.6,c:'#ffe88a',life:.16});fx.burst(40,X.mid(),{c:'#ffe85b',v:13,up:3,life:.5});fx.ring(b.pos,{r:7,c:'#ffe14a',life:.45,w:.25});X.au.sfx('thunder',{v:.9});this.dmg(3*this.pw('rai'),5,{big:true,snd:0})});
    if(this.has('kagami')&&kind==='g')this.late(.05,()=>{const q=V(p.pos.x,p.pos.y+1.1,p.pos.z),M=X.mid();for(let i=-1;i<2;i++)fx.line(q,V(M.x+i*.7,M.y+rnd(-.6,.6),M.z),{c:i?'#bfe0ff':'#ffffff',w:i?.14:.26,life:.3});fx.flash(M,{r:2.2,c:'#e0f0ff',life:.18});fx.burst(36,M,{c:'#d8ecff',v:12,up:2,life:.5});X.au.sfx('laser',{v:.55,rate:1.3});this.dmg(1.6*this.pw('kagami'),14,{big:true,snd:0})});
    const ml=X.st?.k?.michi||1;if(this.has('michi')&&++this.j>=(ml>2?2:3)){this.j=0;if(ml>1)p.mp=Math.min(100,p.mp+15);if(p.cdA>0||p.cdB>0){p.cdA=p.cdB=0;fx.ring(p.pos,{r:3.5,c:'#8ab8ff',life:.5,w:.2});fx.burst(24,V(p.pos.x,p.pos.y+.6,p.pos.z),{c:'#bcd6ff',v:3,up:4,g:0,life:.8})}}}
  heal(){const {X}=this,{p,b,fx}=X;if(!this.has('tomoshi'))return;fx.ring(p.pos,{r:9,c:'#9affb4',life:.6,w:.35});fx.pillar(p.pos,{r:3,h:9,c:'#8affb0',life:.6});fx.burst(70,V(p.pos.x,.8,p.pos.z),{c:'#c8ffd4',v:15,up:3,life:.7,size:.5});X.au.sfx('tomoshi',{v:.9});if(Math.hypot(b.pos.x-p.pos.x,b.pos.z-p.pos.z)<b.radius+8)this.dmg(5*this.pw('tomoshi'),12,{big:true,snd:0})}
  thorn(D){if(!this.has('toge'))return;const {X}=this,{p,fx}=X;this.late(.05,()=>{const q=V(p.pos.x,p.pos.y+1.1,p.pos.z),M=X.mid();for(let i=0;i<5;i++)fx.line(q,V(M.x+rnd(-1,1),M.y+rnd(-1,1),M.z+rnd(-1,1)),{c:'#ffc06a',w:.12,life:.26});fx.burst(26,M,{c:'#ffc880',v:10,up:2,life:.45});X.au.sfx('crit',{v:.8});this.dmg(2.6*this.pw('toge'),6,{big:true,snd:0})})}
  // トリプルラッシュのあと
  *yon(A){const {p,b,fx}=A,m=A.mid();p.yaw=A.toB();A.pose('k3h',60);A.face('shout',.4);yield .1;for(const s of [-1,1]){fx.slash(m,p.yaw,{r:b.radius+4.2,tilt:s*.78,flip:s>0,c:'#ff8a3a',life:.5,ang:3.4,w:.8});fx.slash(m,p.yaw,{r:b.radius+3.4,tilt:s*.78,flip:s>0,c:'#fff2c8',life:.34,ang:3.1,w:.4})}fx.ring(b.pos,{r:9,c:'#ffb060',life:.5,w:.3});fx.burst(60,m,{c:'#ffc070',v:15,up:4,life:.6,size:.55});A.sfx('crit');A.shake(.8);A.stop(.12);this.dmg(5*this.pw('yon')*(p.hp<=p.max*.5?1.5:1),8,{big:true,snd:0});yield .3}
  // 倒れる時: true なら立ち上がる
  save(){if(!this.has('fushi')||this.used)return false;this.used=1;const {p,fx,au}=this.X;p.hp=p.max*[.3,.5,.7][(this.X.st?.k?.fushi||1)-1];p.inv=2.6;fx.pillar(p.pos,{r:2.4,h:12,c:'#ff9a3a',life:1.2});fx.ring(p.pos,{r:8,c:'#ffb45a',life:.7,w:.3});fx.feathers(V(p.pos.x,p.pos.y+1.2,p.pos.z),{n:26,c:'#ffb03a',c2:'#ff5a1a',v:5,r:1.4,life:1.8,s:.8});fx.burst(80,V(p.pos.x,1,p.pos.z),{c:'#ffc870',v:11,up:6,life:.9,size:.5});au.sfx('burst');au.sfx('fire',{v:.8,rate:.8});return true}
  get edge(){const p=this.X.p;return this.has('gake')&&p.hp>0&&p.hp<=p.max*.3}
}
// ---- 評価: 時間35 + 受けたダメージ35 + ジャスト30 = 100点 ----
export function rank(t,cnt,max){const c=x=>Math.max(0,Math.min(1,x)),J=cnt.jg+cnt.jd+(cnt.jj||0),per=J/Math.max(1,t/60),A=[Math.round(35*c((270-t)/180)),Math.round(35*c(1-(cnt.dm||0)/(max*1.6))),Math.round(30*c(per/7))],s=A[0]+A[1]+A[2],r=s>=80?'S':s>=60?'A':s>=38?'B':'C';
  const low=[35-A[0],35-A[1],30-A[2]],w=low.indexOf(Math.max(...low)),nx={A:80,B:60,C:38}[r];
  return{s,r,A,J,tip:r==='S'?'文句なし！':`${{A:'S',B:'A',C:'B'}[r]}まで あと${nx-s}点　${['もっと早く倒すと上がります','受けるダメージをへらすと上がります','ジャストを多く出すと上がります'][w]}`}}
export const RK={S:4,A:3,B:2,C:1};
