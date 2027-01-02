// ミレイの店: 品物・値段・買い物・強化・会話・画面。3Dの店内は mise3d.js。お手本=原作「ローグアセント メニーフェイツ」の店(60章)
import {FUDA,BASE,cardHTML,cardOf,LV,MAXLV} from './fuda.js';
const R=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.floor(Math.random()*a.length)],$=i=>document.getElementById(i);
// アクセサリー(名前は原作の物)。k: r=指輪 n=首飾り  c=格(値段)  g=宝石の色  f=数字の効き目(stats に足す)  h=そのキャラが付けると さらに効く
export const ACC={
 ring1:{n:'力の指輪',k:'r',c:1,g:'aka',d:'攻撃力 +8%',f:s=>s.atk*=1.08},
 ring2:{n:'守りの指輪',k:'r',c:1,g:'ao',d:'受けるダメージ -8%',f:s=>s.def*=.92},
 gold:{n:'金の指輪',k:'r',c:1,g:'ki',d:'もらえるお金 +30%',f:s=>s.gold*=1.3},
 thorn:{n:'棘の指輪',k:'r',c:2,g:'midori',d:'攻撃を受けると、敵にはね返す',f:s=>s.ib=1},
 ibara:{n:'茨の指輪',k:'r',c:4,g:'midori',d:'攻撃を受けると、敵に大きくはね返す',f:s=>s.ib=2.2},
 ch1:{n:'連撃の指輪',k:'r',c:3,g:'ao',d:'攻撃が当たると、15%で追いうちが出る',f:s=>s.ch=.15},
 ch2:{n:'超連撃の指輪',k:'r',c:5,g:'ao',d:'攻撃が当たると、30%で追いうちが出る',f:s=>s.ch=.30},
 crt:{n:'暗殺者の指輪',k:'r',c:4,g:'kuro',d:'10%で会心の一撃（ダメージ2倍）',f:s=>s.cr=.10},
 dg5:{n:'回避の指輪',k:'r',c:3,g:'shiro',d:'敵の攻撃を10%でかわす',f:s=>s.ev=.10},
 ar1:{n:'自動回復の指輪',k:'r',c:3,g:'momo',d:'5秒ごとにHPが2回復',f:s=>s.rg=2},
 mr1:{n:'自動魔力回復の指輪',k:'r',c:3,g:'murasaki',d:'MPが少しずつ回復する',f:s=>s.mr=1.1},
 tmr:{n:'時短の指輪',k:'r',c:4,g:'shiro',d:'QとEの技の待ち時間 -15%',f:s=>s.cd*=.85},
 soul:{n:'魂の指輪',k:'r',c:5,g:'murasaki',d:'倒れても半分のHPで復活する（使うとこわれる）',f:s=>s.soul=1},
 bsk:{n:'バーサーカーの指輪',k:'r',c:5,g:'aka',d:'攻撃力 +35%。そのかわり最大HPが半分',f:s=>{s.atk*=1.35;s.half=1}},
 oni:{n:'鬼神の指輪',k:'r',c:6,g:'kuro',d:'重い一撃のダメージ +30%',f:s=>s.bg*=1.3},
 mirr:{n:'ミレイリング',k:'r',c:3,g:'ao',d:'店の品物がセールになりやすくなる（3倍）',f:s=>s.sale=3},
 ast:{n:'アストラルリング',k:'r',c:6,g:'aka',d:'最大HP +30。アストラルが付けると、HP半分以下で攻撃力1.2倍',f:(s,c)=>{s.hp+=30;if(c==='astral')s.low=1.2}},
 elf:{n:'エルフィンリング',k:'r',c:6,g:'midori',d:'MPの回復 +40%。エルフィンが付けると +80%',f:(s,c)=>s.mp*=c==='elfin'?1.8:1.4},
 hp1:{n:'命の首飾りⅠ',k:'n',c:1,g:'aka',d:'最大HP +15',f:s=>s.hp+=15},
 hp2:{n:'命の首飾りⅡ',k:'n',c:3,g:'aka',d:'最大HP +25',f:s=>s.hp+=25},
 hp3:{n:'命の首飾りⅢ',k:'n',c:5,g:'aka',d:'最大HP +40',f:s=>s.hp+=40},
 heal:{n:'癒しの首飾り',k:'n',c:1,g:'midori',d:'癒しの灯の回復量 +30%',f:s=>s.heal*=1.3},
 mp1:{n:'魔力の首飾りⅠ',k:'n',c:1,g:'ao',d:'MPの回復 +20%',f:s=>s.mp*=1.2},
 mp2:{n:'魔力の首飾りⅡ',k:'n',c:3,g:'ao',d:'MPの回復 +35%',f:s=>s.mp*=1.35},
 fang:{n:'吸血牙の首飾り',k:'n',c:3,g:'kuro',d:'重い一撃を当てると、HPが1回復',f:s=>s.st=1},
 guard:{n:'守護の首飾り',k:'n',c:3,g:'ki',d:'戦いの始めに 盾25が付く',f:s=>s.sh=25},
 nd:{n:'ステータスダウン無効のネックレス',k:'n',c:2,g:'shiro',d:'ガードの上からけずられなくなる',f:s=>s.nd=1}};
export const KN={r:'指輪',n:'首飾り'};
const icon=(a,c='')=>`<img class="${c}" src="img/ac_${a.k==='r'?'ring':'necklace'}_${a.g}.webp" alt="">`,G='<i class="gi"></i>';
// 宿命札の 強さの格(値段)と 会話の種類
const FT={rai:[2,'magic'],kagami:[2,'support'],ren:[2,'phys'],kage:[2,'phys'],hoshi:[2,'magic'],tomoshi:[1,'heal'],gake:[2,'phys'],fushi:[3,'support'],utage:[2,'phys'],michi:[3,'support'],oi:[2,'magic'],kudaki:[3,'magic'],raiu:[2,'magic'],hinoko:[1,'magic'],yon:[2,'phys'],toge:[1,'support'],honoo:[2,'phys']};
// 札の中に書く みじかい説明(くわしい文は 窓で)
const SD={rai:'ジャスト回避で<wbr>雷が落ちる',kagami:'ジャストガードで<wbr>光をはね返す',ren:'12回当てるごとに<wbr>光の刃がとぶ',kage:'ジャスト後の反撃が<wbr>2回当たる',hoshi:'空中攻撃で<wbr>星が落ちてくる',tomoshi:'癒しの光が<wbr>敵にも当たる',gake:'HP30%以下で<wbr>攻撃力1.4倍',fushi:'倒れても<wbr>1回だけ復活',utage:'体幹を崩すと<wbr>追いうちがつく',michi:'ジャスト3回で<wbr>QとEがすぐ使える',oi:'2つ目の竜巻が<wbr>追いかける',kudaki:'凍った敵をくだいて<wbr>大ダメージ',raiu:'雷が3本から<wbr>5本になる',hinoko:'火の玉が当たると<wbr>3秒もえる',yon:'3回攻撃の最後に<wbr>十字斬り',toge:'盾で受けると<wbr>はね返す',honoo:'最後の一撃で<wbr>炎がふき上がる'};
const sv=d=>`<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`,ICO={rest:sv('<path d="M15.5 3.2a8.6 8.6 0 1 0 5.6 11.6A7.4 7.4 0 0 1 15.5 3.2Z"/><path class="n" d="M15 6.5h4l-4 4.4h4"/>'),upd:sv('<path class="n" d="M19.5 9.5A8 8 0 0 0 5 7.6M4.5 14.5A8 8 0 0 0 19 16.4"/><path d="M5.6 2.8 4.2 9l6-1.7ZM18.4 21.2l1.4-6.2-6 1.7Z"/>'),bag:sv('<path class="n" d="M8.5 7.5V6a3.5 3.5 0 0 1 7 0v1.5"/><path d="M4.6 7.5h14.8l1.4 11.2a2 2 0 0 1-2 2.3H5.2a2 2 0 0 1-2-2.3Z"/><path class="h" d="M12 11.2l1.3 2.6 2.9.4-2.1 2 .5 2.8-2.6-1.3-2.6 1.3.5-2.8-2.1-2 2.9-.4Z"/>')};
// ---- せりふ(原作のまま。この店に合わない物だけ 抜いた) ----
const SHM={phys:['いい切れ味だよ！ばっさりいっちゃって！','物理で押すなら、これは外せないね！','お客さん、力自慢だね〜！毎度あり！'],magic:['お目が高い！魔力がびりびりしてるよ〜','魔法カードね！扱いには気をつけてね！','きれいな光でしょ？毎度あり！'],heal:['回復は命綱！いい選択だよ！','これがあれば安心だね、毎度あり！','傷はちゃんと癒やしていってね！'],support:['守りも強化も大事だよね！毎度あり！','堅実だね〜　長生きするタイプだ！','準備万端って感じだね！'],ring:['指輪は目立つよ〜　似合ってる！','いい指輪でしょ？大事にしてね！','指にはめたら、もう離せないよ〜！'],neck:['ネックレスはお守りにもなるんだよ！','首元がきらっとして素敵だよ！','いいネックレス選んだね、毎度あり！'],enh:['カードを鍛えるなら、任せて！','強化は大事だよ〜　しっかりね！','腕によりをかけて磨いちゃうよ！'],restAsk:['どう？休んでく？','疲れた顔してるよ？休んでいく？','ふかふかのベッドあるよ？休んでく？'],restBuy:['ゆっくり休んでね！','ぐっすり眠って、元気になってね！','おやすみなさい　いい夢見てね！']};
const SKL=['そのカード、今日入ったばかりだよ！','アクセサリーもあるよ、見てって！','お客さん、いい目してるね！','ゆっくり選んでってね〜','買ってくれたら、おまけで笑顔をつけちゃう！','いい品ばっかりだよ！','迷ってるなら、おすすめを教えちゃおっか？','今日はお客さんが少なくて暇なんだ〜','レアな品が入ってるかもよ？','お得意さんになってくれたら嬉しいな！'];
const PL={astral:{idle:['……ふむ　悪くない品揃えだ','無駄な物は要らない　必要な物だけ選ぶ','落ち着いて選べば、見えてくるものがある','強くなるためなら、惜しまない','……値段は妥当か','質の良い物は、見ればわかる','焦る必要はない　じっくり見よう','装備が命を分ける　慎重にいこう','ここで備えれば、先が楽になる'],buy:['いい買い物だ','よし、これで戦える！','必ず役に立てる','……これは当たりだな'],bye:['世話になった','また来る','では、迷宮に戻るとしよう'],poor:['……手持ちが足りないな','今は我慢だ　次の戦いで稼ぐ','もう少し稼いでからだな'],rich:['そろそろ備えを固めるか','金はある　迷わず選ぼう','ここは奮発してもいいな']},
 elfin:{idle:['わぁ、きれいなカード…ふわぁ','どれにしようかなぁ…迷っちゃう','あ、これ好きかも　えへへ','ねぇ店員さん、おすすめはどれ？','魔力が上がる物、あるかなぁ','お店って、なんだかわくわくするね','この指輪、きらきらしてる…','ふんふ〜ん、どれも素敵だなぁ','あれもこれも欲しくなっちゃう…','ちゃんと選ばなきゃ、だよね'],buy:['ありがとう！大事にするね','えへへ、いい買い物しちゃった','これでもっと頑張れるよ','わぁい、嬉しいなぁ'],bye:['またね、店員さん','また来るね〜','いい買い物できたよ、ありがとう'],poor:['うーん、お金が足りないなぁ…','それ高すぎるよ…','ごめんね、今は買えないや'],rich:['今日はちょっと奮発しちゃおうかな','全部買っちゃおうかな…？','たくさん買えそう、えへへ']}};
const SHH={astral:{phys:['この刃なら、頼れそうだ','斬れ味は申し分ない','この一振りに、懸けてみよう'],magic:['魔法か……私には不慣れだが','使いこなしてみせよう','扱い方は、これから学ぶとしよう'],heal:['傷を癒やす手段は必要だな','備えあれば憂いなし、だ','倒れるわけにはいかないからな'],support:['守りを固めるのも戦術だ','堅実にいこう','まずは守り抜くことだ'],ring:['指輪か……悪くない','これを身につけて戦おう','指に馴染みそうだ'],neck:['首飾りか　お守り代わりにしよう','いい品だ　大切にする','これで気も引き締まる'],enh:['鍛え直せば、まだ強くなれる','まだ磨ける余地はあるはずだ'],rest:['少し休むとしよう','……ありがたい、助かる','しっかり休んで、また進もう']},
 elfin:{phys:['ちょっと痛そうだけど…頑張ってみるね','杖で殴る…わけじゃないよね？えへへ','ちょっと怖いけど、頑張るよぉ'],magic:['わぁ、魔法のカード！これ好き！','ふわぁ…魔力がきらきらしてる','この魔法、早く使ってみたいなぁ'],heal:['これで安心だね、えへへ','ケガしても安心だね、えへへ'],support:['これがあれば心強いなぁ','ふんふん、守りも大事だよね','ふわふわ守ってくれるかなぁ'],ring:['わぁ、指輪！きらきらしてる…','似合うかなぁ？えへへ','指がきらきらして嬉しいなぁ'],neck:['ネックレス、かわいい…！','首元がきらきらして嬉しいなぁ','首にかけると、ちょっと大人っぽいかな？'],enh:['もっと強くなれるかな？えへへ','ぴかぴかに強くなぁれ'],rest:['ふわぁ…ゆっくり休むね','ありがとう、ぐっすり眠れそう','おふとんが恋しいなぁ…ふわぁ']}};
// ---- お金と 値段 ----
export const START=500,UPMAX=5;
export const reward=(lv,rank,adv,s)=>Math.round((170+lv*24)*({S:1.5,A:1.25,B:1.1}[rank]||1)*(adv?1:.3)*(s?.gold||1));
const SALE=.05,PR=3;
export function makeShop(x){ // x:{save,store,stats,sfx,names,hero3(ev),mirei(),close(next)}
  const {save,store,sfx}=x,P=()=>save.char,mine=()=>save.cards.map((c,i)=>c).filter(c=>{const f=cardOf(c);return f&&(!f.h||f.h===P())});
  let S=null,lv=0,dlg=null,tt=0,qt=0,hb=0,next=null,leaving=false,tap=0;
  const cardsLeft=()=>FUDA.map((f,i)=>i).filter(i=>(!FUDA[i].h||FUDA[i].h===P())&&!save.cards.includes(BASE+i));
  const shuf=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
  function stock(){const F=(lv)*10,sl=SALE*(x.stats().sale||1),sale=o=>{if(Math.random()<sl){o.sale=1;o.p=Math.max(1,Math.round(o.p/2))}return o};
    const c=shuf(cardsLeft()).slice(0,4).map(i=>{const t=FT[FUDA[i].k][0];return sale({i:BASE+i,p:Math.round((t*35+R(0,20)+F*.4)*PR),sold:0})});
    // 深い層ほど 良い品。持っている物は 出さない
    const cap=2+lv*.55,A=shuf(Object.keys(ACC).filter(k=>!save.acc.includes(k)&&ACC[k].c<=cap&&!(k==='ast'&&P()!=='astral'&&Math.random()<.7)&&!(k==='elf'&&P()!=='elfin'&&Math.random()<.7))),a=[];for(const k of A){if(a.length>=3)break;if(a.length===2&&a.every(q=>ACC[q].k===ACC[k].k)&&A.some(q=>ACC[q].k!==ACC[k].k))continue;a.push(k)}
    return{c,a:a.map(k=>sale({k,p:Math.round((50+ACC[k].c*26+F*.5+R(0,24))*2),sold:0}))}}
  const upd=()=>Math.round(Math.round(60+lv*6)*2**((S.u||0)/2)),enhP=l=>Math.round((48+lv*4)*(l?1.9:1)*2);
  function fill(){S=save.shop;if(!S||S.f!==lv){S=save.shop={f:lv,...stock(),h:{p:120+lv*14,sold:0},u:0};store()}}
  // ---- 会話 ----
  const say=(t,hop)=>{const e=$('sh_m');e.textContent=t;e.classList.remove('pop');void e.offsetWidth;e.classList.add('pop');x.mirei()?.say(t);if(hop)x.mirei()?.hop();qt=0};
  const hsay=(t)=>{const e=$('sh_h');e.textContent=t;e.hidden=false;e.classList.remove('pop');void e.offsetWidth;e.classList.add('pop');hb=4.4};
  const poor=()=>{sfx('dame');say('お金が足りないみたい…');hsay(pick(PL[P()].poor));x.hero3('poor');const g=$('sh_gold');g.classList.remove('ng');void g.offsetWidth;g.classList.add('ng')};
  // ---- 画面 ----
  const price=(o)=>`<em class="pr${save.gold>=o.p?'':' no'}">${o.sale?`<s>${o.p*2}</s>`:''}${o.p}${G}</em>`;
  const stars=l=>l?`<u class="lv">${'★'.repeat(l)}</u>`:'';
  function draw(pop){if(!S)return;const s=$('shop');$('sh_g').textContent=save.gold;$('sh_f').textContent=(lv+1)*10+'層へ 向かう前';$('sh_n').textContent=$('sh_hn').textContent=x.names[P()];$('sh_ic').src=`img/fc_${P()}.webp`;
    for(const k of ['r','n']){const a=ACC[save.eq[k]];$('sh_e'+k).innerHTML=`<small>${KN[k]}</small>${a?icon(a)+`<b>${a.n}</b>`:'<b class="no">なし</b>'}`}
    $('sh_c').innerHTML=S.c.map((c,i)=>{const f=cardOf(c.i);return`<button class="it ${pop?'in':''}" style="--i:${i}" data-t="c" data-i="${i}" ${c.sold?'disabled':''} aria-label="${f.n} ${c.p}ゴールド"><span class="fuda">${cardHTML(f)}<small>${SD[f.k]||f.d}</small></span>${c.sale&&!c.sold?'<b class="salet">セール！</b>':''}${c.sold?'<b class="soldt">売り切れ</b>':price(c)}</button>`}).join('')+Array.from({length:4-S.c.length},()=>'<div class="it nai"><span>品切れ</span></div>').join('')+`<button class="it enh ${pop?'in':''}" style="--i:4" data-t="e"><span class="fuda"><img src="img/shop_enh.webp" alt=""></span><em class="pr e">札を鍛える</em></button>`;
    $('sh_a').innerHTML=S.a.map((a,i)=>{const d=ACC[a.k];return`<button class="ac ${pop?'in':''}" style="--i:${i+2}" data-t="a" data-i="${i}" ${a.sold?'disabled':''}>${icon(d)}<b>${d.n}</b><span>${d.d}</span>${a.sold?'<b class="soldt">売り切れ</b>':price(a)}${a.sale&&!a.sold?'<b class="salet">セール！</b>':''}</button>`}).join('')||'<div class="ac nai"><span>アクセサリーは 売り切れ</span></div>';
    const h=$('sh_rest'),hd=S.h.sold||save.rest;h.disabled=!!hd;h.innerHTML=`${ICO.rest}<b>休んでいく</b><span>${hd?'元気いっぱい！':'次の層 最大HP+20'}</span>${hd?'':`<em class="pr${save.gold>=S.h.p?'':' no'}">${S.h.p}${G}</em>`}`;
    const u=$('sh_upd'),ud=S.u>=UPMAX;u.disabled=ud;u.innerHTML=`${ICO.upd}<b>品ぞろえの更新</b><span>${ud?'今日は ここまで':'残り'+(UPMAX-S.u)+'回'}</span>${ud?'':`<em class="pr${save.gold>=upd()?'':' no'}">${upd()}${G}</em>`}`;
    $('sh_bag').innerHTML=ICO.bag+'<b>持ち物</b><span>付けかえ・札を見る</span>'}
  // ---- 窓 ----
  const open=(html,cls='')=>{dlg=document.activeElement?.dataset?.t?{...document.activeElement.dataset}:{};const d=$('sh_dlg');d.innerHTML=`<div class="dl ${cls}">${html}</div>`;d.hidden=false;$('sh_body').inert=true;(d.querySelector('.pri2')||d.querySelector('button'))?.focus({preventScroll:true})};
  const shut=()=>{$('sh_dlg').hidden=true;$('sh_dlg').innerHTML='';$('sh_body').inert=false;const q=dlg;dlg=null;if(q?.t)document.querySelector(`#sh_body [data-t="${q.t}"]${q.i!==undefined?`[data-i="${q.i}"]`:''}`)?.focus({preventScroll:true})};
  // 数字がどう変わるか
  const LB=[['hp','最大HP',v=>Math.round(v)],['atk','攻撃力',v=>Math.round(v*100)+'%'],['def','受けるダメージ',v=>Math.round(v*100)+'%',1],['heal','回復量',v=>Math.round(v*100)+'%'],['mp','MPの回復',v=>Math.round(v*100)+'%'],['cd','QとEの待ち時間',v=>Math.round(v*100)+'%',1],['gold','もらえるお金',v=>Math.round(v*100)+'%']];
  const diff=(k)=>{const a=ACC[k],o=save.eq[a.k],A=x.stats();save.eq[a.k]=k;const B=x.stats();save.eq[a.k]=o;return LB.filter(([q])=>Math.abs(A[q]-B[q])>1e-6).map(([q,n,f,rv])=>`<li><span>${n}</span>${f(A[q])}<i>→</i><b class="${(B[q]>A[q])!==!!rv?'up':'dn'}">${f(B[q])}</b></li>`).join('')};
  const buyBtn=(p,t='買う')=>`<div class="row2"><button class="rb pri2" data-do="ok"><i>✔</i><span>${t}</span></button><button class="rb" data-do="no"><i>↩</i><span>やめる</span></button></div>`;
  const money=p=>`<p class="mo">${save.gold}${G}<i>→</i><b>${save.gold-p}</b>${G}</p>`;
  let act=null;
  function ask(t,i){if(leaving)return;const o=t==='c'?S.c[i]:t==='a'?S.a[i]:null;if(o&&o.sold)return;
    if(t==='c'){if(save.gold<o.p)return poor();const f=cardOf(o.i);sfx('rustle');act=()=>buyC(i);open(`<span class="fuda big">${cardHTML(f)}</span><div class="tx"><h3>${f.n}</h3><p>${f.d}</p><p class="nt">${f.h?'この札は '+x.names[f.h]+'だけが使えます':'買うと、この冒険の間 ずっと効きます'}</p>${money(o.p)}${buyBtn(o.p)}</div>`,'dc')}
    if(t==='a'){if(save.gold<o.p)return poor();const a=ACC[o.k],c=ACC[save.eq[a.k]];sfx('rustle');act=()=>buyA(i);open(`<div class="gem">${icon(a)}</div><div class="tx"><h3>${a.n}</h3><p>${a.d}</p><ul>${diff(o.k)}</ul><p class="nt">${c?`今付けている「${c.n}」は 持ち物に残ります`:KN[a.k]+'は 1つ付けられます'}</p>${money(o.p)}${buyBtn(o.p,'買って付ける')}</div>`,'da')}
    if(t==='h'){if(save.gold<S.h.p)return poor();sfx('rustle');say(pick(SHM.restAsk));act=rest;open(`<div class="gem zz">${ICO.rest}</div><div class="tx"><h3>休んでいく</h3><p>ふかふかのベッドで ぐっすり。次の層に勝つまで、最大HPが20ふえます。</p>${money(S.h.p)}${buyBtn(S.h.p,'休む')}</div>`,'da')}
    if(t==='u'){const p=upd();if(S.u>=UPMAX)return;if(save.gold<p)return poor();sfx('rustle');say('ラインナップを更新する？');act=renew;open(`<div class="gem zz">${ICO.upd}</div><div class="tx"><h3>品ぞろえの更新</h3><p>カードとアクセサリーを 全部入れかえます。更新するたびに 少しずつ高くなります（あと${UPMAX-S.u}回）。</p>${money(p)}${buyBtn(p,'更新する')}</div>`,'da')}
    if(t==='e')kitae();if(t==='b')bag()}
  // ---- 買う ----
  const pay=p=>{save.gold-=p;store();coins()};
  const got=(cat,el)=>{say(pick(SHM[cat]),true);hearts();x.hero3('buy');setTimeout(()=>{if(S&&!leaving)hsay(pick(SHH[P()][cat]||PL[P()].buy))},750);fly(el)};
  function buyC(i){const c=S.c[i];if(c.sold||save.gold<c.p)return;const el=document.querySelector(`#sh_c [data-i="${i}"] .fuda`);pay(c.p);c.sold=1;save.cards.push(c.i);store();sfx('buy');const r=el?.getBoundingClientRect(),n=el?.cloneNode(true);draw();got(FT[cardOf(c.i).k][1],n&&{n,r})}
  function buyA(i){const a=S.a[i];if(a.sold||save.gold<a.p)return;const el=document.querySelector(`#sh_a [data-i="${i}"] img`),r=el?.getBoundingClientRect(),n=el?.cloneNode(true);pay(a.p);a.sold=1;if(!save.acc.includes(a.k))save.acc.push(a.k);save.eq[ACC[a.k].k]=a.k;store();sfx('buy');draw();got(ACC[a.k].k==='r'?'ring':'neck',n&&{n,r})}
  function rest(){if(S.h.sold||save.gold<S.h.p)return;pay(S.h.p);S.h.sold=1;save.rest=1;store();sfx('rest');draw();say(pick(SHM.restBuy),true);x.hero3('rest');setTimeout(()=>S&&!leaving&&hsay(pick(SHH[P()].rest)),700);const f=document.createElement('div');f.className='shfl';$('shop').append(f);setTimeout(()=>f.remove(),1500)}
  function renew(){const p=upd();if(S.u>=UPMAX||save.gold<p)return;pay(p);S.u++;Object.assign(S,stock());store();sfx('rustle');setTimeout(()=>sfx('item'),180);draw(1);say('ラインナップを入れ替えたよ！',true)}
  // ---- 札を鍛える ----
  let sel=null;
  function kitae(k){const L=mine();if(!L.length){sfx('dame');say('鍛える札を まだ持ってないみたい。まずは1枚どう？');return}sfx('rustle');if(sel===null||!L.includes(sel))sel=L.find(c=>(save.lv[cardOf(c).k]||0)<MAXLV)??L[0];drawK();if(k!==0)say(pick(SHM.enh))}
  function drawK(msg){const L=mine(),f=cardOf(sel),l=save.lv[f.k]||0,p=enhP(l),mx=l>=MAXLV;act=null;
    open(`<div class="khead"><h3>札を鍛える</h3><p>札をえらんで、強くします（1枚 2回まで）</p><em class="pr g">${save.gold}${G}</em></div><div class="kl">${L.map(c=>{const g=cardOf(c),q=save.lv[g.k]||0;return`<button class="ki${c===sel?' on':''}" data-k="${c}" aria-label="${g.n}"><span class="fuda">${cardHTML(g)}</span>${stars(q)}</button>`}).join('')}</div><div class="kd"><div><h3>${f.n}${stars(l)}</h3><p>${f.d}</p><p class="nx">${mx?'これ以上は 強くなりません':`<i>次</i>${LV[f.k][l]}`}</p></div><div class="row2"><button class="rb pri2" data-do="k" ${mx?'disabled':''}><i>⚒</i><span>${mx?'最大':'鍛える'}${mx?'':`<em class="pr${save.gold>=p?'':' no'}">${p}${G}</em>`}</span></button><button class="rb" data-do="no"><i>↩</i><span>もどる</span></button></div></div>`,'dk');
    if(msg){const e=document.querySelector('#sh_dlg .ki.on');e?.classList.add('fl');e?.scrollIntoView({block:'nearest',inline:'nearest'})}}
  function doK(){const f=cardOf(sel),l=save.lv[f.k]||0,p=enhP(l);if(l>=MAXLV)return;if(save.gold<p)return poor();pay(p);save.lv[f.k]=l+1;store();sfx('kitae');draw();drawK(1);say(pick(SHM.enh),true);x.hero3('buy');hsay(pick(SHH[P()].enh))}
  // ---- 持ち物 ----
  function bag(){sfx('rustle');act=null;const sec=k=>`<h4>${KN[k]}</h4><div class="bl">${save.acc.filter(a=>ACC[a]?.k===k).map(a=>`<button class="bi${save.eq[k]===a?' on':''}" data-q="${a}">${icon(ACC[a])}<b>${ACC[a].n}</b><span>${ACC[a].d}</span>${save.eq[k]===a?'<u>付けている</u>':''}</button>`).join('')||'<p class="nt">まだ持っていません</p>'}</div>`,L=mine();
    open(`<div class="khead"><h3>持ち物</h3><p>押すと 付けかえられます（お金はかかりません）</p></div><div class="bw">${sec('r')}${sec('n')}<h4>宿命札</h4><div class="bl">${L.map(c=>{const f=cardOf(c),l=save.lv[f.k]||0;return`<div class="bi"><img class="c" src="img/fn_${f.i}.webp" alt=""><b>${f.n}${stars(l)}</b><span>${f.d}${l?`<br><i>${LV[f.k][l-1]}</i>`:''}</span></div>`}).join('')||'<p class="nt">まだ持っていません</p>'}</div></div><div class="row2"><button class="rb pri2" data-do="no"><i>↩</i><span>閉じる</span></button></div>`,'db')}
  // ---- 光の演出(画面の部品) ----
  const box=()=>{let b=$('sh_fx');return b};
  const at=(h,x0,y0,css)=>{const e=document.createElement('i');e.innerHTML=h;e.style.cssText=`left:${x0}px;top:${y0}px;`+css;box().append(e);return e};
  // お金は さいふから ミレイの手へ, 買った品は 主人公へ とぶ(だれが 何をしたか 見てわかるように)
  function coins(){const r=$('sh_gold').getBoundingClientRect(),v=innerWidth<innerHeight,x0=r.left+r.width*.35,y0=r.top+r.height*.5,tx=innerWidth*(v?.13:.065)-x0,ty=innerHeight*(v?.80:.27)-y0;for(let i=0;i<8;i++){const e=at('<i class="gi"></i>',x0,y0,`font-size:${Math.max(20,innerHeight*.034)}px;opacity:0`),h=R(-.10,.05)*innerHeight;e.animate([{translate:'0 0',opacity:1,scale:.7},{translate:`${tx*.45}px ${ty*.4+h}px`,opacity:1,scale:1.1,offset:.48},{translate:`${tx+R(-14,14)}px ${ty+R(-10,10)}px`,opacity:1,scale:.85,offset:.97},{translate:`${tx}px ${ty}px`,opacity:0,scale:.5}],{duration:R(620,720),delay:i*48,easing:'cubic-bezier(.45,.05,.6,1)'}).onfinish=()=>e.remove()}$('sh_g').animate([{scale:1.25,color:'#fff'},{scale:1}],{duration:380})}
  function hearts(){const v=innerWidth<innerHeight;for(let i=0;i<9;i++){const e=at('<svg viewBox="0 0 24 24" style="display:block;width:1em"><path d="M12 21C5 15.5 2 12 2 8.2A5.3 5.3 0 0 1 12 6a5.3 5.3 0 0 1 10 2.2C22 12 19 15.5 12 21Z" fill="'+pick(['#ff7fa8','#ff9dbd','#ff6a93'])+'" stroke="#fff" stroke-width="1.6"/></svg>',v?innerWidth*R(.06,.44):innerWidth*R(.05,.21),v?innerHeight*R(.72,.8):innerHeight*R(.24,.5),`font-size:${innerHeight*R(.022,.04)}px`);e.animate([{translate:'0 10px',opacity:0,scale:.4},{opacity:1,scale:1,offset:.25},{translate:`${R(-30,40)}px ${-innerHeight*R(.08,.17)}px`,opacity:0,scale:1.1}],{duration:R(1100,1700),delay:420+R(0,350),easing:'ease-out',fill:'backwards'}).onfinish=()=>e.remove()}}
  function fly(o){if(!o)return;const {n,r}=o,v=innerWidth<innerHeight;n.style.cssText=`position:fixed;left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px;z-index:30;pointer-events:none`;box().append(n);const tx=innerWidth*(v?.74:.87)-(r.left+r.width/2),ty=innerHeight*(v?.80:.52)-(r.top+r.height/2);n.animate([{translate:'0 0',scale:1,filter:'brightness(1)'},{translate:`${tx*.25}px ${ty*.3-90}px`,scale:1.18,filter:'brightness(1.5) drop-shadow(0 0 18px #ffe29a)',offset:.4},{translate:`${tx}px ${ty}px`,scale:.14,filter:'brightness(1.6)',opacity:.75}],{duration:820,easing:'cubic-bezier(.4,0,.4,1)'}).onfinish=()=>{n.remove();for(let i=0;i<16;i++){const a=i/16*6.28,e=at('✦',innerWidth*(v?.74:.87),innerHeight*(v?.80:.52),`font-size:${R(12,24)}px;color:${pick(['#ffe9a8','#fff','#ffc95a'])}`);e.animate([{translate:'0 0',opacity:1,scale:.4},{translate:`${Math.cos(a)*R(50,120)}px ${Math.sin(a)*R(50,120)}px`,opacity:0,scale:1.1}],{duration:R(450,800),easing:'ease-out'}).onfinish=()=>e.remove()}}}
  // ---- 出入り ----
  const el=$('shop');
  el.addEventListener('click',e=>{if(!S||leaving)return;const b=e.target.closest('button');if(b&&b.id==='sh_see')return;if(!b){if(e.target===$('sh_dlg')){sfx('can');shut()}else if($('sh_dlg').hidden&&tap<=0&&(innerWidth<innerHeight?e.clientX<innerWidth*.5&&e.clientY>innerHeight*.62:e.clientX<innerWidth*.23)){tap=1.2;sfx('ok',{v:.5});say(pick(SKL),true);x.mirei()?.wave(1.1)}return}const d=b.dataset;
    if(d.do==='no'){sfx('can');shut();sel=null;say('いいよ、ゆっくり見てって！');return}if(d.do==='ok'){const f=act;act=null;shut();f?.();return}if(d.do==='k')return doK();
    if(d.k!==undefined){sfx('card');sel=+d.k;const y=document.querySelector('#sh_dlg .kl')?.scrollTop;drawK();const l=document.querySelector('#sh_dlg .kl');if(l)l.scrollTop=y;document.querySelector('#sh_dlg .ki.on')?.focus({preventScroll:true});return}
    if(d.q){const k=ACC[d.q].k;save.eq[k]=save.eq[k]===d.q?null:d.q;store();sfx('item');draw();bag();document.querySelector(`#sh_dlg [data-q="${d.q}"]`)?.focus({preventScroll:true});return}
    if(d.t)ask(d.t,+d.i)});
  let see=false;const setSee=v=>{see=v;el.classList.toggle('see',v);const b=$('sh_see');b.setAttribute('aria-pressed',v);b.querySelector('span').textContent=v?'買い物にもどる':'店内を見る'};$('sh_see').addEventListener('click',()=>{if(!S||leaving)return;sfx(see?'can':'ok');setSee(!see);if(see)x.mirei()?.say('ゆっくり見てって')});
  addEventListener('keydown',e=>{if(!S||leaving||e.code!=='Escape')return;if(see){e.preventDefault();sfx('can');setSee(false)}else if(!$('sh_dlg').hidden){e.preventDefault();sfx('can');shut()}});
  $('sh_out').addEventListener('click',()=>{if(!S||leaving)return;leaving=true;sfx('door');setTimeout(()=>sfx('shopin',{v:.5}),160);say('また来てね！',true);x.mirei()?.wave(1.6);hsay(pick(PL[P()].bye));el.classList.add('out');setTimeout(()=>{const n=next;S=null;leaving=false;x.close(n)},1250)});
  return{get on(){return!!S},get see(){return see},stock,
    open(l,nx,label){lv=Math.min(9,l);next=nx;leaving=false;sel=null;act=null;fill();el.classList.remove('out');setSee(false);$('sh_dlg').hidden=true;$('sh_body').inert=false;$('sh_out').querySelector('small').textContent=label;$('sh_h').hidden=true;draw(1);tt=0;qt=0;hb=0;say('いらっしゃい！今日は何買ってく？',true);x.mirei()?.wave(1.5)},
    tick(dt){tap-=dt;if(!S||leaving)return;if(hb>0&&(hb-=dt)<=0)$('sh_h').hidden=true;qt+=dt;if(!$('sh_dlg').hidden)return;tt+=dt;if(tt>2.4&&tt-dt<=2.4)hsay(pick(PL[P()].idle));if(tt>9&&qt>5){tt=2.5;say(pick(SKL));setTimeout(()=>{if(!S||leaving||!$('sh_dlg').hidden)return;const ch=Math.min(...S.c.concat(S.a).filter(o=>!o.sold).map(o=>o.p),9999),q=PL[P()];hsay(pick(save.gold<ch&&Math.random()<.6?q.poor:save.gold>700&&Math.random()<.4?q.rich:q.idle))},2200)}},draw,ask}}
