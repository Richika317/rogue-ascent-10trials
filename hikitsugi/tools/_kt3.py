import io,numpy as np
from playwright.sync_api import sync_playwright as P
from PIL import Image
from scipy import ndimage as nd
s=open('_kt.py').read();a=s.index("    g=b.new_page");e=s.index("    for n,h in H.items()")
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    exec('\n'.join(l[4:] for l in s[a:e].split('\n')))
    g.evaluate('()=>{let r=__t.p.rig.k.root;while(r.parent)r=r.parent;window.SC=r;window.KK=()=>false}')
    def cnt():
        c=0;A=[];g.evaluate("()=>SET()");g.evaluate("()=>{__t.p.ctr=1.2;__t.press('atk')}")
        for r in range(2):
            g.evaluate("()=>SET()");g.evaluate("()=>{__t.p.ctr=1.2;__t.press('atk')}");A=[]
            for f in range(45): g.evaluate("()=>{G();const L=[];SC.traverse(o=>{if(o.isMesh&&o.visible&&KK(o)){o.visible=false;L.push(o)}});__t.draw();for(const o of L)o.visible=true}");A.append(np.array(Image.open(io.BytesIO(g.screenshot())).convert('RGB')).astype(int))
            for i in range(1,44):
                k=(A[i].max(2)<=2)&(A[i-1].max(2)>25)&(A[i+1].max(2)>25);l,m=nd.label(k,np.ones((3,3)));c+=int((np.atleast_1d(nd.sum(k,l,range(1,m+1)))>=4).sum()) if m else 0
        return c
    print('直した後',cnt(),cnt(),cnt(),flush=True)
    b.close()
