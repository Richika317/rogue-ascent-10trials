import json,math,sys
from playwright.sync_api import sync_playwright as P
nz=lambda v:[x/math.sqrt(sum(a*a for a in v)) for x in v]
BASE=dict(hips=[27,0,0],chest=[8,0,0],up=[11,0,0],head=[-32,0,0],legR=[-10,0,2],legL=[-10,0,-2],shinR=[20,0,0],shinL=[20,0,0],R=-27)
W=[5e-6,1e-5,1e-5,3e-6,8e-6,8e-6,4e-6,5e-6,5e-6]; GAP=.36; out={}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8123/ik.html'); g.wait_for_function('window.rdy',timeout=60000)
    x=[-10,0,-20,-80,0,0,0,0,0]; xl=[-30,0,0,-90,0,0,0,0,0]
    for s in (0,0,1,0,-1,0):
        d=nz([.93,.20+.10*s,.10-.16*s]); c=[.02+.04*s,.86,.46]; pos=[a-q*GAP/2 for a,q in zip(c,d)]
        r=g.evaluate('([c,q])=>go(c,q)',['elfin',dict(p={**BASE,'G':-.1},S='R',pos=pos,dir=d,x0=x,w=W)]); xr=sum(r['x'],[]); pose={**BASE,'G':-.1}; pose['armR'],pose['foreR'],pose['handR']=r['x']
        q=[a+q_*GAP for a,q_ in zip(r['pos'],r['dir'])]; l=g.evaluate('([c,q])=>go(c,q)',['elfin',dict(p=pose,S='L',pos=q,dir=r['dir'],x0=xl,w=W)]); xl0=sum(l['x'],[])
        print(s,round(r['e'],3),round(l['e'],3),r['pos'],[round(v,2) for v in pos],r['dir'],r['x'],l['pos'],[round(v,2) for v in q],l['x'])
        x,xl=xr,xl0; out[str(s)]=dict(R=r['x'],L=l['x'])
json.dump(out,open('staffrun.json','w'))
