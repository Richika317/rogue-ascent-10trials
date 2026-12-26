s=open('iq1.py').read(); err=[]
def R(a,b):
    global s
    if a not in s: err.append(a[:100]); return
    s=s.replace(a,b)
ind=lambda A:''.join('    '+l+'\n' for l in A.rstrip('\n').split('\n'))
def wrap(a,b,f):
    global s
    i=s.index(a); j=s.index(b); s=s[:i]+"if not F2:\n"+ind(s[i:j])+f"else: EX('{f}')\n"+s[j:]
R("n_='icequeen1'; CXq=511","import os; F2=os.environ.get('IQ')=='2'; EX=lambda f:exec(compile(open('/home/claude/boss/iq2/'+f+'.py').read(),f,'exec'),globals()); n_='icequeen1'; CXq=511")
R("B=Boss3(217,CX,1405)","B=Boss3(217,CX,1405); GM=GO if F2 else SV")
R("for b,p,c in BN: B.bone(b,p,c)","if F2:\n    BN.append(('weapon','handR',(X-250,792,-2)))\n    for s,g in (('R',-1),('L',1)): BN+=[('wA'+s,'chest',(X+g*34,600,-96)),('wB'+s,'wA'+s,(X+g*76,500,-150)),('wC'+s,'wB'+s,(X+g*112,390,-190))]\nfor b,p,c in BN: B.bone(b,p,c)")
R("C.ell('chest',(33,506,46),(31,31,27),k=11)","C.ell('chest',(34,507,48) if F2 else (33,506,46),(36,35,32) if F2 else (31,31,27),k=11)")
R("C.ell('chest',(34,511,50),(33,29,29),k=8)","C.ell('chest',(35,513,52) if F2 else (34,511,50),(38,34,34) if F2 else (33,29,29),k=8)")
R("face(B,HD,X-1,1.08,373,22)","face(B,HD,X-1,1.08,373,22,*((('#3a3f9e','#6f86e2','#c0d2fb'),'#2a1c40') if F2 else ()))")
wrap("B.sheet('head',SV,band","# ==== 後ろの輪",'crown'); wrap("ring_(204,226","print('輪まで'",'halo')
R("def ring_(R0,R1,a0,a1,h,n=60):","def ring_(R0,R1,a0,a1,h,n=60,mt=None):"); R("B.put('halo',SV,vs,fs+","B.put('halo',mt or SV,vs,fs+")
R("B.rod('chest',SV,[tuple(q) for q in Q],[(3.2,3.2),(5.2,4),(6,4.4),(6,4.4),(5,4),(3.5,3.5)],.05,8,5)","""B.rod('chest',DK if F2 else SV,[tuple(q) for q in Q],[(3,3),(7,3.4),(9,4),(10,4),(9,4),(5,3.5)] if F2 else [(3.2,3.2),(5.2,4),(6,4.4),(6,4.4),(5,4),(3.5,3.5)],.05,8,5)
    if F2:
        B.rod('chest',GO,[(q.x+sd*3,q.y+8,q.z+3) for q in Q],[(2,2)]*6,.05,6,4)
        for P in ([(52,548),(36,566),(26,590),(30,614)],[(62,560),(46,584),(24,604),(4,622)],[(46,520),(30,540),(12,552)]): B.rod('belly',GO,[tuple(ond(X+4+sd*a,y,1.5)) for a,y in P],[(2.4,2.2)]*len(P),.03,6,4); B.WT[len(B.P)-1]=cwt(B.P[-1][2])""")
R("B.rod('chest',SV,[tuple(onb(","B.rod('chest',GM,[tuple(onb("); R("fr=.45,n=(0,-.35,1))","fr=.45,frm=GM,n=(0,-.35,1))"); R("fr=.55,n=(0,.05,1))","fr=.55,frm=GM,n=(0,.05,1))"); R("chisel(B,'belly',SV,","chisel(B,'belly',GM,"); R("chisel(B,'hips',SV,[(P,[])],fh,h","chisel(B,'hips',GM,[(P,[])],fh,h"); R("fr=.95,low=1.3)","fr=.95,frm=GM,low=1.3)"); R("fr=.5,n=(sd*.5,0,.85))","fr=.5,frm=GM,n=(sd*.5,0,.85))")
R("lambda x,y:fh(x,y).z+7,11","lambda x,y:fh(x,y).z+26,11"); R("lambda x,y:30-(abs(x-X)-80)*.9,9)","lambda x,y:52-(abs(x-X)-80)*.9,9)")
R("B.sheet('fore'+s,SV,cf","B.sheet('fore'+s,GM,cf"); R("dia(B,f'sl{3+j}{s}',X+sd*o_,y,z+26,w,h,7,fr=.5","dia(B,f'sl{3+j}{s}',X+sd*o_,y,z+26,w,h,7,frm=GM,fr=.5")
R("# ==== ドレスのスカート ====","if F2: EX('sleeve')\n# ==== ドレスのスカート ====")
R("    def sf(u,v,k=0,sd=sd","    slw_=globals().setdefault('slw_',{}); slw_[s]=slw\n    def sf(u,v,k=0,sd=sd")
R("def SS(a,y,k=0,sd=0): q=radians(a);","def SS(a,y,k=0,sd=0): q=radians(a); k=k*sst(634,730,y);")
R("P(a0,a1,700,y1,26","P(a0,a1,648,y1,26"); R("P(a0,a1,688,y1,26","P(a0,a1,642,y1,26"); R("P(a0,a1,672,y1,24","P(a0,a1,636,y1,24"); R("P(46,40,650,824","P(46,40,630,824"); R("y=690+(1392-690)*v; return SS","y=650+(1392-650)*v; return SS")
R("ruffle(B,WH,und,90,14,fx","ruffle(B,BL if F2 else WH,und,90,14,fx"); R("k=-4+4*(q%2),nf=1.9","mat=(LB_ if q%2 else BL) if F2 and q<4 else WH,k=-4+4*(q%2),nf=1.9"); R("k=4+3*(q%2),nf=2.1,amp=11","mat=LB_ if F2 and q in (0,3) else WH,k=4+3*(q%2),nf=2.1,amp=11")
wrap("C=Clay(CX); C.cap('shin*',(41,985,18)","# 布にさがる氷",'legs')
R("B.finish_ao(44)","if F2: EX('extra'); EX('staff')\nB.finish_ao(44)"); R("B.save3('/home/claude/game/out/b_icequeen1.glb')","B.save3('/home/claude/game/out/b_icequeen%d.glb'%(2 if F2 else 1))")
if err: print('合わない',err)
else: open('iq1.py','w').write(s); print('書いた')
