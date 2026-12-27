# エフェクト見本帳: python3 fxsheet.py OUT 名前,名前|all [階]   1段=1つのエフェクト, 横=時間
import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
W,H=640,400
E={
'ice':("F.spikes(v(0,0,1),{n:10,r:2.6,h:3.4,ice:1,life:1.1})",[6,20,60,72]),
'bolt':("F.bolt({x:0,z:1},{c:'#ffe96a'})",[4,6,10,16]),
'beam':("F.line(v(-9,1.2,0),v(9,1.2,2),{c:'#ff3348',w:.9,life:.6})",[3,8,16,28]),
'beam2':("F.line(v(-1,1.6,-6),v(-6,1.2,10),{c:'#a02cff',w:.7,life:.6});F.line(v(1,1.6,-6),v(6,1.2,10),{c:'#ffe6a8',w:.7,life:.6})",[3,8,16,28]),
'thin':("for(let i=0;i<5;i++)F.line(v(-6+i*3,7,-4),v(-5+i*2.5,0,3),{c:['#ff3348','#ffe6a8','#8fdcff','#a02cff','#ff8a3a'][i],w:.16,life:.4})",[3,8,14,20]),
'sword':("F.fallsword(v(-3.4,0,1),{c:'#ff3348',T:.3,s:2,h0:18,k0:'#3a1a28'});F.fallsword(v(3.2,0,1),{c:'#ffd890',T:.3,s:2,h0:18,k0:'#efe6d8'})",[12,20,40,72]),
'swordz':("F.fallsword(v(-1.6,0,8),{c:'#ff3348',T:.3,s:1.2,h0:12,k0:'#3a1a28'});F.fallsword(v(1.6,0,8),{c:'#ffd890',T:.3,s:1.2,h0:12,k0:'#efe6d8'})",[8,20,34,62]),
'pillar':("F.pillar({x:-5,z:1},{r:1.6,h:12,c:'#ff8a3a',life:.7});F.pillar({x:0,z:1},{r:1.6,h:12,c:'#a02cff',life:.7});F.pillar({x:5,z:1},{r:1.6,h:12,c:'#ffe6a8',life:.7})",[4,10,20,32]),
'slash':("F.slash(v(-4.5,2,1),0,{r:3,c:'#ff3348',life:.3,pitch:.7});F.slash(v(0,2,1),0,{r:3,c:'#8fdcff',life:.3,tilt:.9,pitch:.8});F.slash(v(4.5,2,1),0,{r:3,c:'#ffe2a0',life:.3,tilt:-1.3,pitch:.6})",[4,8,11,15]),
'ring':("F.ring(v(0,0,0),{r:7,c:'#ff3348',life:.6,w:.3})",[4,10,18,28]),
'burst':("F.burst(24,v(-4,1.5,1),{c:'#ff8a3a',v:9,up:4,life:.7,size:.5});F.burst(24,v(0,1.5,1),{c:'#ff3348',v:9,up:4,life:.7,size:.5});F.burst(24,v(4,1.5,1),{c:'#fff2c0',v:3,up:1,g:0,life:.7,size:.5});F.flash(v(0,1.5,1),{r:2.4,c:'#ff3348'})",[2,6,14,26]),
'nova':("F.nova({x:0,z:0},{r:9,c:'#ff7a2a'})",[4,12,26,48]),
'nova2':("F.nova({x:0,z:0},{r:9,c:'#a02cff'})",[4,12,26,48]),
'crescent':("F.crescent(v(-7,0,0),1.57,{c:'#ff2a48',spd:22,len:16,s:1.6})",[6,14,24,34]),
'orb':("F.giant('orb',v(0,0,0),{r:3,c:'#a02cff',T:.7,D:.3,h0:8})",[14,38,56,62]),
'rock':("F.giant('rock',v(0,0,0),{r:3,c:'#ff7a2a',T:.7,D:.3,h0:8})",[14,38,56,66]),
'seal':("F.seal({x:0,z:0},{r:9,c:'#ff3348',life:1.6})",[10,30,60,84]),
'spikes':("F.spikes(v(0,0,1),{n:9,r:2.6,h:3.2,c:'#ff8a3a'})",[4,14,36,54]),
'crackle':("F.crackle(v(-4,0,1),{r:3,life:1.4,g:'#ff3348'});F.crackle(v(4,0,1),{r:3,life:1.4,g:'#ffb050'})",[6,20,50,76]),
'halo':("F.halo({x:0,z:0},{y:6,r:4,life:2})",[10,40,80,110]),
'quill':("for(let i=0;i<4;i++)F.quill(v(-6+i*4,5,-3),v(-3+i*2,.2,6),{d:.2,s:2.2,c:i%2?'#ffe6a8':'#ff3a50'})",[8,16,20,28]),
'flame':("F.flame(()=>[v(-7,3,0),v(5,.6,2)],{r:2.6,life:1.4})",[10,30,60,78]),
'fire':("[['#ff7a2a',-4],['#a050ff',0],['#ffd060',4]].forEach(([c,x])=>{const m=F.fireball(c);m.scale.setScalar(1.3);m.position.set(x,2,1);m.frustumCulled=false;F.add(m,1.2,k=>{m.material.uniforms.t.value=k*1.2})})",[6,20,40,60]),
}
E.update({
'balls':("[['#a050ff',-6,2],['#ff2a40',-2,1.57],['#ffd890',2,1.57],['#4cc8ff',6,1.2]].forEach(([c,x,a])=>{const m=F.orbM(c,a);m.scale.setScalar(.8);m.position.set(x,1.6,4);F.add(m,1.5)});F.orbHit(v(0,1.4,6),{c:'#a050ff',s:.6})",[3,10,18,40]),
'walls':("const m=F.wallM('#4cc8ff',.95);m.scale.setScalar(6);m.position.y=0;F.add(m,2,k=>m.scale.setScalar(3+k*6));const G=F.torM('#c8b8ff');G.scale.set(2,5.4,2);G.position.set(0,0,0);F.add(G,2,k=>G.children.forEach(q=>q.material.uniforms.t.value=k*2))",[10,30,50,80]),
'wide':("F.pillar({x:-4,z:0},{r:3.4,h:9,c:'#ff3348',life:.6});F.pillar({x:5,z:0},{r:3,h:7,c:'#a02cff',life:.6})",[4,10,18,28]),
'warp':("F.warp({x:-4,z:0},{x:4,z:1},{c:'#a050ff',h:4,r:1.4})",[3,9,16,30]),
'warpr':("F.warp({x:-4,z:0},{x:4,z:1},{c:'#ff3348',h:4,r:1.4})",[3,9,16,30]),
'feather':("F.feathers(v(0,2,3),{n:16,s:1.3,v:5})",[6,16,30,60]),
'axe':("F.axe(v(-12,0,0),{yaw:1.57,len:26,T:.1,D:.8,s:2})",[12,24,34,48]),
'hand':("F.hand(v(0,0,0),{T:.6,D:.3,s:2.4,h0:6})",[20,36,52,64]),
'icicle':("F.icicle(v(0,0,2),{s:1})",[10,20,40,60]),
'snow':("F.snow(v(-6,2,0),1.57,{})",[6,14,24,34]),
'fspell':("F.spell(0,v(-7,1.5,4),v(4,1.6,2),{T:.4,s:1.4})",[8,18,28,36]),
'wind':("F.spell(3,v(-7,1.5,4),v(2,1.6,2),{T:.4,s:1})",[8,24,44,70]),
})
o,names=sys.argv[1:3]; fl=sys.argv[3] if len(sys.argv)>3 else '7'
N=list(E) if names=='all' else names.split(',')
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:print(m.text[:900]) if ('rror' in m.text or 'WebGL' in m.text and 'INVALID' in m.text) and 'google' not in m.text and 'ERR_' not in m.text else 0)
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pause{display:none!important}')
    g.evaluate('''async(f)=>{const t=__t;t.hold(true);await t.begin(+f);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.__cv=(cam)=>{cam.position.set(0,5.2,15.5);cam.fov=42;cam.updateProjectionMatrix();cam.lookAt(0,2.4,0);return true};t.b.wait=99;t.b.gen=null;t.b.pos.set(0,-60,-60);t.p.pos.set(0,-50,40);t.step(1/60);let q=t.b.A.fx;while(!Object.hasOwn(q,'items')||!Object.hasOwn(q,'clk'))q=Object.getPrototypeOf(q);window.F=q;window.v=t.b.A.v;F.clear();t.b.gen=null;for(let k=0;k<2;k++)t.cam(1);t.b.g&&(t.b.g.visible=false)}''',fl)
    C=Image.new('RGB',(W*4,H*len(N))); D=ImageDraw.Draw(C)
    for r,n in enumerate(N):
        js,T=E[n]; g.evaluate('(c)=>{F.clear();const F_=F;eval(c)}',js); t=0
        for i,f in enumerate(T): g.evaluate('n=>{for(let i=0;i<n;i++)F.update(1/60);__t.draw()}',f-t); t=f; C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(i*W,r*H))
        D.text((8,r*H+6),n,fill='yellow')
    C.save(o)
