// 10体のボス。技はジェネレータで書き、yield 秒 で待つ。
// A: 戦闘API { b,p,L,ph,sp,tele,orb,ring,beam,haz,step,leap,blink,pose,spin,fx,sfx,shake,say,fate,at,dir,rnd,burst }
const PI=Math.PI,{sin,cos}=Math;
// ---- 汎用技 ----
function* combo(A,seq,{r=5.5,ang=140,dmg=9,gap=.12,step=3}={}){
  const fz=A.rnd()<.4;let qi=0;for(const q of seq){if(++qi===seq.length&&fz)A.fate(q[2]*A.sp);const [w,s,t,o={}]=q,T=t*A.sp,R=o.r||r,K=o.ang||ang;
    A.track(true);A.pose(w,o.k||9);
    A.tele({shape:o.shape||'cone',r:R,ang:K,r0:o.r0||0,len:o.len,w:o.w,T,dmg:o.dmg||dmg,red:o.red,follow:'boss',lock:.2,
      fire:()=>{if(o.shape!=='line')A.fx.slash(A.at(0,A.h*.42),A.b.yaw,{r:R*1.02,c:A.c,ang:K/180*PI,w:.5,life:.3,tilt:o.tilt??(s.endsWith('m')?.25:-.25),flip:s==='s1'||s==='s1m'?s==='s1m':true});o.fx&&o.fx();A.shake(.18)}});
    yield Math.max(.05,T-.13);A.track(false);A.pose(s,34);A.sfx('bswing');A.step(o.step??step,.16);yield .13+gap+(o.gap||0)}
  yield .22*A.sp}
function* slam(A,{r=5,T=1,dmg=12,rings=0,red,pose=['w3','s3'],f=3.2,after}={}){
  T*=A.sp;A.track(true);A.pose(pose[0],8);A.tele({shape:'circle',r,T,dmg,red,follow:'boss',f,lock:.22,fire:q=>{A.burst(q.x,q.z,r);A.sfx('slam');A.shake(.5)}});
  yield T-.12;A.track(false);A.pose(pose[1],36);yield .16;
  for(let i=0;i<rings;i++){A.ring({x:A.b.pos.x,z:A.b.pos.z,spd:11+A.L*4,dmg:dmg*.7});A.sfx('slam',{v:.6});yield .55*A.sp}
  if(after)yield* after(A);yield .3*A.sp}
function* leap(A,{r=5.5,T=1.15,dmg=13,n=1,rings=0,fate}={}){
  for(let i=0;i<n;i++){const t=T*A.sp*(i?.78:1);A.track(true);A.pose('crouch',10);if(!A.b.def.set||A.b.def.set==='biped')A.pose('wT',10);yield .25*A.sp;
    if(fate&&i===n-1)A.fate(t);A.pose('jump',12);A.sfx('jump',{rate:.6});
    const q=A.tele({shape:'circle',r,T:t,dmg,follow:'player',lock:.42,fire:q=>{A.burst(q.x,q.z,r);A.sfx('slam');A.shake(.6)}});
    A.leap(q,t,4+r*.5);yield t-.12;A.pose('s3',30);yield .2;if(rings&&i===n-1)for(let k=0;k<rings;k++){A.ring({x:A.b.pos.x,z:A.b.pos.z,spd:12,dmg:dmg*.7});yield .5}}
  yield .25*A.sp}
function* charge(A,{n=1,T=.85,dmg=12,w=3,red,fate,len=26}={}){
  for(let i=0;i<n;i++){const t=T*A.sp*(i?.72:1);A.track(true);A.pose('wT',10);if(A.beast)A.pose('crouch',10);if(fate&&i===n-1)A.fate(t);
    A.tele({shape:'line',len,w,T:t,dmg,red,follow:'boss',lock:.24,sweep:.2});
    yield t-.05;A.track(false);A.pose('dash',30);A.sfx('dash',{rate:.7});A.fx.burst(14,A.at(0,1),{c:A.c,v:5});A.step(len*.75,.3,true);yield .36;A.shake(.2)}
  A.pose('idle',7);yield .35*A.sp}
function* fan(A,{n=5,spread=60,waves=1,spd=10,dmg=8,gap=.5,homing=0,size=.4,red}={}){
  A.track(true);A.pose('cast',9);A.sfx('charge',{v:.35,rate:1.7});yield .55*A.sp;
  for(let k=0;k<waves;k++){A.pose(k%2?'s2':'s1',26);A.sfx('shot');const y=A.dir()+(k%2?spread/n/2/57.3:0);
    for(let i=0;i<n;i++)A.orb({a:y+(n>1?(i/(n-1)-.5):0)*spread/57.3,spd:spd*(1+A.L*.25),dmg,homing,size,red});yield gap*A.sp;A.pose('cast',12)}
  A.pose('idle',7);yield .2*A.sp}
function* nova(A,{n=18,waves=3,spd=7,dmg=8,gap=.55,twist=.17}={}){A.pose('both',9);A.sfx('charge',{v:.35,rate:1.7});yield .6*A.sp;
  for(let k=0;k<waves;k++){A.sfx('shot',{rate:.8});A.fx.ring(A.at(0,.1),{r:4,c:A.c});for(let i=0;i<n;i++)A.orb({a:i/n*2*PI+k*twist,spd,dmg});yield gap*A.sp}A.pose('idle',7);yield .3*A.sp}
function* rain(A,{n=6,gap=.32,r=2.6,T=.95,dmg=9,mode='player',red}={}){
  A.track(true);A.pose('cast',9);A.sfx('charge',{v:.3,rate:1.6});yield .4*A.sp;
  for(let i=0;i<n;i++){let x,z;if(mode==='player'){const o=i%3===0?0:A.rnd(4),a=A.rnd(2*PI);x=A.p.pos.x+cos(a)*o;z=A.p.pos.z+sin(a)*o}
    else if(mode==='spiral'){const a=i*.75,q=3+i*.62;x=A.b.pos.x+cos(a)*q;z=A.b.pos.z+sin(a)*q}else{const a=A.rnd(2*PI),q=A.rnd(19);x=cos(a)*q;z=sin(a)*q}
    A.tele({shape:'circle',x,z,r,T:T*A.sp,dmg,red,fire:q=>{A.burst(x,z,r);A.sfx(A.es);A.shake(.2)}});yield gap*A.sp}
  A.pose('idle',7);yield T*A.sp*.6}
function* wave(A,{n=6,lanes=1,gap=.14,r=2.2,dmg=10,spread=30,red}={}){A.track(true);A.pose('w3',9);yield .55*A.sp;A.track(false);A.pose('s3',30);A.sfx('slam',{v:.7});const y=A.dir();
  for(let i=0;i<n;i++){for(let l=0;l<lanes;l++){const a=y+(lanes>1?(l/(lanes-1)-.5):0)*spread/57.3*(lanes-1),d=2.6+i*r*1.35,x=A.b.pos.x+sin(a)*d,z=A.b.pos.z+cos(a)*d;A.tele({shape:'circle',x,z,r,T:.62*A.sp,dmg,red,fire:()=>{A.burst(x,z,r);A.sfx(A.es,{v:.7})}})}yield gap}
  yield .6*A.sp}
function* donut(A,{seq='io',r=6,T=.95,dmg=12,R=20,gap=.12}={}){A.track(false);
  for(const s of seq){const t=T*A.sp;A.pose(s==='i'?'w3':'both',9);A.tele(s==='i'?{shape:'circle',x:A.b.pos.x,z:A.b.pos.z,r,T:t,dmg,red:1,fire:q=>{A.fx.pillar({x:q.x,z:q.z},{r,c:A.c,h:7});A.sfx(A.es);A.shake(.4)}}:{shape:'donut',x:A.b.pos.x,z:A.b.pos.z,r:R,r0:r,T:t,dmg,red:1,fire:q=>{A.fx.ring({x:q.x,y:0,z:q.z},{r:R,r0:r,c:A.c,w:.4,life:.6});A.sfx(A.es);A.shake(.4)}});
    yield t-.1;A.pose(s==='i'?'s3':'cross',30);yield .1+gap}yield .35*A.sp}
function* cross(A,{n=4,rep=3,T=.95,w=2.4,dmg=11,len=24,twist=.4,center=0}={}){A.pose('cast',8);A.track(false);let a0=A.dir();
  for(let k=0;k<rep;k++){const t=T*A.sp*(k?.85:1),x=center?0:A.b.pos.x,z=center?0:A.b.pos.z;A.sfx('charge',{v:.25,rate:2});
    for(let i=0;i<n;i++)A.tele({shape:'line',x,z,yaw:a0+i*2*PI/n,len,w,T:t,dmg,red:1,quiet:i>0,fire:q=>{A.fx.line(A.v(x,1,z),A.v(x+sin(q.yaw)*len,1,z+cos(q.yaw)*len),{c:A.c,w:w*.42,life:.4});if(!i){A.sfx('laser',{v:.7});A.shake(.3)}}});
    yield t;A.pose(k%2?'both':'cross',26);a0+=twist;yield .1}
  A.pose('idle',7);yield .3*A.sp}
function* rays(A,{n=5,gap=.22,T=.8,w=1.8,dmg=9,aim=1}={}){A.pose('cast',9);yield .3*A.sp; // 画面外から貫く線
  for(let i=0;i<n;i++){const a=A.rnd(2*PI),o=aim&&i%2===0?0:A.rnd(-5,5),px=A.p.pos.x+cos(a)*o,pz=A.p.pos.z-sin(a)*o,x=px-sin(a)*22,z=pz-cos(a)*22;
    A.tele({shape:'line',x,z,yaw:a,len:44,w,T:T*A.sp,dmg,fire:()=>{A.fx.line(A.v(x,1,z),A.v(x+sin(a)*44,1,z+cos(a)*44),{c:A.c,w:w*.35});A.sfx(A.es,{v:.6})}});yield gap*A.sp}
  A.pose('idle',7);yield T*A.sp*.7}
function* sweep(A,{n=1,dur=2.6,spd=1.1,w=1.5,len=24,dmg=12,warn=.9,pose='breath'}={}){A.track(true);A.pose(A.beast?pose:'both',8);A.sfx('charge',{v:.6});const s=A.rnd()<.5?1:-1;yield .2;A.track(false);
  const y=A.dir()-s*(n>1?PI/n:1.0);A.say2&&0;for(let i=0;i<n;i++)A.beam({yaw:y+i*2*PI/n,rot:s*spd*(1+A.L*.25),warn:warn*A.sp,dur,w,len,dmg,face:n===1});
  yield warn*A.sp;A.sfx('laser');yield dur+.1;A.pose('idle',7);yield .5*A.sp}
function* blinks(A,{n=3,T=.62,r=5,ang=150,dmg=10,red}={}){
  for(let i=0;i<n;i++){A.sfx('warp');A.blink(3.2+A.b.radius);const t=T*A.sp*(i===n-1?1.35:1),m=i%2?'m':'';A.pose('w1'+m,20);A.track(true);
    A.tele({shape:'cone',r,ang,T:t,dmg,red:red||(i===n-1&&A.L>.6),follow:'boss',lock:.18,fire:()=>A.fx.slash(A.at(0,A.h*.4),A.b.yaw,{r,c:A.c,ang:ang/57.3,flip:!!m,tilt:m?.4:-.4})});
    yield t-.1;A.track(false);A.pose('s1'+m,36);A.sfx('bswing');A.step(2,.14);yield .24}yield .35*A.sp}
function* hazards(A,{n=3,spd=5,dur=6,r=1.3,dmg=8,kind='wind'}={}){A.pose('both',9);A.sfx(A.es,{v:.6});yield .5*A.sp;const y=A.dir();for(let i=0;i<n;i++)A.haz({a:y+(i-(n-1)/2)*.8,spd:spd*(1+A.L*.2),dur,r,dmg,kind});A.pose('idle',7);yield .5*A.sp}
function* clones(A,{n=4,gap=.35,T=.75,w=2.2,dmg=10}={}){A.pose('cast',10);A.sfx('warp');yield .3;
  for(let i=0;i<n;i++){const a=A.rnd(2*PI),x=A.p.pos.x-sin(a)*9,z=A.p.pos.z-cos(a)*9,g=A.ghost(x,z,a);A.tele({shape:'line',x,z,yaw:a,len:18,w,T:T*A.sp,dmg,fire:()=>{g.go(18);A.sfx('dash',{rate:1.1,v:.8});A.fx.line(A.v(x,1,z),A.v(x+sin(a)*18,1,z+cos(a)*18),{c:A.c,w:.7})}});yield gap*A.sp}
  yield T*A.sp*.8;A.pose('idle',7)}
// j: 地を走る技(跳ばないと当たる) / g: 場ぜんぶを打つ技(逃げ場なし。ジャストガードかジャスト回避だけで防げる)
function* beats(A,seq,{T=1.35,dmg=9}={}){A.track(true);A.sfx('charge',{v:.45,rate:seq[0]==='j'?1.1:.8});A.hint(seq[0]);let last='';
  for(let i=0;i<seq.length;i++){const j=seq[i]==='j',t=Math.max(j?(last==='j'?1.0:.92):.8,T*A.sp*(i?.72+A.rnd()*.2:1)*(j?1:1.12));
    A.pose(j?(A.beast||i%2===0?'w3':'lowW'):'judge',i?14:8);if(!j)A.fx.pillar(A.b.pos,{r:1.4,h:12,c:'#c878ff',life:t});
    A.tele({shape:'circle',x:0,z:0,r:A.R,T:t,dmg:dmg*(j?1:1.25),low:j,wide:!j,fire:()=>{const P=A.b.pos;if(j){A.fx.ring(P,{r:30,c:'#7fd8ff',life:.55,w:.35});A.fx.ring(P,{r:18,c:'#fff',life:.35,w:.2});for(let k=0;k<10;k++){const a=k*.628+i,d=4+k%3*5;A.fx.burst(5,A.v(P.x+sin(a)*d,.2,P.z+cos(a)*d),{c:'#9fe0ff',v:3,up:4,life:.5})}A.sfx('quake');A.shake(.6)}
      else{A.fx.ring(P,{r:32,c:'#d58cff',life:.6,w:.5});A.fx.flash(A.at(0,A.h*.5),{r:9,c:'#e6b8ff',life:.35});for(let k=0;k<8;k++){const a=k*.785+i*.4;A.fx.pillar({x:sin(a)*13,z:cos(a)*13},{r:1.5,h:12,c:A.c,life:.5})}A.sfx('judge');A.shake(.75)}}});
    yield t-.12;A.track(false);A.pose(j?(A.beast||i%2===0?'s3':'lowS'):'judgeS',38);yield .12;last=seq[i];yield .06;A.track(true)}
  yield .45*A.sp}
// 足もとを払う: 近くにいるほど早く来る低い一回転
function* reap(A,{r=9.5,n=1,T=.95,dmg=10}={}){A.hint('j');for(let i=0;i<n;i++){const t=Math.max(i?.95:.8,T*A.sp);A.track(true);A.pose('lowW',11);A.tele({shape:'circle',r,T:t,dmg,low:1,follow:'boss',fire:()=>{A.fx.slash(A.at(0,.4),A.b.yaw,{r,c:'#6fd0ff',ang:6.28,w:.35,life:.35,tilt:0});A.fx.ring(A.b.pos,{r,c:'#8fdcff',life:.4});A.shake(.3)}});yield t-.13;A.track(false);A.pose('lowS',38);A.sfx('bswing',{rate:.8});yield .22}yield .35*A.sp}
// 低い光の棒が回る: 来るたびに跳ぶ
function* scythe(A,{n=2,dur=3.6,spd=1.9,dmg=9}={}){A.hint('j');A.track(false);A.pose('lowW',9);A.sfx('charge',{v:.5});const s=A.rnd()<.5?1:-1,y=A.dir()+s*PI/n;for(let i=0;i<n;i++)A.beam({yaw:y+i*2*PI/n,rot:-s*spd,warn:.9*A.sp,dur,w:.7,len:26,dmg,low:1});yield .9*A.sp;A.pose('lowS',20);A.sfx('laser',{v:.7});yield dur+.1;A.pose('idle',7);yield .4*A.sp}
function* ult(A,name,body){A.say(name);A.track(false);A.pose('roar',8);A.sfx('charge');A.sfx('roar',{v:A.beast||A.L<.15?.9:.35,rate:A.beast?1:1.5});A.fx.pillar(A.b.pos,{r:3,h:16,c:A.c,life:1.2});A.shake(.5);yield 1.15;yield* body;yield* beats(A,FIN[A.b.def.id]||'j',{T:1.45});A.pose('idle',6);yield 1.6-A.L*.6}
const seq=function*(...g){for(const x of g)yield* x};
const m=(f,range='any',w=1)=>({f,range,w});
// ゴーレム: 渾身の拳。大きくためてから、正面へまっすぐ打ちおろす
function* overKnuckle(A,{big=0}={}){const t=(big?1.55:1.4)*A.sp;A.track(true);A.pose('knuW',6);A.sfx('charge',{v:.7,rate:.7});A.fx.burst(24,A.at(1,A.h*.9),{c:A.c,v:4,up:2});
  A.tele({shape:'line',len:big?17:13,w:big?6:4.6,T:t,dmg:big?17:15,follow:'boss',f:0,lock:.3,fire:q=>{for(let i=1;i<5;i++){const d=i*(big?3.6:2.8),x=q.x+sin(q.yaw)*d,z=q.z+cos(q.yaw)*d;A.burst(x,z,1.7)}A.sfx('quake');A.shake(.8)}});
  yield t-.13;A.track(false);A.pose('knuS',40);A.step(2.2,.14);yield .18;if(big||A.ph>1)A.ring({x:A.b.pos.x+sin(A.b.yaw)*4,z:A.b.pos.z+cos(A.b.yaw)*4,spd:12,dmg:8});yield .6*A.sp;A.pose('idle',5);yield .3*A.sp}
// 岩を引きぬいて投げる
function* rockThrow(A){A.track(true);for(let k=0;k<1+(A.ph>1?1:0);k++){A.pose(k%2?'w3':'w1',8);A.sfx('charge',{v:.35,rate:.8});yield .75*A.sp;A.pose(k%2?'s3':'s1',30);A.sfx('bswing');const y=A.dir(),n=k?5:3;for(let i=0;i<n;i++)A.orb({a:y+(i-(n-1)/2)*.27,spd:12,dmg:9,size:.75});yield .45*A.sp}A.pose('idle',7);yield .3*A.sp}
// オークキング: 怒号(まわりを吹き飛ばす赤い円) / 大斧の衝撃波 / 王の怒号乱舞(怒りに任せた4連撃)
function* warCry(A){A.track(true);A.pose('roarW',9);yield .3*A.sp;A.tele({shape:'circle',r:5.6,T:.95*A.sp,dmg:11,red:1,follow:'boss',f:0,fire:q=>{A.sfx('roar',{v:.9,rate:.9});for(let i=0;i<3;i++)A.fx.ring({x:q.x,y:.2+i*.5,z:q.z},{r:8+i*2.5,c:A.c,life:.45+i*.1,w:.3});A.shake(.6)}});yield .85*A.sp;A.pose('roar',26);yield .7*A.sp;A.pose('idle',7);yield .2*A.sp}
function* axeWave(A){for(let k=0;k<(A.ph>1?2:1);k++){A.track(true);A.pose('w3',9);A.sfx('charge',{v:.4,rate:.9});const t=(k?.7:1)*A.sp;yield t-.1;A.track(false);A.pose('s3',40);A.sfx('slam');A.shake(.5);const y=A.dir();
  for(let i=0;i<8;i++){for(const o of A.ph>2?[-.36,0,.36]:[0]){const d=2.6+i*2.3,x=A.b.pos.x+sin(y+o)*d,z=A.b.pos.z+cos(y+o)*d;A.tele({shape:'circle',x,z,r:1.6,T:.5*A.sp,dmg:10,quiet:i>0,fire:()=>{A.burst(x,z,1.3);A.sfx('slam',{v:.45})}})}yield .085}yield .35*A.sp}yield .5*A.sp}
function* ranbu(A){const S=[['w1','s1'],['w1m','s1m'],['w1','s1'],['w3','s3']];for(let i=0;i<4;i++){const [w,s]=S[i],T=(i===3?.95:i?.52:.8)*A.sp,last=i===3;A.track(true);A.pose(w,i?22:10);
  A.tele({shape:last?'circle':'cone',r:last?6:6.4,ang:170,T,dmg:last?15:10,follow:'boss',f:last?2.4:0,lock:.16,fire:q=>{if(last){A.burst(q.x,q.z,5);A.shake(.8);A.sfx('quake')}else{A.fx.slash(A.at(0,A.h*.42),A.b.yaw,{r:6.4,c:A.c,ang:3,w:.6,life:.3,tilt:i%2?.3:-.3,flip:!(i%2)});A.shake(.3)}}});
  yield Math.max(.05,T-.12);A.track(false);A.pose(s,40);A.sfx('bswing');A.step(3.2,.14);yield .22}A.ring({x:A.b.pos.x,z:A.b.pos.z,spd:14,dmg:8});yield .6*A.sp}
// 炎竜: 火球 / 炎の息 / 竜牙の捕食 / 紅蓮の翼 / 炎の再生
const maw=(A,f=3.4,h=.74)=>A.at(f,A.h*h);
function* fireBall(A){const n=1+A.ph;A.track(true);for(let i=0;i<n;i++){A.pose('fireW',i?16:8);A.sfx('charge',{v:.4,rate:1.1+i*.15});for(let k=0;k<4;k++){A.fx.burst(4,maw(A,2.6,.86),{c:'#ffb050',v:2,up:1,g:0,life:.35});yield (i?.10:.17)*A.sp}A.pose('spit',44);A.sfx('fire');const y=A.dir();for(const o of A.ph>2?[-.24,0,.24]:[0])A.orb({a:y+o,spd:13,dmg:11,size:1.0,homing:.6,fire:1,y:A.h*.72});A.fx.flash(maw(A),{r:2.4,c:'#ffd080'});A.fx.burst(20,maw(A),{c:'#ff8a3a',v:7,up:1,g:0,life:.5});yield .34*A.sp}A.pose('idle',6);yield .3*A.sp}
function* fireBreath(A,{n=5}={}){A.track(true);A.pose('fireW',8);A.sfx('charge',{v:.7,rate:.8});const t=1.05*A.sp;A.tele({shape:'cone',r:10,ang:64,T:t,dmg:9,follow:'boss',lock:.25});for(let k=0;k<6;k++){A.fx.burst(5,maw(A,2.4,.9),{c:'#ffb050',v:2.4,up:1,g:0,life:.4});yield (t-.14)/6}A.track(false);A.pose('fire',30);yield .10;A.sfx('fire',{v:1});A.shake(.3);A.fx.flame({r:2.7,life:n*.30+.35,len:10,sw:.30,sp:4.2});yield .04;
  for(let i=0;i<n;i++){if(i)A.tele({shape:'cone',r:10,ang:64,T:.3,dmg:5,follow:'boss',quiet:1,soft:1});if(i%2)A.sfx('fire',{v:.6,rate:.9});A.shake(.14);for(let k=0;k<3;k++){const y=A.b.yaw+A.rnd(-.5,.5),d=A.rnd(4,11);A.fx.burst(4,A.v(A.b.pos.x+sin(y)*d,.2,A.b.pos.z+cos(y)*d),{c:'#ff8a3a',v:2,up:4,g:1,life:.6,size:.6});yield .1}}
  A.pose('idle',6);yield .55*A.sp}
function* fangBite(A){const n=A.ph>1?2:1;for(let i=0;i<n;i++){const t=(i?.75:1.1)*A.sp;A.track(true);A.pose('knuW',i?14:7);A.sfx('charge',{v:.5,rate:.8});A.tele({shape:'line',len:10,w:4,T:t,dmg:15,red:i===1,follow:'boss',f:0,lock:.22,fire:q=>{A.fx.flash(A.at(4.4,1.2),{r:2.6,c:'#ffd0a0'});A.fx.burst(26,A.at(4.4,1),{c:'#ff6a3a',v:8,up:2,life:.5});A.sfx('slam');A.shake(.5)}});yield t-.13;A.track(false);A.pose('knuS',42);A.step(3.4,.13);A.sfx('bswing',{rate:.8});yield .3}yield .5*A.sp;A.pose('idle',6);yield .2*A.sp}
function* crimsonWing(A,{big=0}={}){const n=(big?3:1)+(A.ph>1?1:0);for(let i=0;i<n;i++){A.track(true);A.pose('judge',i?14:7);A.sfx('charge',{v:.6});const t=(i?.8:1.15)*A.sp;A.tele({shape:'cone',r:11,ang:130,T:t,dmg:12,follow:'boss',lock:.2,fire:()=>{for(let k=0;k<3;k++)A.fx.slash(A.at(0,1+k*.9),A.b.yaw,{r:7+k*2,c:k?'#ff9a4a':'#ffd890',ang:2.3,w:.8,life:.4,flip:k%2});A.shake(.45)}});yield t-.12;A.track(false);A.pose('cross',36);A.sfx('fire');yield .12;const y=A.b.yaw,k=5+A.ph*2;for(let j=0;j<k;j++)A.orb({a:y+(j-(k-1)/2)*.22,spd:9+(j%2)*2,dmg:7,size:.5,fire:1});for(let j=0;j<8;j++){const a=y+(j-3.5)*.28;A.fx.burst(6,A.v(A.b.pos.x+sin(a)*5,.8,A.b.pos.z+cos(a)*5),{c:'#ff7a3a',v:5,up:4,g:2,life:.6})}yield .3*A.sp}A.pose('idle',6);yield .5*A.sp}
// しっぽの一回転: 体ごと回って, まわり全部をなぎ払う
function* tailSpin(A,{n=1}={}){for(let i=0;i<n;i++){const t=(i?.8:1.05)*A.sp;A.track(true);A.pose('spinW',i?14:8);A.sfx('charge',{v:.45,rate:.8});A.tele({shape:'circle',r:7.2,T:t,dmg:13,red:1,follow:'boss',f:0,fire:()=>{A.fx.slash(A.at(0,.9),A.b.yaw,{r:7.4,c:A.c,ang:6.28,w:.4,life:.5,tilt:0});A.fx.ring(A.b.pos,{r:10,c:'#ffb070',life:.5,w:.25});A.shake(.5)}});yield t-.16;A.track(false);A.pose('spin',30);A.sfx('bswing',{rate:.65});for(let k=0;k<12;k++){const a=A.b.yaw+PI-k/12*2*PI;A.fx.burst(4,A.v(A.b.pos.x+sin(a)*5,.25,A.b.pos.z+cos(a)*5),{c:k%2?'#ff9a4a':'#e8c8b0',v:3,up:2.5,g:-3,life:.6,size:.5});yield .05}A.pose('idle',6);yield .35*A.sp}yield .4*A.sp}
function* rekindle(A){A.b.healN=(A.b.healN||0)+1;A.track(false);A.say('炎の再生');A.pose('roarW',7);A.sfx('charge',{v:.7,rate:.7});yield .7;A.pose('roar',18);A.sfx('roar',{v:.9});for(let i=0;i<8;i++){A.b.hp=Math.min(A.b.max*.62,A.b.hp+A.b.max*.008);A.fx.pillar(A.b.pos,{r:2.6,h:9,c:'#ff9a4a',life:.4});A.fx.burst(10,A.at(0,A.h*.4),{c:'#ffb060',v:5,up:5,g:0,life:.6});yield .16}A.pose('idle',6);yield .5}
// 骸骨王: 魂の火 / 骨の槍 / 墓場の波 / (第2) 王剣の衝撃波 / 王の剣舞
function* soulFire(A,{n=6}={}){A.track(true);A.pose('both',8);A.sfx('charge',{v:.5,rate:.9});for(let i=0;i<5;i++){A.fx.burst(8,A.at(0,A.h*.75),{c:A.c,v:3,up:2,g:0,life:.6,spread:1.4});yield .13*A.sp}A.pose('cross',22);A.sfx('fire',{rate:.8});for(let i=0;i<n;i++){A.orb({a:A.dir()+(i%2?1:-1)*(.35+.22*Math.floor(i/2)),spd:7.5,dmg:8,size:.55,homing:1.5,fire:1,y:A.h*.55});yield .09}A.pose('idle',6);yield .5*A.sp}
function* boneSpear(A,{n=6,gap=.26}={}){A.track(true);A.pose('raiseW',8);A.sfx('charge',{v:.5,rate:.7});yield .55*A.sp;A.pose('raise',22);A.sfx('slam',{v:.6});for(let i=0;i<n;i++){const o=i%3===0?0:A.rnd(1.5,4.5),a=A.rnd(2*PI),x=A.p.pos.x+cos(a)*o,z=A.p.pos.z+sin(a)*o;A.tele({shape:'circle',x,z,r:2.1,T:.9*A.sp,dmg:10,fire:()=>{A.burst(x,z,2);A.sfx('slam',{v:.5,rate:1.3});A.shake(.2)}});if(i%4===3)A.pose('raise',22);yield gap*A.sp}yield .7*A.sp;A.pose('idle',6);yield .3*A.sp}
function* graveWave(A){A.track(true);A.pose('w3',8);A.sfx('charge',{v:.5,rate:.8});yield .75*A.sp;A.track(false);A.pose('s3',36);A.sfx('slam');A.shake(.45);const y=A.dir(),L=A.ph>1?[-.42,0,.42]:[-.2,.2];for(let i=0;i<8;i++){for(const o of L){const d=2.8+i*2.3,x=A.b.pos.x+sin(y+o)*d,z=A.b.pos.z+cos(y+o)*d;A.tele({shape:'circle',x,z,r:1.7,T:.55*A.sp,dmg:9,quiet:i>0,fire:()=>{A.burst(x,z,1.5);A.sfx('slam',{v:.35,rate:1.2})}})}yield .09}yield .6*A.sp;A.pose('idle',6);yield .3*A.sp}
function* kingWave(A,{n=A.ph>2?2:1}={}){for(let k=0;k<n;k++){const v=k%2;A.track(true);A.pose(v?'w1':'w3',v?14:9);A.sfx('charge',{v:.5});const t=(k?.65:.95)*A.sp;A.tele({shape:'line',len:18,w:3,T:t,dmg:13,follow:'boss',lock:.25,red:v,fire:q=>{for(let i=1;i<7;i++){const x=q.x+sin(q.yaw)*i*2.7,z=q.z+cos(q.yaw)*i*2.7;A.fx.pillar({x,z},{r:1.1,h:6-i*.5,c:A.c,life:.5});A.fx.burst(8,A.v(x,.4,z),{c:A.c,v:5,up:4,life:.6})}A.fx.line(A.at(2,.8),A.v(q.x+sin(q.yaw)*20,.8,q.z+cos(q.yaw)*20),{c:A.c,w:.7,life:.4});A.sfx('quake',{v:.7});A.shake(.55)}});yield t-.13;A.track(false);A.pose(v?'s1':'s3',38);A.sfx('bswing',{rate:.8});yield .4}A.pose('idle',6);yield .5*A.sp}
function* swordDance(A,{n=3+A.ph}={}){const S=[['w1','s1'],['w1m','s1m'],['spinW','spin'],['w1','s1'],['w1m','s1m'],['w3','s3']];for(let i=0;i<n;i++){const l=i===n-1,[w,s]=l?S[5]:S[i%5],T=(l?.95:i?.5:.8)*A.sp,f=s==='spin';A.track(true);A.pose(w,i?22:10);A.tele({shape:l?'circle':'cone',r:l?6:7,ang:f?360:165,T,dmg:l?14:9,follow:'boss',f:l?2.6:0,lock:.16,fire:q=>{if(l){A.burst(q.x,q.z,4.5);A.sfx('quake');A.shake(.75)}else{A.fx.slash(A.at(0,A.h*.4),A.b.yaw,{r:7,c:A.c,ang:f?6.2:3,w:.55,life:.32,tilt:i%2?.3:-.3,flip:!(i%2)});A.shake(.3)}}});yield Math.max(.05,T-.12);A.track(false);A.pose(s,40);A.sfx('bswing');A.step(3.2,.14);yield f?.34:.2}yield .6*A.sp;A.pose('idle',6);yield .3*A.sp}
// 闇の騎士: 影渡り斬り / 斬撃波 / 剣の雨 / (第2) 奈落断ち / 闇の旋風
function* shadowStep(A,{n=2}={}){for(let i=0;i<n;i++){A.track(false);A.fx.pillar(A.b.pos,{r:1.6,h:5,c:A.c,life:.35});A.sfx('warp',{v:.7});yield .12;A.blink(3.6);A.track(true);const l=i===n-1,w=l?'w3':i%2?'w1m':'w1',s=l?'s3':i%2?'s1m':'s1',t=(i?.72:.95)*A.sp;A.pose(w,16);A.sfx('charge',{v:.4});A.tele({shape:l?'line':'cone',len:9,w:3,r:6.6,ang:150,T:t,dmg:l?13:10,red:l,follow:'boss',f:0,lock:.18,fire:q=>{if(l){A.fx.line(A.at(1,.6),A.at(9,.6),{c:A.c,w:.6,life:.4});for(let k=1;k<5;k++)A.fx.pillar({x:q.x+sin(q.yaw)*k*2.1,z:q.z+cos(q.yaw)*k*2.1},{r:.8,h:4,c:A.c,life:.4});A.sfx('quake',{v:.5})}else A.fx.slash(A.at(0,A.h*.36),A.b.yaw,{r:6.6,c:A.c,ang:2.7,w:.55,life:.32,flip:i%2});A.shake(.35)}});yield Math.max(.05,t-.12);A.track(false);A.pose(s,42);A.sfx('bswing');A.step(1.6,.12);yield .28}yield .4*A.sp;A.pose('idle',6);yield .3*A.sp}
function* bladeWave(A,{n=2,m=1}={}){for(let i=0;i<n;i++){const v=i%2;A.track(true);A.pose(v?'w1m':'w1',i?16:9);A.sfx('charge',{v:.45});const t=(i?.6:.95)*A.sp,O=m>1?Array.from({length:m},(_,k)=>(k-(m-1)/2)*.42):[0];for(const o of O)A.tele({shape:'line',len:17,w:2.6,T:t,dmg:11,follow:o?undefined:'boss',lock:.2,yaw:A.dir()+o,quiet:!!o,fire:q=>{A.fx.crescent(A.v(q.x+sin(q.yaw)*1.5,1.1,q.z+cos(q.yaw)*1.5),q.yaw,{c:A.c,spd:42,len:18,s:1.05})}});yield Math.max(.05,t-.1);A.track(false);A.pose(v?'s1m':'s1',42);A.sfx('bswing',{rate:1.1});A.shake(.25);yield .26}yield .35*A.sp;A.pose('idle',6);yield .35*A.sp}
function* swordRain(A,{n=8,gap=.2}={}){A.track(true);A.pose('raiseW',8);A.sfx('charge',{v:.5,rate:.8});yield .5*A.sp;A.pose('raise',20);A.sfx('burst',{v:.5,rate:.7});for(let i=0;i<n;i++){const o=i%3===0?0:A.rnd(1.6,5),a=A.rnd(2*PI),x=A.p.pos.x+cos(a)*o,z=A.p.pos.z+sin(a)*o,T=Math.max(.42,.95*A.sp);A.tele({shape:'circle',x,z,r:1.9,T,dmg:10,quiet:i%2>0,fire:()=>{A.sfx('slam',{v:.4,rate:1.4});A.shake(.18)}});A.fx.fallsword(A.v(x,0,z),{c:A.c,d:T-.27,T:.28,s:A.form?1.35:1.1});if(i%4===3)A.pose('raise',20);yield gap*A.sp}yield .8*A.sp;A.pose('idle',6);yield .3*A.sp}
function* abyssCut(A,{n=1}={}){for(let i=0;i<n;i++){A.track(true);A.pose('w3',i?13:8);A.sfx('charge',{v:.7,rate:.7});const t=(i?.8:1.15)*A.sp;for(let k=0;k<4;k++)A.fx.burst(8,A.at(0,A.h*1.1),{c:A.c,v:2,up:1,g:0,life:.7,spread:1.2});A.tele({shape:'line',len:20,w:4,T:t,dmg:15,red:1,follow:'boss',lock:.25,fire:q=>{for(let j=1;j<8;j++){const x=q.x+sin(q.yaw)*j*2.6,z=q.z+cos(q.yaw)*j*2.6;A.fx.pillar({x,z},{r:1.3,h:8-j*.6,c:A.c,life:.55});A.fx.burst(9,A.v(x,.4,z),{c:A.c,v:6,up:5,life:.6})}A.ring({x:A.b.pos.x,z:A.b.pos.z,spd:12,dmg:8});A.sfx('quake',{v:.9});A.shake(.8)}});yield t-.13;A.track(false);A.pose('s3',38);A.sfx('bswing',{rate:.65});yield .5}A.pose('idle',6);yield .55*A.sp}
function* darkCyclone(A,{n=2}={}){A.track(true);A.pose('spinW',9);A.sfx('charge',{v:.6});for(let i=0;i<n;i++){const t=(i?.5:.95)*A.sp;A.tele({shape:'circle',r:6.8,T:t,dmg:11,follow:'boss',f:0,red:i===n-1,fire:()=>{A.fx.slash(A.at(0,A.h*.3),A.b.yaw,{r:7.2,c:A.c,ang:6.28,w:.5,life:.45,tilt:i%2?.12:-.12});A.fx.ring(A.b.pos,{r:9,c:A.c,life:.45,w:.18});A.shake(.45)}});yield t-.12;A.track(false);A.pose('spin',34);A.sfx('bswing',{rate:.75});A.step(3,.2);yield .34;A.track(true);if(i<n-1)A.pose('spinW',18)}for(let k=0;k<(A.ph>2?3:2);k++)A.haz({a:A.dir()+(k-.5)*1.5,spd:4.5,dur:3.2,r:1.5,dmg:7});yield .4*A.sp;A.pose('idle',6);yield .4*A.sp}
// ---- ボス定義 ----
export const BOSSES=[
{id:'golem',bk:'borg',name:'ゴーレム',title:'目ざめた岩山',line:'――岩山が、目を開ける。',fateName:'腕を駆け上がる',skin:1,set:'golem',scale:1,radius:2.0,h:4.4,speed:2.2,es:'slam',color:'#ffd9a0',el:'stone',bgm:'battle1',
 theme:{top:'#070b18',mid:'#243052',bot:'#7d90c8',fog:'#2b3654',floor:'#aab6dc',accent:'#9db8ff',sun:'#d6deff',hemi:'#a3b0dc',props:['rock','crystal','rock','broken'],mote:'#9fe08a'},
 moves:A=>[m(()=>combo(A,[['w1','s1',1.0],['w1m','s1m',.8]]),'near',2),m(()=>overKnuckle(A),'any',1.5),m(()=>slam(A,{rings:A.ph}),'near',1.5),m(()=>charge(A,{fate:1,T:1.15,w:4}),'far',1.3),m(()=>rockThrow(A),'far',1.3),m(()=>leap(A,{rings:A.ph-1,fate:1}),'any',.8),A.ph>1&&m(()=>combo(A,[['w3','s3',.95,{shape:'circle',r:4.5}],['spinW','spin',.85,{ang:360,r:5.5,red:1}]]),'near')],
 ult:A=>ult(A,'オーバーナックル',seq(overKnuckle(A,{big:1}),slam(A,{rings:3,T:1.1}),overKnuckle(A,{big:1})))},
{id:'orc',bk:'carmina',name:'オークキング',title:'荒くれの王',line:'「グオオオオォォッ！」',fateName:'大斧の柄を駆け上がる',skin:1,set:'orc',scale:.86,radius:1.7,h:5.0,speed:3.4,es:'slam',color:'#ff8a5a',el:'stone',bgm:'battle2',
 theme:{top:'#070d26',mid:'#22315e',bot:'#7a6a72',fog:'#26334a',floor:'#7f9a68',accent:'#ffb04a',sun:'#ffe2b8',hemi:'#9fb0d8',props:['lantern','rock','lantern','broken'],mote:'#ffb347'},
 moves:A=>[m(()=>combo(A,[['w1','s1',.9],['w1m','s1m',.62],['w3','s3',.85,{shape:'line',len:9,w:3.4,dmg:12}]]),'near',2),m(()=>warCry(A),'near',1.3),m(()=>axeWave(A),'far',1.5),m(()=>charge(A,{n:A.ph>1?2:1,T:.95,fate:1,w:3.4}),'far',1.4),m(()=>leap(A,{rings:1,fate:1}),'any',1),A.ph>1&&m(()=>combo(A,[['spinW','spin',.8,{ang:360,r:6}],['spinW','spin',.55,{ang:360,r:6.5}],['w3','s3',.9,{shape:'circle',r:5,red:1,dmg:13}]]),'near',1.2)],
 ult:A=>ult(A,'王の怒号乱舞',seq(warCry(A),ranbu(A),axeWave(A)))},
{id:'firedragon',bk:'dragon',name:'炎竜',title:'紅蓮の翼',line:'――空気が、焼ける匂いがした。',fateName:'角を駆け上がる',skin:1,beast:1,set:'firedragon',scale:1,radius:2.3,h:4.6,speed:3.8,es:'fire',color:'#ff7a3a',el:'fire',bgm:'battle1',
 theme:{top:'#12051a',mid:'#6b1836',bot:'#ff6a3d',fog:'#4a1630',floor:'#c49a98',accent:'#ff8a4a',sun:'#ffb58a',hemi:'#c48aa4',props:['rock','broken','rock','pillar'],mote:'#ff9a4a'},
 moves:A=>[m(()=>combo(A,[['w1','s1',.85,{r:7}],['w1m','s1m',.6,{r:7}],A.ph>1&&['w3','s3',.9,{shape:'circle',r:6.5,dmg:13}]].filter(Boolean)),'near',2),m(()=>fireBall(A),'far',2),m(()=>fireBreath(A),'any',1.6),m(()=>fangBite(A),'any',1.6),m(()=>crimsonWing(A),'any',1.3),m(()=>tailSpin(A,{n:A.ph>2?2:1}),'near',1.5),m(()=>leap(A,{n:A.ph>1?2:1,r:6.5,rings:1,fate:1}),'any',1),A.b.hp<A.b.max*.5&&(A.b.healN||0)<2&&m(()=>rekindle(A),'any',3)],
 ult:A=>ult(A,'紅蓮の翼',seq(crimsonWing(A,{big:1}),fireBreath(A,{n:8}),leap(A,{n:2,r:7,rings:2,fate:1})))},
{id:'skelking',bk:'marquis',name:'骸骨王',title:'冥府の玉座',line:'「ひざまずけ。ここが、おまえの墓だ」',fateName:'マントを駆け上がる',skin:1,set:'skelking',scale:1,radius:1.7,h:5.4,speed:3.0,es:'warp',color:'#a050ff',el:'bone',bgm:'battle2',
 forms:[{id:'skelking2',set:'skelking2',at:.5,scale:1,radius:1.8,h:5.6,color:'#ff3a55',title:'血塗れの大剣',say:'骸骨王　真の姿'}],
 theme:{top:'#0a0618',mid:'#2e1a4e',bot:'#8a5a9a',fog:'#251a3e',floor:'#a8a0bc',accent:'#a050ff',sun:'#e4d4ff',hemi:'#a898cc',props:['sword','pillar','broken','sword'],mote:'#c08aff'},
 moves:A=>A.form?[m(()=>combo(A,[['w1','s1',.85,{r:7}],['w1m','s1m',.58,{r:7}],['w3','s3',.85,{shape:'line',len:11,w:3.2,dmg:13}]]),'near',2.2),m(()=>kingWave(A),'far',1.7),m(()=>combo(A,[['spinW','spin',.8,{ang:360,r:7}],['w3','s3',.8,{shape:'circle',r:5.5,red:1,dmg:13}]]),'near',1.3),m(()=>charge(A,{n:A.ph>2?3:2,T:.8,fate:1,w:3.2}),'far',1.4),m(()=>leap(A,{rings:A.ph-1,fate:1,r:6}),'any',1.1),m(()=>soulFire(A,{n:4+A.ph}),'far',1.1),m(()=>swordDance(A),'any',1.1)]
  :[m(()=>combo(A,[['w1','s1',.85,{r:6}],['w1m','s1m',.6,{r:6}]]),'near',1.8),m(()=>soulFire(A,{n:4+A.ph*2}),'any',2),m(()=>boneSpear(A,{n:5+A.ph}),'any',1.8),m(()=>graveWave(A),'far',1.6),m(()=>donut(A,{seq:A.ph>1?'oi':'o',T:1.1}),'any',1),m(()=>charge(A,{T:1.0,fate:1,w:3}),'far',1)],
 ult:A=>A.form?ult(A,'終焉の王剣',seq(swordDance(A,{n:6}),kingWave(A,{n:3}),leap(A,{n:2,r:7,rings:1,fate:1}))):ult(A,'冥府の門',seq(boneSpear(A,{n:14,gap:.18}),soulFire(A,{n:12}),donut(A,{seq:'oio',T:.95})))},
{id:'dknight',bk:'nox',name:'闇の騎士',title:'黒鉄の誓い',line:'「剣を抜け。言葉は、もう要らぬ」',fateName:'大剣の腹を駆け上がる',skin:1,set:'dknight',scale:.94,radius:1.6,h:5.2,speed:3.9,es:'warp',color:'#ff2a48',el:'shade',bgm:'battle2',
 forms:[{id:'dknight2',set:'dknight2',at:.5,scale:1,radius:1.8,h:5.6,color:'#9a3cff',title:'奈落の大剣',say:'闇の騎士　奈落の姿'}],
 theme:{top:'#0a0710',mid:'#33142a',bot:'#a04a5a',fog:'#241624',floor:'#9c94a4',accent:'#ff3a55',sun:'#ffd8d4',hemi:'#a894b0',props:['sword','broken','pillar','sword'],mote:'#ff6a7a'},
 moves:A=>A.form?[m(()=>combo(A,[['w1','s1',.85,{r:7.4}],['w1m','s1m',.55,{r:7.4}],['spinW','spin',.7,{ang:360,r:7}],['w3','s3',.8,{shape:'line',len:12,w:3.6,dmg:14,red:1}]]),'near',2.1),m(()=>abyssCut(A,{n:A.ph>2?2:1}),'far',1.8),m(()=>darkCyclone(A,{n:A.ph}),'near',1.7),m(()=>shadowStep(A,{n:A.ph+1}),'any',1.6),m(()=>swordRain(A,{n:8+A.ph*2,gap:.17}),'any',1.3),m(()=>bladeWave(A,{n:A.ph+1,m:3}),'far',1.5),m(()=>leap(A,{rings:A.ph-1,fate:1,r:6.4}),'any',1.2),m(()=>charge(A,{n:2,T:.78,fate:1,w:3.4}),'far',1.1)]
  :[m(()=>combo(A,[['w1','s1',.8,{r:6.4}],['w1m','s1m',.5,{r:6.4}],['w3','s3',.75,{shape:'line',len:9,w:2.8,dmg:12}]]),'near',2.2),m(()=>shadowStep(A,{n:1+A.ph}),'any',1.8),m(()=>bladeWave(A,{n:1+A.ph}),'far',1.8),m(()=>swordRain(A,{n:6+A.ph*2}),'any',1.3),m(()=>charge(A,{T:.9,fate:1,w:2.8}),'far',1.2),m(()=>leap(A,{fate:1,r:5.4}),'any',.9)],
 ult:A=>A.form?ult(A,'奈落断罪',seq(swordRain(A,{n:14,gap:.12}),shadowStep(A,{n:3}),abyssCut(A,{n:3}))):ult(A,'黒鉄の誓剣',seq(shadowStep(A,{n:4}),swordRain(A,{n:12,gap:.13}),bladeWave(A,{n:3,m:3})))},
{id:'tempesta',name:'テンペスタ',title:'嵐翼の巨鳥',line:'――雲海が割れ、雷が翼の形をとる。',fateName:'背に飛び乗る',set:'bird',float:1,scale:2.7,radius:1.5,h:3.6,speed:5.4,es:'thunder',color:'#ffe45e',el:'storm',bgm:'battle2',
 theme:{top:'#0b1830',mid:'#2f5f73',bot:'#a8c9b8',fog:'#456a78',floor:'#b9ccd0',accent:'#ffe45e',sun:'#fff3b8',hemi:'#a9cbd8',props:['rock','broken','rock','lantern'],mote:'#d8f4ff'},
 moves:A=>[m(()=>charge(A,{n:2+A.ph,T:.68,fate:1,w:3.6}),'far',2),m(()=>combo(A,[['w1','s1',.65,{r:6.5}],['w1m','s1m',.48,{r:6.5}],['w3','s3',.7,{shape:'circle',r:5}]]),'near',2),m(()=>rain(A,{n:7+A.ph*3,gap:.2,r:2.3,T:.85}),'any',1.5),m(()=>hazards(A,{n:1+A.ph,spd:4.5,r:1.7}),'any',.9),m(()=>fan(A,{n:9,spread:110,waves:A.ph,spd:12}),'far',1.2),m(()=>leap(A,{n:A.ph,r:6,T:.95}),'any'),A.ph>1&&m(()=>cross(A,{n:6,rep:3,T:.8}),'any')],
 ult:A=>ult(A,'天雷万鈞',seq(hazards(A,{n:3,dur:9}),rain(A,{n:22,gap:.12,mode:'any',T:.9}),charge(A,{n:5,T:.6,w:4,fate:1}),nova(A,{n:24,waves:2})))},
{id:'ordo',name:'オルド',title:'禁書守',line:'「その頁に、おまえの名はない」',fateName:'禁書を斬り裂く',float:1,scale:2.15,radius:1.1,h:3.8,speed:3.2,es:'laser',color:'#74ffd0',el:'rune',bgm:'battle1',
 theme:{top:'#04141c',mid:'#0f4a4a',bot:'#4fa08a',fog:'#143c42',floor:'#a8c0b6',accent:'#74ffd0',sun:'#d8ffe8',hemi:'#8fc4b8',props:['books','pillar','books','arch'],mote:'#74ffd0'},
 moves:A=>[m(()=>nova(A,{n:18+A.ph*3,waves:2+A.ph,gap:.42}),'any',1.5),m(()=>sweep(A,{n:1+A.ph,spd:.95,dur:3}),'any',1.3),m(()=>cross(A,{n:4+A.ph,rep:3,T:.82}),'any',1.4),m(()=>seq(fan(A,{n:6,homing:1.8,spread:150,spd:8}),blinks(A,{n:2})),'far',1.4),m(()=>combo(A,[['w1','s1',.6,{r:6}],['s1','s2',.42,{r:6}],['w3','s3',.75,{shape:'circle',r:5.5}]]),'near',2),m(()=>rays(A,{n:8,gap:.16,T:.75}),'any'),m(()=>charge(A,{n:1,T:.75,fate:1}),'far'),A.ph>1&&m(()=>donut(A,{seq:'ioio',T:.75}),'any')],
 ult:A=>ult(A,'禁書全開',seq(cross(A,{n:8,rep:4,T:.85,twist:.2}),nova(A,{n:26,waves:5,gap:.38}),sweep(A,{n:4,dur:3.2,spd:.8}),blinks(A,{n:3})))},
{id:'nox',name:'ノクス',title:'鏡映しの宿命',line:'「登らなかった俺が、ここにいる」',fateName:'同じ剣筋で断つ',scale:1.35,radius:.6,h:2.4,speed:7,es:'warp',color:'#8f8aff',el:'shade',bgm:'battle2',
 theme:{top:'#05040f',mid:'#2a2466',bot:'#7a74d8',fog:'#221d4d',floor:'#a4a4c8',accent:'#8f8aff',sun:'#d5d2ff',hemi:'#9a96d8',props:['sword','sword','broken','crystal'],mote:'#a9a4ff'},
 moves:A=>[m(()=>combo(A,[['w1','s1',.55],['s1','s2',.36],['w3','s3',.42,{shape:'circle',r:4}],['spinW','spin',.55,{ang:360,r:5}],['wT','sT',.8,{shape:'line',len:11,w:2.4,dmg:13}]],{r:4.6,step:4,gap:.06}),'near',2.4),m(()=>blinks(A,{n:3+A.ph,T:.52,r:4.6}),'any',2),m(()=>charge(A,{n:5,T:.52,w:2.2,fate:1}),'far',1.7),m(()=>clones(A,{n:3+A.ph*2,gap:.26}),'any',1.4),m(()=>fan(A,{n:3,waves:4,spread:36,spd:15,gap:.26}),'far'),m(()=>leap(A,{n:2,r:4.5,T:.8,rings:1}),'any'),A.ph>1&&m(()=>rays(A,{n:10,gap:.13,T:.72}),'any')],
 ult:A=>ult(A,'鏡界・無明千灯',seq(clones(A,{n:10,gap:.2,T:.8}),blinks(A,{n:6,T:.46,r:4.8}),charge(A,{n:5,T:.48,w:2.4}),slam(A,{r:8,T:1.2,dmg:18,red:1,f:0})))},
{id:'dragon',name:'ラグナード',title:'天喰いの竜',line:'――塔の上には、空しかない。空は、竜のものだ。',fateName:'角を駆け上がる',set:'beast',scale:3.6,radius:2.6,h:4.4,speed:3.6,es:'fire',color:'#ff5a4a',el:'fire',bgm:'battle1',
 theme:{top:'#12051a',mid:'#6b1836',bot:'#ff6a3d',fog:'#4a1630',floor:'#c49a98',accent:'#ff5a4a',sun:'#ffb58a',hemi:'#c48aa4',props:['rock','broken','rock','pillar'],mote:'#ff7a4a'},
 moves:A=>[m(()=>combo(A,[['w1','s1',.68,{r:7.5}],['w1m','s1m',.5,{r:7.5}],['w3','s3',.75,{shape:'circle',r:7,dmg:14}]]),'near',2.2),m(()=>combo(A,[['spinW','spin',.8,{ang:360,r:8,red:1,dmg:14}]]),'near',1.2),m(()=>sweep(A,{n:1,w:2.8,dur:2.6,spd:1.05,dmg:14}),'any',1.6),m(()=>charge(A,{n:1+A.ph,T:.78,w:5,fate:1}),'far',1.5),m(()=>leap(A,{n:A.ph,r:7.5,rings:2,fate:1}),'any',1.5),m(()=>rain(A,{n:10+A.ph*4,gap:.16,r:2.7}),'any',1.3),m(()=>fan(A,{n:7,waves:3,spread:80,size:.6,spd:12}),'far',1.2),A.ph>1&&m(()=>wave(A,{lanes:5,n:7,gap:.09}),'any')],
 ult:A=>ult(A,'天墜',seq(rain(A,{n:26,gap:.1,mode:'any',r:3,T:1}),sweep(A,{n:3,w:2.4,dur:3,spd:.85,dmg:14}),leap(A,{n:3,r:8,T:.95,rings:3,fate:1})))},
{id:'morta',name:'モルタ',title:'十番目の宿命 ― 終の紡ぎ手',line:'「よく登りました。では、糸を断ちましょう」',fateName:'運命の糸を奪う',float:1,scale:2.5,radius:1.4,h:4.8,speed:5,es:'laser',color:'#ff4d6d',el:'thread',bgm:'battle1',
 theme:{top:'#020208',mid:'#251238',bot:'#e0a860',fog:'#1c1230',floor:'#e0d8d0',accent:'#ff4d6d',sun:'#fff0d0',hemi:'#b8a8d0',props:['tower','sword','arch','crystal'],mote:'#ffe0a0'},
 moves:A=>[m(()=>combo(A,[['w1','s1',.55,{r:7}],['w1m','s1m',.4,{r:7}],['both','cross',.6,{r:7.5,ang:200}],['spinW','spin',.6,{ang:360,r:7}],['w3','s3',.85,{shape:'line',len:16,w:3.4,dmg:16}]],{gap:.05}),'near',2.4),m(()=>blinks(A,{n:4,T:.5,r:6.5}),'any',1.8),m(()=>rays(A,{n:12,gap:.11,T:.75}),'any',1.6),m(()=>cross(A,{n:6+A.ph,rep:4,T:.72,twist:.25}),'any',1.4),m(()=>seq(nova(A,{n:24,waves:3,gap:.35}),charge(A,{n:2,T:.6,fate:1})),'any',1.4),m(()=>clones(A,{n:7,gap:.18}),'any',1.2),m(()=>donut(A,{seq:'ioioi',T:.68}),'any',1.2),m(()=>sweep(A,{n:4,dur:3,spd:.85}),'any'),m(()=>leap(A,{n:3,r:6,T:.8,rings:2,fate:1}),'any',1.2),A.ph>1&&m(()=>seq(hazards(A,{n:3,kind:'gear',spd:7}),fan(A,{n:9,waves:3,spread:140,homing:1.2})),'any',1.2)],
 ult:A=>ult(A,A.ph>2?'終幕・十界断糸':'糸車の檻',seq(rays(A,{n:18,gap:.09,T:.85}),cross(A,{n:8,rep:4,T:.75,twist:.2}),nova(A,{n:28,waves:4,gap:.35}),blinks(A,{n:5,T:.46,r:7}),donut(A,{seq:'oioi',T:.72}),A.ph>2?rain(A,{n:24,gap:.09,mode:'any'}):seq(),leap(A,{r:8,T:1,rings:3,fate:1})))},
];
// ---- 跳ぶ技・ジャストで受ける広範囲技の割り当て ----
const FIN={golem:'jj',orc:'gg',firedragon:'gjj',skelking:'jgj',dknight:'gjg',tempesta:'jjg',ordo:'ggj',nox:'gjgg',dragon:'jjgj',morta:'gjgjjg'};
const pick=(A,a,b,c)=>[a,b,c][A.ph-1];
const MORE={
 golem:A=>[m(()=>beats(A,pick(A,'j','jj','jjj')),'any',1.6),m(()=>beats(A,pick(A,'g','g','gg'),{T:1.6}),'any',1.1)],
 orc:A=>[m(()=>reap(A,{n:A.ph}),'near',1.6),m(()=>beats(A,pick(A,'g','gg','ggg')),'any',1.4)],
 firedragon:A=>[m(()=>beats(A,pick(A,'j','jj','jjj'),{T:1.15}),'any',1.5),m(()=>beats(A,pick(A,'g','g','gj')),'any',1.1)],
 skelking:A=>[m(()=>scythe(A,{n:A.ph>1?2:1}),'any',1.5),m(()=>beats(A,pick(A,'g','gg','gjg'),{T:1.2}),'any',1.4)],
 dknight:A=>[m(()=>reap(A,{r:9,n:A.ph}),'near',1.2),m(()=>beats(A,pick(A,'g','gj','gjg')),'any',1.4)],
 tempesta:A=>[m(()=>beats(A,pick(A,'jj','jjj','jjjj'),{T:1.1}),'any',1.5),m(()=>beats(A,pick(A,'g','gg','jgg')),'any',1.3)],
 ordo:A=>[m(()=>scythe(A,{n:1+A.ph,spd:1.6}),'any',1.5),m(()=>beats(A,pick(A,'gg','ggj','ggjg'),{T:1.2}),'any',1.5)],
 nox:A=>[m(()=>reap(A,{r:8,n:1+A.ph,T:.8}),'near',1.6),m(()=>beats(A,pick(A,'gj','gjg','jggj'),{T:1.1}),'any',1.5)],
 dragon:A=>[m(()=>beats(A,pick(A,'jj','jjj','jjjj'),{T:1.15,dmg:10}),'any',1.6),m(()=>reap(A,{r:13,n:A.ph,dmg:12}),'any',1.3),m(()=>beats(A,pick(A,'g','gg','gjg'),{dmg:10}),'any',1.3)],
 morta:A=>[m(()=>beats(A,pick(A,'jg','gjg','gjjg'),{T:1.1,dmg:10}),'any',1.7),m(()=>scythe(A,{n:2+(A.ph>1),spd:1.75}),'any',1.3),m(()=>beats(A,pick(A,'gg','ggj','gggj'),{T:1.05,dmg:10}),'any',1.3)]};
for(const d of BOSSES){const f=d.moves;d.moves=A=>[...f(A),...MORE[d.id](A)]}
// ---- 宿命札(試合後に1枚選ぶ) ----
export const CARDS=[
 {n:'刃の宿命',d:'攻撃力 +10%',f:s=>s.atk*=1.1},{n:'心臓の宿命',d:'最大HP +15',f:s=>s.hp+=15},{n:'灯の宿命',d:'癒しの灯の回復量 +25%',f:s=>s.heal*=1.25},{n:'盾の宿命',d:'ジャストガードの受付 +0.04秒',f:s=>s.jg+=.04},
 {n:'風の宿命',d:'ジャスト回避の受付 +0.04秒',f:s=>s.jd+=.04},{n:'楔の宿命',d:'体幹を削る力 +12%',f:s=>s.post*=1.12},{n:'星の宿命',d:'Eの技の威力 +20%',f:s=>s.skB*=1.2},{n:'舞の宿命',d:'Qの技の威力 +20%',f:s=>s.skA*=1.2},
 {n:'泉の宿命',d:'MPの回復 +25%',f:s=>s.mp*=1.25},{n:'鎧の宿命',d:'受けるダメージ -8%',f:s=>s.def*=.92},{n:'炎心の宿命',d:'Cの大技のあとの強化 +4秒',f:s=>s.form+=4}];
