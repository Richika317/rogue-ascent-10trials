# 足のすべりとカクつきが小さい数字をさがす: python3 ashi_sagasu.py キャラ 方式(1/2) 回数
import sys,json,math,random,numpy as np
from playwright.sync_api import sync_playwright as P
CH,M,NT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 1)
JI=1 if CH=='elfin' else 0
src=open('/home/claude/ugoki_check.py').read(); JS=src[src.index("JS='''")+6:src.index("'''\nwith P()")]
def ang(a): return np.degrees(2*np.arccos(np.abs((a[1:]*a[:-1]).sum(1)).clip(0,1)))
def ev(F):
    r=0;j=0;sl=[];st=[]
    for S in'RL':
        for n in('leg','shin','foot'):
            w=ang(np.array([x['L'][n+S] for x in F])); j=max(j,np.abs(np.diff(w)).max())
        a=np.array([x['W']['foot'+S] for x in F]); on=a[:,1]<.15; d=np.linalg.norm(np.diff(a[:,[0,2]],axis=0),axis=1); m=on[1:]&on[:-1]; c=0;R=[]
        for i in range(len(d)):
            if m[i]: c+=d[i]
            elif c: R.append(c);c=0
        sl.append(np.mean(R) if R else 0); st.append(on.mean())
    return float(max(sl)*100),float(j),float(np.mean(st)*100)
with P() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script('globalThis.ASHI=%d'%M); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.evaluate(JS); g.keyboard.down('KeyW'); g.evaluate('()=>{__t.p.pos.set(0,0,-18);for(let i=0;i<50;i++)__snap()}')
    def run(q):
        g.evaluate('(q)=>{const a=[0,0,0,0,0,0,0];globalThis.ASP=[[q,q],[q,q]]}',q)
        return ev(g.evaluate('()=>{const p=__t.p;p.pos.set(0,0,-18);for(let i=0;i<8;i++)__snap();const a=[];for(let i=0;i<87;i++){const o=__snap();const L={};for(const n in o.L)if(/leg|shin|foot/.test(n))L[n]=o.L[n];a.push({L,W:{footR:o.W.footR,footL:o.W.footL}})}return a}'))
    lo,hi=([.36,.06,.12,.16,1,15,.84,.3,.73,.0,.5],[.70,.36,.6,.42,1,50,.97,1.0,.80,.045,.9]) if M==1 else ([.28,.06,.10,.14,.4,10,.84,.3,.73,.0,.5],[.5,.36,.6,.36,.65,45,.97,1.0,.80,.045,.9])
    f=lambda r:(r[0]*(1 if M==1 else .7)+1.3*max(0,r[1]-12)+(30 if r[2]<8 else 0))
    X=[(lo[i]+hi[i])/2 for i in range(len(lo))]; B=None; best=run(X)
    for t in range(NT):
        sc=.5 if t<NT*.4 else .15; q=[round(min(hi[i],max(lo[i],X[i]+random.gauss(0,sc)*(hi[i]-lo[i])*.5)),3) for i in range(len(lo))]; r=run(q)
        if f(r)<f(best): X,best=q,r; print(t,q,[round(v,1) for v in r],flush=True)
    b.close()
