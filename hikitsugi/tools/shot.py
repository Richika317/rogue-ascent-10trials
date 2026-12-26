import sys,asyncio
from playwright.sync_api import sync_playwright
url,out,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':w,'height':h}); g.on('console',lambda m:print(m.text[:6000])); g.on('pageerror',lambda e:print('ERR',e))
    g.goto(url); g.wait_for_function("document.title=='ready'",timeout=200000); g.screenshot(path=out)
