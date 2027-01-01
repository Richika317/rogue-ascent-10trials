# 公開版(8140)と作業版(8123)に 同じ操作をさせて 左右に並べる。python3 mae_ato.py 出力.mp4 "名前/角度(度 or g=ゲームのカメラ)/始め-終わり/遅さ;.." [絵だけ=コマ,..]
import sys,io,re,subprocess
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
O,L=sys.argv[1:3];PIC=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None;S=600;H=520
FO=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
NEAR="window.BZ=p.pos.z-(t.b.radius+1.5)*1;"
W={'1段目':('',{0:"press('atk')"}),'1段目を当てる':('near',{0:"press('atk')"}),'連続攻撃':("",{0:"press('atk')",14:"press('atk')",40:"press('atk')",62:"press('atk')"}),
 '空中ジャンプ':("",{0:"press('jump')",16:"press('jump')"}),
 '反撃':("near",{0:"p.ctr=1.2;press('atk')"}),'スキルB':("near",{0:"press('skB')"}),'大技':("near",{0:"p.gauge=100;p.formT=0;press('form')"}),
 '連続攻撃を当てる':("near",{0:"press('atk')",14:"press('atk')",40:"press('atk')",62:"press('atk')"})}
SET='''async([ca,near,fl])=>{const t=__t;t.hold(true);await t.begin(fl);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647};const p=t.p,T=await import('three');
window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,near?0:60);p.inv=9;p.hp=Math.max(30,p.hp);p.mp=100;t.step(1/60);if(ca==='g')t.cam(1)};
for(let i=0;i<30;i++)G();p.pos.set(0,0,near?t.b.radius+1.5:-16);p.v.set(0,0,0);p.yaw=near?Math.PI:0;for(let i=0;i<60;i++)G();t.cam(90);let SC=p.rig.k.root;while(SC.parent)SC=SC.parent;const KP=new Set(SC.children);window.KESU=()=>{for(const o of SC.children)if(!KP.has(o)||o.isPoints)o.visible=false};
window.D=()=>{if(ca==='g'){t.rd();return}const a=(+ca)*Math.PI/180,c=t.cm,o=p.pos;c.fov=34;c.updateProjectionMatrix();c.position.set(o.x+Math.sin(p.yaw+a)*4.6,1.5,o.z+Math.cos(p.yaw+a)*4.6);c.lookAt(o.x,.95,o.z);c.updateMatrixWorld(true);t.rd()}}'''
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    ff=None if PIC else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{S*2+4}x{H}','-r','30','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p',O],stdin=subprocess.PIPE);ROW=[]
    for q in L.split(';'):
        n,ca,rg,sl=q.split('/')[:4];a0,a1=map(int,rg.split('-'));nr,ev=W[n];FR=PIC or range(a0,a1,1 if int(sl)>1 else 2);C=[]
        for port in (8140,8123):
            g=b.new_page(viewport=dict(width=S,height=H));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
            g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,q:1,tut:1}))")
            g.goto(f'http://localhost:{port}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt,#tips{display:none!important}');g.evaluate(SET,[ca,bool(nr),2 if nr else 0]);R=[]
            if not nr and n!="空中ジャンプ": g.evaluate("()=>{let r=__t.p.rig.k.root;while(r.parent)r=r.parent;for(const o of r.children)if(o.isPoints||o.geometry?.attributes?.iP||o.geometry?.attributes?.w)o.material.visible=false}")
            for t in range(max(FR)+1):
                if t in ev: g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+ev[t]+"}")
                g.evaluate("()=>G()")
                if t in FR: g.evaluate("k=>{if(k)KESU();D()}",not nr and n!="空中ジャンプ");R.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))).convert('RGB'))
            C.append(R);g.close()
        for x,y in zip(*C):
            o=Image.new('RGB',(S*2+4,H),'white')
            for k,(im,l) in enumerate(((x,'今の公開版'),(y,'今回(作業版)'))): o.paste(im,(k*(S+4),0));ImageDraw.Draw(o).text((k*(S+4)+10,8),l+'　'+n+('　ゆっくり' if int(sl)>1 else ''),font=FO,fill='#fff',stroke_width=3,stroke_fill='#000')
            if PIC: ROW.append(o)
            else:
                for _ in range(max(1,int(sl)-1)): ff.stdin.write(o.tobytes())
        print(q,len(C[0]),flush=True)
    b.close()
if PIC:
    o=Image.new('RGB',(ROW[0].width,H*len(ROW)));[o.paste(x,(0,i*H)) for i,x in enumerate(ROW)];o.resize((o.width*2//3,o.height*2//3)).save(O)
else: ff.stdin.close();ff.wait()
