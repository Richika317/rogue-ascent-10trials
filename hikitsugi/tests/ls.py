from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport=dict(width=1560,height=1330)); bad=[]; g.on('response',lambda q:bad.append(q.url) if q.status==404 else 0)
    g.goto('http://localhost:8123/index.html'); g.wait_for_timeout(1500)
    g.evaluate('''async()=>{const {FUDA,cardHTML}=await import('./js/fuda.js');document.body.innerHTML='<div style="position:fixed;inset:0;overflow:auto;background:#141a44;display:flex;flex-wrap:wrap;gap:22px;justify-content:center;align-content:center;z-index:999">'+FUDA.map(f=>`<div><button class="fuda" style="width:225px;display:block">${cardHTML(f)}</button></div>`).join('')+'</div>'}'''); g.wait_for_timeout(1500); g.screenshot(path='/home/claude/film/fuda_list.png'); print(bad)
