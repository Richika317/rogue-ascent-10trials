from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for r,(w,h) in enumerate([(1280,720),(740,360)]):
        g=b.new_page(viewport=dict(width=w,height=h)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.on('response',lambda q:print('404',q.url) if q.status==404 else 0); g.add_init_script("if(!localStorage.tounotou1)localStorage.setItem('tounotou1',JSON.stringify({floor:3,best:[],cards:[],diff:1,char:'elfin',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(3);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);Object.assign(t.s.cnt,{jg:14,jd:9,dm:62,hit:7,brk:3,max:58,fate:1});for(let k=0;k<60;k++)t.step(1/60);t.win();for(let k=0;k<400&&document.getElementById('res').hidden;k++)t.step(1/60);t.draw()}''')
        g.wait_for_timeout(300); 
        if g.evaluate("document.getElementById('res').hidden"): g.evaluate("__t.res(true)")
        g.wait_for_timeout(1200); g.screenshot(path=f'/tmp/w/r{r}a.png'); g.click('#r_next'); g.wait_for_timeout(1200); g.screenshot(path=f'/tmp/w/r{r}b.png'); print(g.evaluate("[...document.querySelectorAll('.fuda b')].map(e=>e.textContent).join()"))
        g.evaluate("document.querySelectorAll('.fuda')[1].click()"); g.wait_for_function('__t.s.mode==="intro"||__t.s.mode==="fight"',timeout=90000); print(g.evaluate("JSON.stringify([__t.save.cards,__t.save.rank,Object.keys(__t.stk())])"))
        g.evaluate('''()=>{const t=__t;t.save.cards.push(100,103,107,104,108,109,111,112);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);t.press('pause')}'''); g.keyboard.press('Escape'); g.wait_for_timeout(500); g.screenshot(path=f'/tmp/w/r{r}c.png'); g.reload(); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.click('#t_sel'); g.wait_for_timeout(500); g.screenshot(path=f'/tmp/w/r{r}d.png'); g.close()
from PIL import Image
W=Image.new('RGB',(2560,1440+720))
for i,c in enumerate('abcd'): W.paste(Image.open(f'/tmp/w/r0{c}.png'),(i%2*1280,i//2*720))
for i,c in enumerate('abcd'): W.paste(Image.open(f'/tmp/w/r1{c}.png').resize((640,311)),(i*640,1440))
W.save('/tmp/w/rs.png')
