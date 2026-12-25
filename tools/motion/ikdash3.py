import json,math,re
from playwright.sync_api import sync_playwright as P
nz=lambda v:[x/math.sqrt(sum(a*a for a in v)) for x in v]
W=[4e-6,6e-6,6e-6,2.5e-5,8e-6,1.2e-5,3e-6,5e-6,5e-6]; out={}
A=nz([-.66,-.50,-.50]); UP=9; _h=math.hypot(A[0],A[2]); _e=math.atan2(A[1],_h)+math.radians(UP); D=[A[0]/_h*math.cos(_e),math.sin(_e),A[2]/_h*math.cos(_e)]   # 手首をほんの少し上へ: 剣も一緒に上がる
OLD={k:[-7,23,-31,0,-36,-16,85,-3,41] for k in('0','1','-1')}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(); g.goto('http://localhost:8123/ik.html'); g.wait_for_function('window.rdy',timeout=60000)
    x1=None
    for s in (0,1,-1):    # 体のひねり(+1 右ひざが前)
        BASE=dict(hips=[53,16*s,-5*s],chest=[8,-20*s,6*s],up=[16,-20*s,8*s],head=[-46,0,0],legR=[-60,0,0],legL=[-20,0,0],shinR=[60,0,0],shinL=[20,0,0])
        sh=[-.12,.94,.38]; pos=[sh[0]+.44*A[0]+.0*s,sh[1]+.44*A[1],sh[2]+.44*A[2]+.02*s] if s==0 else [base[0],base[1]+.01*s,base[2]-.055*s]
        ST=[x1 or OLD['0']]
        R=sorted((g.evaluate('([c,q])=>go(c,q)',['astral',dict(p=BASE,S='R',pos=pos,dir=D,x0=x,w=W,kn=[0,0,1],bt=nz([-.6,.75,.1]),kw=.4)]) for x in ST),key=lambda r:r['e'])
        for r in R[:3]: print(s,round(r['e'],2),r['pos'],[round(v,2) for v in pos],'刃',r['dir'],[round(v,2) for v in D],'甲',r['bk'],r['x'])
        r=R[0]; 
        if s==0: base=r['pos']; x1=sum(r['x'],[])
        out[str(s)]=sum(r['x'],[])
J=lambda v:json.dumps(v,separators=(',',':'))
f='game/js/rig.js'; s=open(f).read(); s=re.sub(r"DAR=\[\[.*?\]\];",lambda m:"DAR="+J([out['-1'],out['0'],out['1']])+";",s,count=1)
a="add[N[i]+['','y','z'][e]]=((r-l)/2*-L*.62+((r+l)/2-m)*L*L*.38)*k}"
s=s.replace(a,"add[N[i]+['','y','z'][e]]=((r-l)/2*B+((r+l)/2-m)*B*B)*k}"); s=re.sub(r"// 剣の腕: [^\n]*","// 剣の腕: 右下へ伸ばし, 剣は腕の延長。体のひねりを打ち消してほとんど振らない",s,count=1); open(f,'w').write(s)
f='game/js/motion.js'; s=open(f).read(); i=s.index('run:{spr:1'); a=s.index('armR:',i); e=s.index('armL:',a); x=out['0']
s=s[:a]+"armR:%s,foreR:%s,handR:%s,"%(J(x[:3]),J(x[3:6]),J(x[6:]))+s[e:]; open(f,'w').write(s)
