# コントローラー・操作変更・続きから・倒した時の消え方を試す(にせのコントローラーを使う): python3 uitest.py ポート
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
port=sys.argv[1] if len(sys.argv)>1 else '8123'; F=[]; R=[]
def ok(n,c): R.append(('○ ' if c else '× ')+n)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); cx=b.new_context(viewport=dict(width=1100,height=640)); g=cx.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("""if(!localStorage.getItem('tounotou1'))localStorage.setItem('tounotou1',JSON.stringify({floor:2,best:[],cards:[0,1],diff:1,char:'astral',vs:0,vb:0,tut:1}));window.PAD={id:'DualSense Wireless Controller (Vendor: 054c)',index:0,connected:true,mapping:'standard',axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))};window.PON=false;navigator.getGamepads=()=>PON?[PAD]:[];""")
    g.goto(f'http://localhost:{port}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.wait_for_timeout(500)
    shot=lambda:(g.screenshot(path='/tmp/s.png'),F.append(Image.open('/tmp/s.png').convert('RGB').copy()))
    def tap(i,ms=140): g.evaluate(f'PON=true;PAD.buttons[{i}].pressed=true'); g.wait_for_timeout(ms); g.evaluate(f'PAD.buttons[{i}].pressed=false'); g.wait_for_timeout(ms)
    foc=lambda:g.evaluate('document.activeElement.id||document.activeElement.textContent'); scr=lambda:g.evaluate("[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id).join()")
    ok('続きからが出る '+g.inner_text('#t_cont'),'30層' in g.inner_text('#t_cont')); shot()
    tap(13); ok('十字キーで選べる '+foc(),foc()=='t_go'); tap(13); ok('下で続きから '+foc(),foc()=='t_cont'); tap(0); ok('×ボタンで決定 '+scr(),scr()=='chs'); ok('続きは30層 '+g.inner_text('#c_go'),'30層' in g.inner_text('#c_go')); ok('消える注意は出ない',not g.is_visible('#c_note'))
    tap(1); ok('○で戻る '+scr(),scr()=='title'); g.click('#t_go'); ok('冒険に出るは10層から '+g.inner_text('#c_go'),'10層' in g.inner_text('#c_go')); ok('続きが消える注意が出る',g.is_visible('#c_note')); shot(); g.click('#c_back'); ok('戻れば続きは残る',g.is_visible('#t_cont'))
    g.click('#t_set'); shot(); g.click('#t_keys'); g.wait_for_timeout(200); shot()
    B=lambda a,w:f'#k_l [data-a="{a}"][data-w="{w}"]'
    g.click(B('atk','k')); g.keyboard.press('KeyU'); ok('攻撃のキーを U に '+g.inner_text(B('atk','k')),g.inner_text(B('atk','k'))=='U')
    g.click(B('dodge','k')); g.keyboard.press('Space'); ok('重なると入れかわる 回避='+g.inner_text(B('dodge','k'))+' ジャンプ='+g.inner_text(B('jump','k')),g.inner_text(B('dodge','k'))=='Space' and g.inner_text(B('jump','k'))=='Shift')
    g.click(B('atk','p')); g.wait_for_timeout(100); tap(5); ok('攻撃のボタンを R1 に、ガードは '+g.inner_text(B('guard','p')),g.inner_text(B('atk','p'))=='R1' and g.inner_text(B('guard','p'))=='□')
    g.reload(); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.wait_for_timeout(300); g.click('#t_set'); g.click('#t_keys'); ok('読み直しても残る',g.inner_text(B('atk','k'))=='U'); g.click('#k_def'); ok('最初の設定に戻る',g.inner_text(B('atk','k'))=='J' and g.inner_text(B('dodge','k'))=='Shift'); g.click('#keys [data-back]')
    # 戦い
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60)}''')
    st=lambda js:g.evaluate('()=>{PON=true;const t=__t,p=t.p,P=PAD;const run=n=>{for(let k=0;k<n;k++){t.b.wait=9;t.b.gen=null;p.inv=0;t.step(1/60)}};const S=new Set();const tap=(i,n=6)=>{P.buttons[i].pressed=true;for(let k=0;k<n;k++){run(1);S.add(p.st)}P.buttons[i].pressed=false;for(let k=0;k<4;k++){run(1);S.add(p.st)}};p.st="move";'+js+'}')
    ok('左スティックで動く',st('const a=p.pos.clone();P.axes=[1,0,0,0];run(30);P.axes=[0,0,0,0];return a.distanceTo(p.pos)>2'))
    ok('□で攻撃',st('run(40);tap(2);return S.has("atk")')); ok('○で回避',st('run(60);tap(1);return S.has("dodge")')); ok('R1でガード',st('run(60);tap(5);return S.has("guard")')); ok('×でジャンプ',st('run(60);tap(0);return p.pos.y>.3||p.air')); ok('L2で技',st('run(80);p.cdA=0;tap(6);return S.has("sp")||S.has("skA")'))
    g.evaluate('()=>{__t.draw()}'); g.wait_for_timeout(100); ok('画面のキー表示がボタンに '+g.inner_text('#c_skA kbd'),g.inner_text('#c_skA kbd')=='L2')
    ok('Optionsで一時停止',st('run(60);tap(9,1);return t.s.mode==="pause"')); g.evaluate('__t.mode="fight"')
    # 倒す
    g.evaluate('''()=>{const t=__t;document.querySelectorAll('.scr').forEach(e=>e.hidden=true);document.getElementById('hud').hidden=true;t.p.st='move';t.b.pos.set(0,0,-2);t.p.pos.set(0,0,7);t.b.hp=1;window.__cv=(c)=>{c.position.set(6,3.4,9);c.fov=46;c.updateProjectionMatrix();c.lookAt(0,1.8,-2);return true};for(let k=0;k<400&&t.s.mode==="fight";k++){t.p.pos.set(0,0,t.b.pos.z+t.b.radius+1.6);t.b.gen=null;t.b.wait=9;t.press('atk');t.step(1/60)}}'''); ok('倒せた',g.evaluate('__t.s.mode')=='win')
    ys=[]
    for i in range(6): ys.append(g.evaluate('''()=>{const t=__t;for(let k=0;k<29;k++)t.step(1/60);t.draw();return [t.b.g.position.y.toFixed(2),t.b.g.scale.x.toFixed(2)].join('/')}''')); shot()
    ok('地面についたまま小さくなる(高さ/大きさ) '+' '.join(ys),all(float(y.split('/')[0])<.01 for y in ys[1:]))
print('\n'.join(R))
c=Image.new('RGB',(4400,1920)); 
for i,f in enumerate(F[:12]): c.paste(f,(1100*(i%4),640*(i//4)))
c.resize((2200,960)).save('/tmp/ui.png')
