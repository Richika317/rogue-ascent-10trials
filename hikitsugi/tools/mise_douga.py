# 店の動画(音つき): python3 mise_douga.py 出力.mp4 [大きさ] [キャラ] [だんどり]   時計を止めて 1コマずつ撮るので 本物の速さで なめらか
# だんどり: 秒:する事;…  する事= c0 a1 e h u b(窓を開く) ok no k(鍛える) q:名前 out
import sys,os,json,shutil,subprocess
from playwright.sync_api import sync_playwright as P
a=sys.argv+['']*5;O=a[1];W,H=(int(v) for v in (a[2] or '1280x720').split('x'));CH=a[3] or 'astral';DN=a[4] or '3:c2;4.4:ok;8:a1;9.2:ok;12.5:e;13.8:k;16:no;17:out';SEC=float(DN.split(';')[-1].split(':')[0])+2.2;FPS=30;D='/tmp/yy/mdg_'+os.path.basename(O);shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
Q={float(q.split(':',1)[0]):q.split(':',1)[1] for q in DN.split(';')}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=W,height=H));g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("globalThis.SOTO0=1;let q=%s;Math.random=()=>(q=(q*16807)%%2147483647)/2147483647;localStorage.setItem('tounotou1',JSON.stringify({floor:3,top:3,best:[],cards:[100,107,109],lv:{rai:1},gold:1480,acc:['hp1','ring1'],eq:{n:'hp1',r:null},diff:1,char:'%s',vs:0,vb:0,tut:1}))"%(os.environ.get('TANE','77'),CH))
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#soft{display:none!important}')
    g.evaluate("async()=>{const t=__t;await t.openShop(t.save.floor);t.hold(true);await new Promise(r=>setTimeout(r,900));window.LOG=[];window.NOW=0;window.__sl=(n,v,rate)=>{LOG.push([NOW,n,{v,rate}])}}")
    # 時計を自分で進める
    g.evaluate("""()=>{const tm=[];let id=1e6,now=0;window.setTimeout=(f,d=0)=>{tm.push({i:++id,t:now+d,f});return id};window.clearTimeout=i=>{const k=tm.findIndex(x=>x.i===i);k>=0&&tm.splice(k,1)};const A=new Map();
      window.KOMA=dt=>{now+=dt*1000;NOW=now/1000;for(const x of tm.filter(x=>x.t<=now).sort((a,b)=>a.t-b.t)){tm.splice(tm.indexOf(x),1);x.f()}__t.shopStep(dt);if(__t.shop.on)__t.shop.tick(dt);for(const a of document.getAnimations()){if(!A.has(a)){a.pause();a.currentTime=0;A.set(a,0)}else{const e=a.effect.getComputedTiming().endTime,v=A.get(a)+dt*1000;A.set(a,v);if(v>=e)a.finish();else a.currentTime=v}}__t.rd()};
      const t=__t;t.shop.open(t.save.floor,()=>{},'40層の戦いへ');for(const n of document.getAnimations()){n.cancel()}}""")
    g.evaluate("()=>{const e=document.getElementById('sh_body');document.querySelectorAll('.it,.ac').forEach(x=>{x.style.animation='none';void x.offsetWidth;x.style.animation=''});const q=document.querySelector('.sh_pan');q.style.animation='none';void q.offsetWidth;q.style.animation=''}")
    dn=set()
    for i in range(int(SEC*FPS)):
        t=i/FPS
        for k,d in Q.items():
            if k<=t and k not in dn:
                dn.add(k);g.evaluate("""d=>{const $=s=>document.querySelector(s);const e=d==='see'?$('#sh_see'):d==='out'?$('#sh_out'):d==='ok'||d==='no'||d==='k'?$('#sh_dlg [data-do='+d+']'):d.startsWith('q:')?$('#sh_dlg [data-q='+d.slice(2)+']'):$(`#sh_body [data-t="${d[0]}"]${d[1]?`[data-i="${d[1]}"]`:''}`);e?e.click():console.log('なし',d)}""",d)
        g.evaluate("KOMA(1/30)");g.screenshot(path=f'{D}/{i:04d}.jpg',type='jpeg',quality=92,timeout=120000)
    L=g.evaluate("LOG");b.close()
M=json.load(open('/home/claude/game/audio/manifest.json')) if os.path.exists('/home/claude/game/audio/manifest.json') else {}
json.dump(L,open(D+'/oto.json','w'));print('音',[(round(x[0],2),x[1]) for x in L])
A='/home/claude/game/audio/';inp=['-framerate','30','-i',D+'/%04d.jpg','-i',A+'bgm_shop.mp3'];fl=['[1:a]volume=0.35[a0]'];n=1
def fn(x):
    for c in (f'{x}.mp3',f'se_{x}.mp3',f'{x}1.mp3',f'{x}_1.mp3'):
        if os.path.exists(A+c): return A+c
for t,x,o in L:
    f=fn(x)
    if not f: print('音のファイルが 見つからない',x);continue
    n+=1;inp+=['-i',f];r=o.get('rate',1) or 1;fl.append(f"[{n}:a]asetrate={int(44100*r)},aresample=44100,volume={.8*(o.get('v',1) or 1)},adelay={int(t*1000)}:all=1[a{n-1}]")
fl.append(''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0:duration=first,atrim=0:{SEC},afade=t=out:st={SEC-.8}:d=0.8[o]')
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',';'.join(fl),'-map','0:v','-map','[o]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',str(SEC),O],check=True);print(O,os.path.getsize(O)//1024,'KB')
