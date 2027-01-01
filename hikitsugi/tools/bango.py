# 1段目の いろいろな版を 番号つきで 2x2に並べる。python3 bango.py 出力.mp4
import io,re,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
S=560;H=440;O=sys.argv[1];FO=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',26)
src=open('/home/claude/mae_ato.py').read();i=src.index("SET='''");SET=src[i+7:src.index("'''",i+8)]
V=[('① 今の公開版',8140,None),('② 今日の1回目',8123,'2'),('③ 今日の2回目(剣がおくれる)',8123,'3'),('④ 今日の3回目(手首を固定)',8123,'4')]
ev={0:'atk'}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);C=[]
    for n,port,d in V:
        R=[]
        for ca in ('50','-90'):
            g=b.new_page(viewport=dict(width=S,height=H));g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
            if d:
                for f in('motion','rig'): g.route(re.compile(rf'/js/{f}\.js'),lambda r,f=f,d=d:r.fulfill(body=open(f'/tmp/yy/ban/{d}/{f}.js').read(),content_type='text/javascript'))
            g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,q:1,tut:1}))");g.goto(f'http://localhost:{port}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt,#tips{display:none!important}');g.evaluate(SET,[ca,False,0])
            g.evaluate("()=>{let r=__t.p.rig.k.root;while(r.parent)r=r.parent;for(const o of r.children)if(o.isPoints||o.geometry?.attributes?.iP||o.geometry?.attributes?.w)o.material.visible=false}");L=[]
            for t in range(26):
                if t==0: g.evaluate("()=>__t.press('atk')")
                g.evaluate("()=>{G();KESU();D()}");L.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))).convert('RGB'))
            R.append(L);g.close()
        C.append(R);print(n,flush=True)
    b.close()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{S*2+4}x{H*2+4}','-r','30','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p',O],stdin=subprocess.PIPE);ST=[]
for a,rep in((0,1),(0,1),(0,5),(1,1),(1,5)):
    for t in range(0,26,1 if rep>1 else 2):
        o=Image.new('RGB',(S*2+4,H*2+4),'white')
        for k in range(4):
            x,y=(k%2)*(S+4),(k//2)*(H+4);o.paste(C[k][a][t],(x,y));ImageDraw.Draw(o).text((x+10,y+6),V[k][0],font=FO,fill='#fff',stroke_width=3,stroke_fill='#000')
        for _ in range(rep): ff.stdin.write(o.tobytes())
        if rep>1 and a==0 and t in(5,8,10,16): ST.append(o)
    for _ in range(12): ff.stdin.write(o.tobytes())
ff.stdin.close();ff.wait()
o=Image.new('RGB',(S*2+4,(H*2+4)*4));[o.paste(x,(0,i*(H*2+4))) for i,x in enumerate(ST)];o.resize((o.width//2,o.height//2)).save('/tmp/yy/bango.jpg')
