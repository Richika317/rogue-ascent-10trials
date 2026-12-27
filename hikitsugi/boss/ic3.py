import base64,io,sys,time
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
K=sys.argv[1:] or ['slash','shield','impact','ice','bolt','flame','lamp','fr_s','fr_g']
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-gpu-watchdog']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:900])); g.goto('file:///home/claude/icon/ic3.html')
    for k in K:
        t=time.time()
        try: u=g.evaluate('([k,o])=>{try{return make(k,o)}catch(e){return "ERR"+e}}',[k,320 if k[:2]!='fr' else 384])
        except Exception as e: print(k,'EXC',str(e)[:300]); continue
        if u[:3]=='ERR': print(k,u[:900]); continue
        d=base64.b64decode(u.split(',')[1]); open(f'/home/claude/game/img/sk_{k}.webp','wb').write(d); print(k,len(d),round(time.time()-t,1),flush=True)
W=Image.new('RGB',(1800,1100),'#3a4a66')
for i,k in enumerate(['slash','shield','impact','lamp','ice','bolt','flame','fr_s','fr_g']):
    try: im=Image.open(f'/home/claude/game/img/sk_{k}.webp').convert('RGBA')
    except Exception: continue
    x,y=(i%5)*360,(i//5)*440
    im=im.resize((320,320),1) if k[:2]!='fr' else im
    if k[:2]=='fr': W.paste(im.resize((350,350),1),(x,y),im.resize((350,350),1)); continue
    m=Image.new('L',(1280,1280),0); ImageDraw.Draw(m).ellipse((8,8,1272,1272),fill=255); W.paste(im,(x+10,y+10),m.resize((320,320),1)); W.paste(im.resize((80,80),1),(x+130,y+345),m.resize((80,80),1))
W.save('/tmp/w/icon.png')
