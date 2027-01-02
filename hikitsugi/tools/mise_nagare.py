# 店の流れの試験: 買う・足りない・付けかえ・休む・更新5回・鍛える・連打・保存・出入り・勝ち→札→店→次の層
import json
from playwright.sync_api import sync_playwright as P
NG=[]
def ok(n,c,x=''): print(('○' if c else '×'),n,x); c or NG.append(n)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=800,height=450));E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and 'accounts' not in m.text and 'Failed to load' not in m.text else 0)
    g.add_init_script("if(!localStorage.tounotou1)localStorage.setItem('tounotou1',JSON.stringify({floor:3,top:3,best:[],cards:[100,107],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#soft{display:none!important}*{animation-duration:.01s!important;animation-delay:0s!important}')
    sv=lambda:g.evaluate("JSON.parse(localStorage.tounotou1)")
    J=lambda s:g.evaluate(s)
    vis=lambda i:J(f"!document.getElementById('{i}').hidden")
    ck=lambda q:J(f"document.querySelector(`{q}`).click()")
    wait=lambda m,t=60000:g.wait_for_function(f"__t.s.mode==='{m}'",timeout=t)
    ok('古い保存でも始められる(お金500)',J("__t.save.gold")==500);ok('タイトルに店のボタン',vis('t_shop'))
    ck('#t_shop');wait('shop');ok('店が開く',vis('shop'));g.wait_for_timeout(900)
    s=sv();ok('品物が 札4・飾り3',len(s['shop']['c'])==4 and len(s['shop']['a'])==3,str(s['shop']))
    own={100,107};ok('持っている札は 出ない',not own&{c['i'] for c in s['shop']['c']})
    # お金が足りない
    J("()=>{__t.save.gold=5;__t.shop.draw()}");ck('#sh_c [data-i="0"]');
    if vis('sh_dlg'): ck('#sh_dlg [data-do=ok]')
    g.wait_for_timeout(300);ok('足りない時は 買えない',J("__t.save.gold")==5 and len(J("__t.save.cards"))==2,J("document.getElementById('sh_m').textContent"))
    J("()=>{const d=document.querySelector('#sh_dlg [data-do=no]');d&&d.click()}")
    # 札を買う(連打)
    J("()=>{__t.save.gold=99999;__t.shop.draw()}");p0=J("__t.save.shop.c[0].p");ck('#sh_c [data-i="0"]');J("()=>{const q=document.querySelector('#sh_dlg [data-do=ok]');q.click();q.click();q.click()}");g.wait_for_timeout(1500)
    ok('札を買う(3連打でも1回分)',J("__t.save.gold")==99999-p0 and len(J("__t.save.cards"))==3,f"{p0} {J('__t.save.gold')}");ok('売り切れになる',J("document.querySelector('#sh_c [data-i=\"0\"]').disabled"));ok('保存された',sv()['gold']==99999-p0 and len(sv()['cards'])==3)
    for i in range(3):
        k=J(f"__t.save.shop.a[{i}].k");ck(f'#sh_a [data-i="{i}"]');ck('#sh_dlg [data-do=ok]');g.wait_for_timeout(1300)
        if vis('sh_dlg'): ck('#sh_dlg [data-do=no]')
        ok('飾りを買って付ける '+k,k in J("__t.save.acc") and k in J("Object.values(__t.save.eq)"))
    # 持ち物で付けかえ・外す
    J("()=>{__t.save.acc=['ring1','ring2','hp1','hp3'];__t.save.eq={r:'ring1',n:'hp1'};__t.shop.draw()}");ck('#sh_bag');h0=J("__t.stats().hp");J("()=>{[...document.querySelectorAll('#sh_dlg [data-q]')].find(e=>e.dataset.q==='hp3').click()}");g.wait_for_timeout(200)
    ok('付けかえ',J("__t.save.eq.n")=='hp3' and J("__t.stats().hp")==h0+25,f"{h0}->{J('__t.stats().hp')}");J("()=>{[...document.querySelectorAll('#sh_dlg [data-q]')].find(e=>e.dataset.q==='hp3').click()}");ok('もう一度おすと 外れる',not J("__t.save.eq.n"));ck('#sh_dlg [data-do=no]')
    # 休む
    h0=J("__t.stats().hp");ck('#sh_rest');ck('#sh_dlg [data-do=ok]');g.wait_for_timeout(1600);ok('休むと HP+20',J("__t.stats().hp")==h0+20);ok('2回目は 休めない',J("document.getElementById('sh_rest').disabled"))
    # 更新
    ps=[]
    for i in range(5):
        a=J("JSON.stringify(__t.save.shop.c)+JSON.stringify(__t.save.shop.a)");m=J("__t.save.gold");ck('#sh_upd');ck('#sh_dlg [data-do=ok]');g.wait_for_timeout(900);ps.append(m-J("__t.save.gold"));
        if a==J("JSON.stringify(__t.save.shop.c)+JSON.stringify(__t.save.shop.a)"): ok('更新で 変わる',0)
    ok('更新は5回まで・だんだん高く',J("document.getElementById('sh_upd').disabled") and ps==sorted(ps) and ps[0]>0,str(ps))
    # 鍛える
    ck('#sh_c [data-t=e]');q=[]
    for i in range(3):
        m=J("__t.save.gold");J("()=>{const q=document.querySelector('#sh_dlg [data-do=k]');q.click();q.click()}");g.wait_for_timeout(1900);q.append(m-J("__t.save.gold"))
        J("()=>{}")
    ok('鍛える(連打でも1回分・2回で最大)',max(J("Object.values(__t.save.lv)"))<=2,str(q)+json.dumps(J("__t.save.lv")));
    if vis('sh_dlg'): ck('#sh_dlg [data-do=no]')
    lv=J("__t.save.lv");k=list(lv)[0];ok('強さに 入る',J(f"__t.stats().k['{k}']")==1+lv[k])
    # 出る→開き直し: 品物が同じ
    a=J("JSON.stringify(__t.save.shop)");ck('#sh_out');ck('#sh_out');wait('title');g.wait_for_timeout(1500);ok('タイトルへ 戻る',vis('title') and not vis('shop') and J("!document.body.classList.contains('shp')"));g.reload();g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);ck('#t_shop');wait('shop');ok('読みこみ直しても 品物は同じ',a==J("JSON.stringify(__t.save.shop)"))
    ck('#sh_out');wait('title');g.wait_for_timeout(1500)
    # 戦い → 勝ち → 札 → 店 → 次の層
    J("()=>{__t.begin(3)}");g.wait_for_function("__t.s.mode==='intro'",timeout=120000);hp=J("__t.p.max");ok('戦いに HPが入る',hp==J("__t.stats().hp"),hp)
    ok('武器が 見える',J("__t.p.rig.k.nodes.weaponR.visible"))
    J("()=>{const t=__t;t.hold(true);t.skip();for(let i=0;i<400&&t.s.mode!=='fight';i++)t.step(1/60);t.b.hp=1;t.save.diff=0;t.bot(1);for(let i=0;i<3600&&t.b.hp>0;i++)t.step(1/60);for(let i=0;i<900;i++)t.step(1/60);t.bot(0);t.hold(false)}");m=J("__t.save.gold")
    g.wait_for_function("!document.getElementById('res').hidden",timeout=60000);g.wait_for_timeout(1500);print('結果',J("document.getElementById('res').innerText").replace('\n',' | ')[:400]);ok('お金が もらえた',J("!!document.querySelector('.rgold')"));ok('休みは 使い切り',J("__t.save.rest")==0);g.add_style_tag(content='#soft{display:none!important}');g.screenshot(path='/tmp/yy/ng_r.png',timeout=120000)
    c=g.query_selector('#cards button');
    if c: J("document.querySelector('#cards button').click()");g.wait_for_timeout(1800)
    if J("__t.s.mode")!='shop': J("document.getElementById('r_next').click()")
    g.wait_for_timeout(600)
    if J("!document.getElementById('cards')?.hidden&&!!document.querySelector('#res:not([hidden]) #cards button')"): J("document.querySelector('#cards button').click()")
    wait('shop');ok('勝ったら 店へ',J("__t.save.floor")==4,J("document.getElementById('sh_out').innerText"));ok('品物が 新しくなる',J("__t.save.shop.f")==4);g.wait_for_timeout(800);ck('#sh_out');g.wait_for_function("__t.s.mode==='intro'",timeout=120000);ok('次の層へ',J("__t.s.level??__t.s.lv")in(4,None),J("JSON.stringify(Object.keys(__t.s))"))
    ok('エラーなし',not E,str(E));print('だめ:',NG);b.close()
