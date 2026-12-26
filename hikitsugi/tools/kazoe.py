# 全ボスの1分あたりの攻撃の数: kazoe.py PORT [ボス番号...]  → 形態ごとに [本体の技, 同時の魔法, 予告の数]
import sys
from playwright.sync_api import sync_playwright as P
J=open('/home/claude/kaisu.py').read().split("'''")[1].replace("return {本体の技:n,同時の魔法:m,合計:n+m,予告の円の数:te}","return [n,m,te]").replace("60*60;k++","60*90;k++").replace("return [n,m,te]","return [n,m,te].map(v=>Math.round(v/1.5))")
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i in map(int,sys.argv[2:] or range(10)):
        o=[]
        for fm in (0,1):
            g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',i,str(e)[:300],flush=True)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
            hf=g.evaluate("async i=>{const t=__t;t.hold(true);await t.begin(i);return t.b.forms.length}",i)
            if fm and not hf: g.close(); continue
            g.close(); g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',i,str(e)[:300],flush=True)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
            o.append(g.evaluate(J,[i,fm])); g.close()
        print(i,o,flush=True)
