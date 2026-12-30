import io,numpy as np,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
from scipy import ndimage as nd
H={'なし':'0','輪かく全部':'(m)=>m.material.side===1','マント':'(m,i)=>m.material.side===2','剣とふさ':'(m)=>m.name=="tassel"||m.name=="astral_sword"','主人公全部':'()=>true'}
w=sys.argv[1];
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=960,height=540));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8130/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#banner,#pop,#hud{display:none!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(2);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,b=t.b;const G=()=>{b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.hp=99999;t.step(1/60)};window.G=G;
     window.SET=()=>{b.pos.set(0,0,0);p.pos.set(4,0,-5);p.v.set(0,0,0);p.yaw=Math.atan2(-p.pos.x,-p.pos.z);for(let i=0;i<150;i++)G()};window.HIDE=f=>{let i=0;p.rig.k.root.traverse(m=>{if(m.isMesh){m.frustumCulled=false;m.layers.set(f&&f(m,i++)?5:0)}})}}''')
    for n,h in H.items():
        if len(sys.argv)>2 and n not in sys.argv[2:]: continue
        g.evaluate(f"()=>HIDE({h if h!='0' else 'null'})");c=0;sp=[]
        for r in range(4):
            g.evaluate("()=>SET()");A=[]
            g.evaluate("()=>{__t.p.ctr=1.2;__t.press('atk')}" if w=='ct' else "()=>__t.press('atk')")
            for f in range(50):
                if w=='re' and f in(14,40): g.evaluate("()=>__t.press('atk')")
                g.evaluate("()=>{G();__t.draw()}");A.append(np.array(Image.open(io.BytesIO(g.screenshot())).convert('RGB')).astype(int))
            for i in range(1,49):
                k=(A[i].max(2)<=2)&(A[i-1].max(2)>25)&(A[i+1].max(2)>25);l,m=nd.label(k,np.ones((3,3)))
                for j,s in enumerate(nd.sum(k,l,range(1,m+1))):
                    if s>=5: c+=1;sp.append((i,int(s),tuple(int(v) for v in nd.center_of_mass(k,l,j+1))))
        print(n,'黒い点',c,'/200コマ',sp[:8],flush=True)
    b.close()
