// 大技: ボスごとに 3つ (1: 今までの大技 / 2: 追加の大技 / 3: 奥義=えぐい技)
// dm(A,x): 受けた時に減るHPが どの層でも だいたい x になる強さ
const PI=Math.PI,{sin,cos,max,min,hypot}=Math,TAU=2*PI,R=21;
const dm=(A,x)=>x/(1.8+1.9*A.L);
const wait=(A,t,lo=.7)=>max(lo,t*(1.12-.27*A.L));   // 上の層ほど少し速い
const sun=(n,r,a0=0)=>Array.from({length:n},(_,i)=>{const q=Math.sqrt((i+.5)/n)*r,a=i*2.4+a0;return[sin(a)*q,cos(a)*q]});
const clampR=(x,z,m)=>{const l=hypot(x,z);return l>m?[x*m/l,z*m/l]:[x,z]};
// 場の真ん中へ跳んで力をためる
function* open(A,name,{dark='#05030c',t=1.9,move=true,pose=['judge','judgeS']}={}){A.track(false);A.fx.dome({c:dark,life:30});if(name)A.cut(name);A.fx.seal({x:0,z:0},{r:20,c:A.c,life:t+1.6});A.sfx('charge',{v:.9,rate:.55});A.sfx('roar',{v:.6,rate:.7});A.shake(.6);
  if(move&&hypot(A.b.pos.x,A.b.pos.z)>2){A.pose('jump',12);A.leap({x:0,z:0},.8,5);yield .82;A.sfx('slam');A.shake(.5)}
  A.pose(pose[0],7);for(let i=0;i<4;i++){A.fx.ring(A.b.pos,{r:14-i*2.5,c:A.c,life:.5,w:.2});A.fx.pillar(A.b.pos,{r:2.4,h:16,c:A.c,life:.5});A.fx.burst(14,A.at(0,A.h*.8),{c:A.c,v:7,up:4,g:0,life:.8,spread:1.5});yield t/4}}
function* close(A,t=1.5){A.pose('idle',5);A.fx.dome({off:1});yield t}
// 最後の一発: 場ぜんぶ。ジャストガードかジャスト回避。ふつうのガードでも半分以下
function* finale(A,{dmg=88,T=2.3,kind,r=6,c,n=14,pose=['judge','judgeS'],from=20}={}){const t=wait(A,T,1.9);A.hint('g');A.track(true);A.pose(pose[0],6);A.sfx('charge',{v:1,rate:.6});A.fx.seal({x:0,z:0},{r:21,c:c||A.c,life:t+.3});if(kind)A.fx.giant(kind,{x:0,z:0},{r,c:c||A.c,T:t-.42,D:.42,h0:from});
  A.tele({shape:'circle',x:0,z:0,r:R+.6,T:t,dmg:dm(A,dmg),wide:1,fire:()=>{for(const [x,z] of sun(n,R-2))A.burst(x,z,2.4,1);A.fx.nova({x:0,z:0},{r:25,c:c||A.c});A.flash(c||A.c);A.fx.flash(A.v(0,3,0),{r:16,c:'#ffffff',life:.35});A.sfx('quake',{v:1});A.sfx('judge');A.shake(1.35)}});
  yield t-1.05;A.fate(.86,'ult');yield .91;A.track(false);A.pose(pose[1],38);yield .5}
// 安全な丸の中だけ助かる。spots: 丸の数
function* refuge(A,{n=3,spots=1,r=3.4,T=1.7,dmg=62,far=7,boom=10,on}={}){let px=A.p.pos.x,pz=A.p.pos.z;for(let i=0;i<n;i++){const t=wait(A,T*(i?.9:1.1),1.25),S=[];for(let k=0;k<spots;k++){const a=A.rnd(TAU),d=A.rnd(far*.55,far);const [x,z]=clampR(px+sin(a)*d,pz+cos(a)*d,R-r-1);S.push([x,z,r])}
    A.pose(i%2?'both':'judge',12);A.sfx('charge',{v:.6,rate:.8+i*.12});for(const [x,z] of S)A.fx.pillar({x,z},{r:r*.9,h:5,c:'#bfffe0',life:t});on&&on(S,t);
    A.tele({shape:'circle',x:0,z:0,r:R+.6,T:t,dmg:dm(A,dmg),red:1,raw:1,safe:S,fire:()=>{for(const [x,z] of sun(boom,R-2,i))if(S.every(s=>hypot(x-s[0],z-s[1])>s[2]+2.4))A.burst(x,z,2.3,1);A.fx.nova({x:0,z:0},{r:23,c:A.c,life:.8});A.sfx(A.es);A.sfx('quake',{v:.6});A.shake(.8)}});
    yield t-.12;A.pose(i%2?'cross':'judgeS',34);yield .3;[px,pz]=S[0]}}
// 線が先に全部見えて, いっせいに斬れる
function* cuts(A,{n=8,rep=1,w=2,gap=.09,T=1.25,dmg=42,red,aim=.6}={}){for(let k=0;k<rep;k++){const t=wait(A,T,1);A.pose(k%2?'w1m':'w1',11);A.sfx('charge',{v:.5,rate:1.5});for(let i=0;i<n;i++){const a=A.rnd(TAU),q=i<n*aim?A.rnd(4):A.rnd(5,14),b=A.rnd(TAU),cx=A.p.pos.x+sin(b)*q,cz=A.p.pos.z+cos(b)*q,x=cx-sin(a)*30,z=cz-cos(a)*30,L=60;
      A.tele({shape:'line',x,z,yaw:a,len:L,w,T:t+(n-i)*gap,dmg:dm(A,dmg),raw:1,red,quiet:i>0,fire:()=>{A.fx.line(A.v(x,1.1,z),A.v(x+sin(a)*L,1.1,z+cos(a)*L),{c:A.c,w:w*.22,life:.35});if(!i){A.sfx('bswing',{v:1,rate:.7});A.sfx('laser',{v:.6});A.shake(.7)}}});yield gap}
    yield t-.1;A.pose(k%2?'s1m':'s1',42);yield .32}}
// うずまき: 真ん中から外へ, 腕が回りながら広がる
function* spiral(A,{arms=3,steps=9,turn=.34,r=2.1,T=1,gap=.13,dmg=34,dir=1,c0=null}={}){const a0=A.rnd(TAU),X=c0?c0[0]:A.b.pos.x,Z=c0?c0[1]:A.b.pos.z;for(let i=0;i<steps;i++){for(let k=0;k<arms;k++){const a=a0+k*TAU/arms+i*turn*dir,d=2.6+i*2.1,x=X+sin(a)*d,z=Z+cos(a)*d;if(hypot(x,z)>R)continue;A.tele({shape:'circle',x,z,r,T:wait(A,T,.85),dmg:dm(A,dmg),raw:1,quiet:i>0||k>0,fire:()=>{A.burst(x,z,r,1);if(!k){A.sfx(A.es,{v:.45});A.shake(.2)}}})}yield gap}}
// しま模様: 帯ひとつおきに爆発し, 次は残りの帯
function* stripes(A,{rep=3,w=4.6,T=1.35,dmg=48,low}={}){let a=A.rnd(PI);for(let k=0;k<rep;k++){const t=wait(A,T,1.05);A.pose(k%2?'both':'judge',11);A.sfx('charge',{v:.5});for(let i=-5+(k%2);i<=5;i+=2){const o=i*w,x=cos(a)*o-sin(a)*R,z=-sin(a)*o-cos(a)*R;if(Math.abs(o)>R)continue;A.tele({shape:'line',x,z,yaw:a,len:R*2,w,T:t,dmg:dm(A,dmg),raw:1,red:!low,low,quiet:i>-4,fire:()=>{for(let j=1;j<4;j++)A.burst(x+sin(a)*j*10.5,z+cos(a)*j*10.5,w*.42,1);if(i<-3){A.sfx(A.es);A.shake(.5)}}})}
    yield t-.1;A.pose(k%2?'cross':'judgeS',34);yield .26;if(k%2)a+=PI/2}}
// 時計: 12の区切りが, 針の順に爆発する
function* clock(A,{n=12,rounds=1,T=1.35,gap=.17,dmg=50,hands=2,dir=1}={}){const a0=A.dir()+PI;A.pose('judge',9);for(let i=0;i<n*rounds/hands;i++){for(let h=0;h<hands;h++){const a=a0+dir*(i+.5)*TAU/n+h*TAU/hands;A.tele({shape:'cone',x:0,z:0,yaw:a,r:R,ang:360/n,sharp:1,T:wait(A,T,1),dmg:dm(A,dmg),raw:1,red:1,quiet:h>0||i%2>0,fire:()=>{for(const d of [7,14])A.burst(sin(a)*d,cos(a)*d,2,1);A.sfx(A.es,{v:.5,rate:1+i*.04});A.shake(.3)}})}yield gap}yield T*.8;A.pose('judgeS',26)}
// 外から中へ せばまる輪
function* closing(A,{rows=4,T=1.15,gap=.42,r=2.5,dmg=40,cx=0,cz=0,out=0}={}){for(let j=0;j<rows;j++){const q=out?j:rows-1-j,d=(q+1)*(R-1)/rows,n=Math.round(TAU*d/(r*2.1)),g=Math.floor(A.rnd(n));A.pose(j%2?'both':'cross',13);for(let i=0;i<n;i++){if(i===g||(i+1)%n===g)continue;const a=i*TAU/n,x=cx+sin(a)*d,z=cz+cos(a)*d;A.tele({shape:'circle',x,z,r,T:wait(A,T,1),dmg:dm(A,dmg),raw:1,quiet:i>0,fire:()=>{if(i%2===0)A.burst(x,z,r,1);if(!i){A.sfx(A.es);A.shake(.4)}}})}yield gap}yield .8}
function* rings(A,{n=3,gap=.55,dmg=30,spd=13}={}){A.hint('j');for(let i=0;i<n;i++){A.ring({x:A.b.pos.x*(A.b.out?0:1),z:A.b.pos.z*(A.b.out?0:1),spd,dmg:dm(A,dmg)});A.sfx('slam',{v:.7});A.shake(.35);yield max(.62,gap)}}
// ---- 奥義 ----
// ゴーレム: 岩山を3つ落とし, 最後に山そのものを落とす
function* o_golem(A){yield* open(A,'山くずし',{dark:'#0a0d1c'});for(let i=0;i<4;i++){const t=wait(A,1.75,1.45),x=i===3?0:A.p.pos.x*.8,z=i===3?0:A.p.pos.z*.8;A.pose('judge',11);A.fx.giant('rock',{x,z},{r:3.4+i*.5,T:t-.36,D:.36,h0:17});A.tele({shape:'circle',x,z,r:8.2+i*.5,T:t,dmg:dm(A,55),raw:1,red:1,fire:()=>{for(const [a,c] of sun(6,6,i))A.burst(x+a,z+c,2,1);A.ring({x,z,spd:12,dmg:dm(A,28)});A.sfx('quake');A.shake(1)}});yield t-.12;A.pose('judgeS',36);yield .32}
  yield .4;yield* stripes(A,{rep:2,T:1.5,dmg:48});yield* finale(A,{kind:'rock',r:9,dmg:85,T:2.6,c:'#ffd9a0'});yield* rings(A,{n:3,gap:.7});yield* close(A,2.2)}
// オークキング: 空へ消え, 巨大な斧が画面の外から場を横ぎる
function* o_orc(A){yield* open(A,'天斧・大地割り',{dark:'#120806',t:1.3});A.pose('crouch',12);yield .3;A.out({x:0,y:46,z:0,t:.55});A.sfx('jump',{rate:.5});yield .6;
  const pass=function*(n,T,w){for(let i=0;i<n;i++){const t=wait(A,T,.95),a=A.rnd(TAU),px=A.p.pos.x,pz=A.p.pos.z,x=px-sin(a)*34,z=pz-cos(a)*34;A.sfx('charge',{v:.5,rate:.8});A.fx.axe({x,z},{yaw:a,len:68,T:t-.18,D:.42,s:3.1,c:A.c});A.tele({shape:'line',x,z,yaw:a,len:68,w,T:t,dmg:dm(A,52),raw:1,red:i%3===2,fire:()=>{A.sfx('bswing',{v:1,rate:.5});A.sfx('slam',{v:.7});A.shake(.8);for(let k=1;k<6;k++){const q=34+(k-3)*7;A.burst(x+sin(a)*q,z+cos(a)*q,1.8,1)}}});yield t*(n>4?.42:.62)}yield 1};
  yield* pass(3,1.6,5.4);yield* pass(7,1.35,4.6);
  const t=wait(A,2,1.8),x=A.p.pos.x*.5,z=A.p.pos.z*.5;A.tele({shape:'circle',x,z,r:10.5,T:t,dmg:dm(A,66),raw:1,red:1,fire:()=>{for(const [a,c] of sun(9,9))A.burst(x+a,z+c,2.2,1);A.sfx('quake',{v:1});A.shake(1.3)}});yield t-.5;A.pose('s3',14);A.out({x,z,y:0,t:.5,end:1});yield .5;yield* rings(A,{n:3,gap:.62});yield* finale(A,{dmg:85,T:2,pose:['roarW','roar']});yield* close(A,2)}
// 炎竜: 場の外へ飛び, 炎を落としながら何度も横ぎる。最後は太陽
function* o_fire(A){yield* open(A,'終わりの業火',{dark:'#1c0403',t:1.3});A.pose('jump',9);A.out({x:0,y:20,z:-30,t:.8,big:2.4});A.sfx('jump',{rate:.5});yield .85;
  for(let i=0;i<4;i++){const t=wait(A,1.65,1.35),a=i*2.2+A.rnd(1),px=i%2?0:A.p.pos.x,pz=i%2?0:A.p.pos.z,x0=px-sin(a)*36,z0=pz-cos(a)*36,w=i===3?13:8.5;A.tele({shape:'line',x:x0,z:z0,yaw:a,len:72,w,T:t,dmg:dm(A,56),raw:1,red:1});A.b.yaw=a;A.out({x:x0,z:z0,y:7,t:.01,big:2.4});A.sfx('charge',{v:.6,rate:.8});yield t-.42;A.pose('dash',20);A.b.yaw=a;A.out({x:px+sin(a)*36,z:pz+cos(a)*36,y:7,t:.85,big:2.4});A.sfx('roar',{v:.8});A.sfx('fire',{v:1});
    for(let k=1;k<9;k++){const d=8+k*7,x=x0+sin(a)*d,z=z0+cos(a)*d;for(const o of w>9?[-4,0,4]:[-2,2]){const X=x+cos(a)*o,Z=z-sin(a)*o;if(hypot(X,Z)<R)A.burst(X,Z,2.3,1)}A.shake(.35);yield .075}yield .3}
  A.out({x:0,z:0,y:0,t:.9,end:1});yield .95;A.sfx('slam');A.shake(.8);yield* refuge(A,{n:3,T:1.65,dmg:58});yield* finale(A,{kind:'fire',r:8.5,c:'#ff7a2a',dmg:90,T:2.7});yield* rings(A,{n:2,gap:.65});yield* close(A,2)}
// 骸骨王: 冥府から巨大な骨の手が出て, 場をたたきつぶす
function* o_skel(A){yield* open(A,'冥府の巨腕',{dark:'#0a0218'});const slam=(a,t,q=R*.5,r=10.5)=>{const x=sin(a)*q,z=cos(a)*q;A.fx.hand({x,z},{T:t-.3,D:.3,s:3.6,yaw:a,c:A.c,flip:sin(a)<0});A.tele({shape:'circle',x,z,r,T:t,dmg:dm(A,56),raw:1,red:1,fire:()=>{for(const [i,k] of sun(7,r-2))A.burst(x+i,z+k,2.1,1);A.sfx('quake',{v:.9});A.shake(1.1)}})};
  let a=A.dir();for(let i=0;i<5;i++){const t=wait(A,i?1.35:1.8,1.1);A.pose(i%2?'raiseW':'both',10);slam(a,t);yield t-.1;A.pose(i%2?'raise':'cross',34);yield .22;a=Math.atan2(A.p.pos.x,A.p.pos.z)+A.rnd(-.4,.4)}
  {const t=wait(A,1.9,1.6);A.pose('both',8);slam(a,t,R*.5,11);slam(a+PI,t,R*.5,11);yield t+.2;yield* rings(A,{n:2,gap:.65})}
  yield* closing(A,{rows:4});yield* finale(A,{kind:'orb',r:7,dmg:88,T:2.5});yield* close(A,2)}
// 闇の騎士: 巨大化して場の外に立ち, 画面の外から大剣をふるう
const GD=44,GS=7.4;   // 巨大な騎士が立つ所(場の中心から) と 大きさ。体は場(半径21)に入らず, 剣だけが届く
function* o_dk(A){const col=A.c;yield* open(A,'奈落の巨影',{dark:'#0c0010',t:1.3});A.fx.pillar(A.b.pos,{r:3,h:24,c:col,life:.7});A.pose('crouch',14);A.sfx('warp',{rate:.5});A.out({x:0,z:0,y:-16,t:.4,big:1});yield .45;
  let a=A.dir()+PI;const stand=function*(an,first){a=an;A.out({x:sin(a)*GD,z:cos(a)*GD,y:-22,t:.01,big:GS});A.b.yaw=a+PI;A.pose('idle',99);A.sfx('quake',{v:.8});A.shake(1);for(let i=0;i<7;i++)A.fx.pillar({x:sin(a+(i-3)*.16)*24,z:cos(a+(i-3)*.16)*24},{r:2,h:20,c:col,life:.7});A.out({x:sin(a)*GD,z:cos(a)*GD,y:-9,t:first?1:.6,big:GS});if(first)A.sfx('roar',{v:1,rate:.5});yield first?1.25:.7};
  const BX=()=>[sin(a)*GD,cos(a)*GD];
  // 縦斬り: 相手の所へまっすぐ
  const tate=function*(T,k=0){const t=wait(A,T,1),[x,z]=BX(),y=Math.atan2(A.p.pos.x-x,A.p.pos.z-z);A.b.yaw=y;A.pose('w3',k?14:8);A.sfx('charge',{v:.7,rate:.55});A.tele({shape:'line',x,z,yaw:y,len:GD+25,w:6.6,T:t,dmg:dm(A,60),raw:1,red:1,fire:()=>{for(let i=0;i<6;i++){const d=GD-19+i*7,X=x+sin(y)*d,Z=z+cos(y)*d;A.burst(X,Z,2.2,1)}A.fx.line(A.v(x,2,z),A.v(x+sin(y)*(GD+25),.6,z+cos(y)*(GD+25)),{c:'#ffffff',w:1.2,life:.4});A.sfx('quake',{v:1});A.shake(1.2)}});yield t-.17;A.pose('s3',30);A.sfx('bswing',{v:1,rate:.4});yield .5};
  // 横なぎ: 場の右半分 / 左半分
  const yoko=function*(T,s){const t=wait(A,T,1.05),[x,z]=BX();A.b.yaw=a+PI;const X=x+cos(a)*s*13,Z=z-sin(a)*s*13;A.pose(s>0?'w1':'w1m',9);A.sfx('charge',{v:.7,rate:.6});A.tele({shape:'line',x:X,z:Z,yaw:a+PI,len:GD+25,w:24,T:t,dmg:dm(A,58),raw:1,red:1,fire:()=>{A.fx.slash(A.v(x,1.5,z),a+PI,{r:GD+3,c:col,ang:2.2,w:.45,life:.5,tilt:s*.06,flip:s>0});for(const [i,k] of sun(12,R-2))if((i*cos(a)-k*sin(a))*s>2)A.burst(i,k,2,1);A.sfx('quake',{v:.9});A.shake(1.1)}});yield t-.17;A.pose(s>0?'s1':'s1m',30);A.sfx('bswing',{v:1,rate:.42});yield .48};
  // 足もとの大なぎ: 場ぜんぶ。跳ぶ
  const hiku=function*(T){const t=wait(A,T,1.05),[x,z]=BX();A.hint('j');A.b.yaw=a+PI;A.pose('w1',9);A.sfx('charge',{v:.7,rate:.7});A.tele({shape:'circle',x:0,z:0,r:R+.6,T:t,dmg:dm(A,46),low:1,raw:1,fire:()=>{A.fx.slash(A.v(x,.5,z),a+PI,{r:GD+19,c:'#6fd0ff',ang:2.0,w:.6,life:.5,tilt:0});A.fx.ring({x:0,y:0,z:0},{r:26,c:'#8fdcff',life:.45});A.sfx('quake',{v:.8});A.shake(.9)}});yield t-.17;A.pose('s1',30);A.sfx('bswing',{v:1,rate:.45});yield .45};
  yield* stand(a,1);yield* tate(1.8);yield* yoko(1.7,1);yield* yoko(1.35,-1);yield* hiku(1.45);
  A.out({x:sin(a)*GD,z:cos(a)*GD,y:-34,t:.45,big:GS});yield .5;yield* stand(a+PI*.6+A.rnd(.8));yield* tate(1.45);yield* tate(1.1,1);yield* tate(1.1,1);yield* hiku(1.3);yield* yoko(1.35,A.rnd()<.5?1:-1);
  {const t=wait(A,2.6,2.2),[x,z]=BX();A.hint('g');A.b.yaw=a+PI;A.pose('w3',5);A.sfx('charge',{v:1,rate:.45});A.fx.seal({x:0,z:0},{r:21,c:col,life:t+.3});for(let i=0;i<3;i++)A.fx.pillar({x,z},{r:7,h:46,c:col,life:t});A.tele({shape:'circle',x:0,z:0,r:R+.6,T:t,dmg:dm(A,90),wide:1,fire:()=>{for(const [i,k] of sun(16,R-2))A.burst(i,k,2.5,1);A.fx.flash(A.v(0,3,0),{r:18,c:'#ffffff',life:.4});A.fx.line(A.v(x,3,z),A.v(-x*.8,.8,-z*.8),{c:'#ffffff',w:2.4,life:.6});A.fx.nova({x:0,z:0},{r:26,c:col});A.flash(col);A.sfx('quake',{v:1});A.sfx('judge');A.shake(1.5)}});yield t-.18;A.pose('s3',28);A.sfx('bswing',{v:1,rate:.35});yield .9}
  A.out({x:sin(a)*GD,z:cos(a)*GD,y:-34,t:.5,big:GS});yield .55;A.out({x:0,z:0,y:-7,t:.01,big:1});yield .05;A.fx.pillar({x:0,z:0},{r:3,h:14,c:col,life:.6});A.out({x:0,z:0,y:0,t:.35,big:1,end:1});yield .4;yield* close(A,2.4)}
// 氷の女王: 場ぜんぶの吹雪。氷の柱のかげだけが助かる
function* o_ice(A){yield* open(A,'氷河時代',{dark:'#061430'});let pz=0;for(let i=0;i<3;i++){const t=wait(A,i?2.1:2.6,1.8),n=3-(i>1?1:0),S=[],a0=Math.atan2(A.p.pos.x,A.p.pos.z)+A.rnd(-.5,.5);A.pose('raiseW',9);A.sfx('ice',{v:.9,rate:.7});for(let k=0;k<n;k++){const a=a0+k*TAU/n+A.rnd(-.25,.25),d=A.rnd(7.5,11.5);A.fx.spikes({x:sin(a)*d,z:cos(a)*d},{n:8,r:1.7,h:5.4,ice:1,life:t+.7});S.push([sin(a)*(d+3.5),cos(a)*(d+3.5),2.7])}
    yield .25;A.pose('cast',8);A.tele({shape:'circle',x:0,z:0,r:R+.6,T:t,dmg:dm(A,64),red:1,raw:1,safe:S,fire:()=>{for(let k=0;k<8;k++)A.fx.snow({x:sin(k*TAU/8),y:2.2,z:cos(k*TAU/8)},k*TAU/8,{n:10,len:9,w:.5});A.fx.ring({x:0,y:0,z:0},{r:30,c:'#dff6ff',life:.7,w:.5});A.sfx('ice',{v:1,rate:.6});A.sfx('quake',{v:.6});A.shake(1)}});
    for(let k=0;k<5;k++){const o=k?A.rnd(2,6):0,q=A.rnd(TAU),x=A.p.pos.x+sin(q)*o,z=A.p.pos.z+cos(q)*o;A.tele({shape:'circle',x,z,r:1.8,T:1,dmg:dm(A,26),raw:1,quiet:1,fire:()=>A.sfx('ice',{v:.35,rate:1.3})});A.fx.icicle({x,y:0,z},{d:.72,T:.28,s:1});yield (t-.7)/6}
    yield max(.05,t-.25-(t-.7)*5/6-.12);A.pose('cross',30);yield .75}
  yield* spiral(A,{arms:6,steps:9,turn:.2,dmg:36,gap:.1});yield .8;yield* finale(A,{kind:'ice',r:8,dmg:88,T:2.7});yield* rings(A,{n:2,gap:.62});yield* close(A,2)}
// 雷獣: 雷になって場を何度も走りぬけ, 通った線がいっせいに爆発する
function* o_rai(A){yield* open(A,'千雷一閃',{dark:'#07061c',t:1.2});const bolts=(x,z,a,L,c)=>{for(let i=0;i<4;i++){const d=L*.5+(i-1.5)*8;A.fx.bolt({x:x+sin(a)*d,z:z+cos(a)*d},{c:i%2?'#ffffff':c})}};A.pose('crouch',12);yield .3;
  for(let w=0;w<2;w++){const n=w?8:6,P=[];let a=A.rnd(TAU);for(let i=0;i<n;i++){const o=i%2?A.rnd(-5,5):0,px=A.p.pos.x+cos(a)*o,pz=A.p.pos.z-sin(a)*o,x=px-sin(a)*30,z=pz-cos(a)*30;P.push([x,z,a]);A.b.yaw=a;A.out({x,z,y:0,t:.001});A.pose('dash',60);A.b.yaw=a;yield .02;A.b.yaw=a;A.out({x:px+sin(a)*30,z:pz+cos(a)*30,y:0,t:.15});A.sfx('dash',{rate:1.4});A.fx.line(A.v(x,1.2,z),A.v(x+sin(a)*60,1.2,z+cos(a)*60),{c:A.c,w:.35,life:.5});const left=(n-i)*.2;A.tele({shape:'line',x,z,yaw:a,len:60,w:2.5,T:wait(A,1.15,1)+left,dmg:dm(A,46),raw:1,red:w,quiet:i>0,fire:()=>{A.fx.line(A.v(x,1,z),A.v(x+sin(a)*60,1,z+cos(a)*60),{c:'#ffffff',w:.6,life:.4});bolts(x,z,a,60,A.c);if(!i){A.sfx('thunder',{v:1});A.shake(1.1)}}});yield .18;a+=PI*.62+A.rnd(.5)}yield wait(A,1.15,1)+.45}
  A.out({x:0,z:0,y:0,t:.12,end:1});yield .2;A.fx.bolt({x:0,z:0},{c:A.c});A.sfx('thunder');yield* clock(A,{n:12,rounds:1,hands:2,gap:.15,dmg:46});yield* finale(A,{kind:'orb',r:7.5,dmg:88,T:2.4,pose:['roarW','roar']});yield* finale(A,{dmg:55,T:1.9,n:10,pose:['judge','judgeS']});yield* close(A,2)}
// 堕天使長: 空へ昇り, 大きな光輪の下で 白と黒の裁きを落とす。最後は天の大剣
function* o_ten(A){const W='#fff0c0',K='#a02cff';yield* open(A,'失楽園・天墜の翼',{dark:'#0a0614',t:1.4});A.pose('jump',9);A.sfx('jump',{rate:.5});A.fx.feathers(A.at(0,2),{n:40,c:'#ffffff',c2:'#1c0a26',v:14,r:2,life:2.4});A.out({x:0,z:-29,y:-.4,t:.9,big:1.75});A.b.yaw=0;yield .95;A.pose('both',6);A.fx.halo({x:0,z:-33},{y:15,r:9,life:22,c:'#ffd890',n:16});A.sfx('roar',{v:.8,rate:.6});A.shake(.8);
  // 1 羽の壁: 端から端へ, すき間のある列が次々に落ちる
  for(let k=0;k<5;k++){const t=wait(A,k?1.25:1.7,1.1),g=A.rnd(-12,12),v=k%2,c=v?K:W;A.pose(k%2?'raise':'cross',14);A.sfx('charge',{v:.4,rate:1.4});for(let i=-6;i<=6;i++){const u=i*3.3;if(Math.abs(u-g)<3.6)continue;const a=v?PI/2:0,x=cos(a)*u-sin(a)*R,z=-sin(a)*u-cos(a)*R;A.tele({shape:'line',x,z,yaw:a,len:R*2,w:3.1,T:t,dmg:dm(A,40),raw:1,red:v,quiet:i>-6,fire:()=>{A.fx.line(A.v(x,1,z),A.v(x+sin(a)*R*2,1,z+cos(a)*R*2),{c,w:.7,life:.35});if(i%3===0)A.fx.feathers(A.v(x+sin(a)*R,.4,z+cos(a)*R),{n:6,c:v?'#2a1030':'#ffffff',c2:c,v:8,r:2,life:1})}});A.fx.quill(A.v(x-sin(a)*4,3,z-cos(a)*4),A.v(x+sin(a)*R*2,.6,z+cos(a)*R*2),{c,c2:v?'#1c0a26':'#ffffff',d:t-.16,T:.3,s:4})}yield t;A.sfx('bswing',{v:1,rate:.7});A.sfx('laser',{v:.5});A.shake(.6);yield .12}
  // 2 白と黒の半分: 4回
  {let a=A.rnd(TAU),s=1;for(let i=0;i<4;i++){const c=i%2?K:W,t=wait(A,i?1.3:1.7,1.15),x=cos(a)*s*11-sin(a)*R,z=-sin(a)*s*11-cos(a)*R;A.pose(i%2?'judge':'both',10);A.sfx('charge',{v:.7,rate:i%2?.7:1.3});A.tele({shape:'line',x,z,yaw:a,len:R*2,w:22,T:t,dmg:dm(A,56),raw:1,red:1,fire:()=>{for(const[p,q]of sun(20,R-1,i))if((p*cos(a)-q*sin(a))*s>1)A.fx.pillar({x:p,z:q},{r:1.9,h:26,c,life:.6});A.fx.feathers(A.v(cos(a)*s*9,.5,-sin(a)*s*9),{n:26,c:i%2?'#2a1030':'#ffffff',c2:c,v:13,r:5,life:1.4});A.flash(c);A.sfx(i%2?'quake':'laser',{v:.9});A.shake(1)}});yield t-.1;A.pose(i%2?'judgeS':'cross',34);yield .26;s=-s;if(i%2)a+=PI/2}}
  // 3 天の大剣: 相手を追って落ち, 十字にさける
  for(let i=0;i<4;i++){const t=wait(A,1.5,1.25),x=A.p.pos.x*.9,z=A.p.pos.z*.9,b=A.rnd(PI);A.pose('raise',12);A.fx.fallsword(A.v(x,0,z),{c:i%2?W:'#ff3348',d:t-.34,T:.34,s:7,h0:34,k0:i%2?'#efe6d8':'#3a1a28',life:1.1});A.tele({shape:'circle',x,z,r:5.4,T:t,dmg:dm(A,50),raw:1,red:i===3,fire:()=>{A.burst(x,z,4,1);A.sfx('quake',{v:1});A.shake(1);for(let h=0;h<4;h++){const y=b+h*PI/2;A.tele({shape:'line',x,z,yaw:y,len:40,w:2.4,T:.8,dmg:dm(A,36),raw:1,quiet:h>0,fire:()=>{A.fx.line(A.v(x,1,z),A.v(x+sin(y)*40,1,z+cos(y)*40),{c:i%2?W:'#ff3348',w:.7,life:.4});if(!h)A.sfx('laser',{v:.7})}})}}});yield t*.86}yield .9;
  A.out({x:0,z:0,y:0,t:.8,end:1});yield .82;A.sfx('slam');A.fx.feathers(A.at(0,1),{n:40,c:'#ffffff',c2:'#1c0a26',v:14,r:1.5,life:2});A.shake(.9);A.fx.halo({x:0,z:0},{y:15,r:12,life:3.4,c:'#ffd890',n:16,spin:1.4});yield* finale(A,{kind:'orb',r:8,dmg:90,T:2.6,c:'#ffd0a0'});yield* rings(A,{n:3,gap:.6});yield* close(A,2)}
// 魔王の影: 影の両手が場をはさみつぶし, 黒い星が落ちる。最後は 剣の玉座ごと 場を押しつぶす
function* o_rag(A){const K='#a02cff',W='#fff0c0',F=A.form;yield* open(A,'黒星・玉座の落日',{dark:'#0a0210'});
  // 1 影の両手: 左右から はさむ。手の無い 真ん中の帯だけ 助かる → 次は 真ん中
  let a=A.dir();for(let i=0;i<4;i++){const t=wait(A,i?1.4:1.8,1.15),mid=i%2;A.pose(mid?'raiseW':'both',10);A.sfx('charge',{v:.7,rate:.6});
    if(mid){for(const q of[-1,0,1])A.fx.hand({x:sin(a)*q*12,z:cos(a)*q*12},{T:t-.3,D:.3,s:3.2,yaw:a,c:A.c,k0:'#2c1a3c',c2:'#4a3458',flip:q<0});A.tele({shape:'line',x:-sin(a)*R,z:-cos(a)*R,yaw:a,len:R*2,w:12,T:t,dmg:dm(A,52),raw:1,red:1,fire:()=>{for(const q of[-14,-5,5,14])A.burst(sin(a)*q,cos(a)*q,2.6,1);A.sfx('quake',{v:.9});A.shake(1)}})}
    else for(const s of[-1,1]){const x=cos(a)*s*13,z=-sin(a)*s*13;for(const q of[-1,1])A.fx.hand({x:x+sin(a)*q*7,z:z+cos(a)*q*7},{T:t-.3,D:.3,s:3.4,yaw:a+s*PI/2,c:A.c,k0:'#2c1a3c',c2:'#4a3458',flip:s>0});A.tele({shape:'line',x:x-sin(a)*R,z:z-cos(a)*R,yaw:a,len:R*2,w:17,T:t,dmg:dm(A,52),raw:1,red:1,quiet:s>0,fire:()=>{for(const q of[-10,0,10])A.burst(x+sin(a)*q,z+cos(a)*q,2.6,1);if(s<0){A.sfx('quake',{v:.9});A.shake(1.1)}}})}
    yield t-.1;A.pose(mid?'raise':'cross',34);yield .3;if(mid)a=Math.atan2(A.p.pos.x,A.p.pos.z)+A.rnd(-.4,.4)}
  // 2 黒い星: 落ちて 十字に さける
  for(let i=0;i<7;i++){const t=wait(A,1.5,1.2),o=i%2?A.rnd(4,9):0,q=A.rnd(TAU),[x,z]=clampR(A.p.pos.x+sin(q)*o,A.p.pos.z+cos(q)*o,18),c=F&&i%2?W:K,y0=A.rnd(PI);A.pose(i%2?'both':'judge',12);A.fx.giant('orb',{x,z},{r:2.5,T:t-.4,D:.4,h0:20,c});A.tele({shape:'circle',x,z,r:4.6,T:t,dmg:dm(A,46),raw:1,red:i%3===2,quiet:i%2>0,fire:()=>{A.burst(x,z,3.4,1);A.fx.nova({x,z},{r:6,c});A.sfx('quake',{v:.6});A.shake(.6);for(let k=0;k<4;k++){const y=y0+k*PI/2;A.tele({shape:'line',x,z,yaw:y,len:15,w:1.7,T:.8,dmg:dm(A,30),raw:1,quiet:k>0,fire:()=>{A.fx.line(A.v(x,.8,z),A.v(x+sin(y)*15,.6,z+cos(y)*15),{c,w:.6,life:.35});if(!k)A.sfx('laser',{v:.45})}})}}});yield t*.5}yield 1.3;
  yield* refuge(A,{n:3,T:1.6,dmg:60,r:3.2});
  // 3 玉座: 影の剣が 輪になって立ち, 玉座が落ちる
  A.pose('raise',10);for(let i=0;i<12;i++){const y=i*TAU/12;A.fx.fallsword(A.v(sin(y)*17,0,cos(y)*17),{c:F&&i%2?W:A.c,d:.1+i*.09,T:.3,s:4.6,h0:26,k0:F&&i%2?'#efe6d8':'#2a1030',life:4});if(i%3===0)A.sfx('slam',{v:.5,rate:.8});A.shake(.25);yield .09}
  yield* finale(A,{kind:'orb',r:10,dmg:92,T:2.8,c:A.c});yield* rings(A,{n:4,gap:.6});yield* finale(A,{dmg:60,T:1.9,n:10});yield* close(A,1.8)}
// 影の海: 床が影にしずむ。低い影の波は跳び, 海から出る手は 歩いてよける
function* kage(A){A.fx.dome({c:'#08020e',life:20});for(let k=0;k<3;k++){A.pose('lowW',9);yield .3;const a=A.dir(),t=wait(A,1.3,1.05);A.hint('j');for(let j=0;j<5;j++){const d=-R+4+j*8.4,x=sin(a)*d-cos(a)*R,z=cos(a)*d+sin(a)*R;A.tele({shape:'line',x,z,yaw:a+PI/2,len:R*2,w:8.4,T:t+j*.16,dmg:dm(A,34),raw:1,low:1,quiet:j>0,fire:()=>{for(let i=-2;i<=2;i++){const X=sin(a)*d+cos(a)*i*8,Z=cos(a)*d-sin(a)*i*8;if(hypot(X,Z)<R)A.fx.burst(12,A.v(X,.2,Z),{c:i%2?A.c:'#3a1050',v:5,up:5,life:.7})}A.sfx('slam',{v:.5,rate:.7});A.shake(.3)}})}yield t-.1;A.pose('lowS',34);yield 1;
    for(let i=0;i<3+k;i++){const T=wait(A,1.15,1),o=i%2?A.rnd(2.5,5):0,q=A.rnd(TAU),[x,z]=clampR(A.p.pos.x+sin(q)*o,A.p.pos.z+cos(q)*o,18);A.pose(i%2?'raise':'raiseW',14);A.fx.hand({x,z},{T:T-.3,D:.3,s:2.8,yaw:q,c:A.c,k0:'#2c1a3c',c2:'#4a3458',flip:i%2>0});A.tele({shape:'circle',x,z,r:3.6,T,dmg:dm(A,40),raw:1,red:i===2+k,quiet:i%2>0,fire:()=>{A.burst(x,z,2.8,1);A.sfx('quake',{v:.6});A.shake(.5)}});yield .34}yield 1.1}
  yield* spiral(A,{arms:5,steps:9,dmg:36,gap:.1});yield .8;A.fx.dome({off:1})}
// 最後のボス: ワールドエンド。暗転 → カメラが引く → ありえない大きさのメテオ → 全員のHPが必ず1になる
function* o_last(A){yield* open(A,'',{dark:'#02000a',t:1.5});A.world();yield 9.4;A.track(true);A.pose('broken',6);yield 5.5;yield* close(A,.4)}
// ---- 追加の大技 ----
export const SECOND={
 golem:['岩なだれ',function*(A){yield* spiral(A,{arms:3,steps:9,dmg:32});yield .5;yield* spiral(A,{arms:3,steps:9,dmg:32,dir:-1});yield .6;yield* rings(A,{n:2,gap:.8,dmg:24})}],
 orc:['百斧の嵐',function*(A){yield* clock(A,{n:8,hands:2,gap:.3,dmg:36});yield* clock(A,{n:8,hands:2,gap:.24,dmg:36,dir:-1});yield* stripes(A,{rep:2,dmg:38})}],
 firedragon:['焔の大渦',function*(A){yield* spiral(A,{arms:4,steps:9,dmg:32,turn:.3});yield .5;yield* closing(A,{rows:4,dmg:34});yield* spiral(A,{arms:5,steps:9,dmg:32,turn:-.3})}],
 skelking:['墓標の迷路',function*(A){yield* stripes(A,{rep:4,dmg:40});yield* closing(A,{rows:4,dmg:36,out:1})}],
 dknight:['黒月・乱れ斬り',function*(A){yield* cuts(A,{n:7,rep:3,dmg:38});yield* cuts(A,{n:12,rep:1,dmg:44,T:1.45,red:1})}],
 icequeen1:['氷の大華',function*(A){yield* spiral(A,{arms:6,steps:8,turn:.16,dmg:34});yield .45;yield* spiral(A,{arms:6,steps:8,turn:-.16,dmg:34});yield .5;yield* closing(A,{rows:4,dmg:36})}],
 raiju1:['雷檻・百雷',function*(A){yield* closing(A,{rows:4,dmg:36,gap:.36});yield* stripes(A,{rep:4,T:1.2,dmg:40,w:4})}],
 angel1:['黒白の羽時計',function*(A){yield* clock(A,{n:12,hands:2,gap:.15,dmg:40});yield* closing(A,{rows:4,dmg:36,gap:.36});yield* clock(A,{n:12,hands:3,gap:.2,dmg:40,dir:-1})}],
 maou1:['影の海',kage],
 nushi1:['グラビティⅤ',function*(A){yield* closing(A,{rows:5,gap:.32,dmg:40,r:2.1});yield* cuts(A,{n:9,rep:2,dmg:42});yield* clock(A,{n:12,hands:2,gap:.15,dmg:42});yield* clock(A,{n:12,hands:3,gap:.2,dmg:42,dir:-1});yield* finale(A,{kind:'orb',r:7,dmg:80,T:2.4});yield* close(A,1.2)}]};
export const OUGI={golem:o_golem,orc:o_orc,firedragon:o_fire,skelking:o_skel,dknight:o_dk,icequeen1:o_ice,raiju1:o_rai,angel1:o_ten,maou1:o_rag,nushi1:o_last};
