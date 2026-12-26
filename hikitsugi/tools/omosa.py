# 重さを数える: python3 omosa.py PORT [boss…]
from playwright.sync_api import sync_playwright as P
import sys,json
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i in (map(int,sys.argv[2:]) if len(sys.argv)>2 else range(10)):
        g=b.new_page(viewport=dict(width=480,height=270)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.add_init_script("""localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}));
        const C=window.__gl={d:0,t:0,passes:{},fb:0,tex:0,ub:0};const G=WebGL2RenderingContext.prototype;
        for(const n of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const o=G[n];G[n]=function(...a){C.d++;const c=n.includes('Elements')?a[1]:a[2],k=n.includes('Instanced')?a.at(-1):1;C.t+=c*k/3;const v=C.vp||'';const q=C.passes[v]||(C.passes[v]=[0,0]);q[0]++;q[1]+=c*k/3;return o.apply(this,a)}}
        const bf=G.bindFramebuffer;G.bindFramebuffer=function(...a){C.fb++;C.n=(C.n||new Map());if(a[1]&&!C.n.has(a[1]))C.n.set(a[1],C.n.size+1);C.f=a[1]?C.n.get(a[1]):0;C.vp=C.f+':'+(C.sz||'');return bf.apply(this,a)};
        const vp=G.viewport;G.viewport=function(...a){C.sz=a[2]+'x'+a[3];C.vp=(C.f||0)+':'+C.sz;return vp.apply(this,a)};
        const ts=G.texSubImage2D;G.texSubImage2D=function(...a){C.tex++;return ts.apply(this,a)}""")
        g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        r=g.evaluate('''async(i)=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);t.draw();
        const C=__gl,z=()=>{C.d=C.t=C.fb=C.tex=0;C.passes={}};let a=performance.now();for(let k=0;k<120;k++)t.step(1/60);const cpu=(performance.now()-a)/120;z();t.draw();
        const m={};for(const[n,k]of[['boss',t.b.k],['hero',t.p.rig.k]]){let tri=0,me=0,bones=0;const S=new Set();k.root.traverse(o=>{if(o.isMesh&&o.visible){me++;const q=o.geometry;tri+=(q.index?q.index.count:q.attributes.position.count)/3;if(o.skeleton)S.add(o.skeleton)}});for(const s of S)bones+=s.bones.length;m[n]={me,tri:Math.round(tri),skel:S.size,bones}}
        return{boss:t.b.def.name,step_ms:+cpu.toFixed(2),draws:C.d,tris:Math.round(C.t),tex:C.tex,m,passes:Object.fromEntries(Object.entries(C.passes).map(([k,v])=>[k,[v[0],Math.round(v[1])]]))}}''',i)
        print(json.dumps(r,ensure_ascii=False)); g.close()
