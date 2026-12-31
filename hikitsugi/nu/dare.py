# どの部品が見えているか: python3 nu/dare.py 形態 view x,y [x,y ...]  (view 0前 1横 2後ろ 3反対横; x,y=絵のpx, 横は z=C1-x)
import sys,os,io,re
f=sys.argv[1]; v=int(sys.argv[2]); src=open(f'/home/claude/nu/nu{f}.py').read().split("save(B,")[0]
import numpy as np
o=sys.stdout; sys.stdout=io.StringIO()
import builtins
g={}; 
# どの行で作ったかを おぼえる
src=src.replace("EXP=lambda f:","import traceback\n_op=B.put\nWH=[]\ndef _np(*a,**k):\n    WH.append([ (q.filename[-14:],q.lineno) for q in traceback.extract_stack() if 'n'+str(FORM)+'_' in q.filename or 'koromo' in q.filename][-1:]); return _op(*a,**k)\nB.put=_np\nEXP=lambda f:",1)
exec(src,g); sys.stdout=o; B=g['B']; V=g['V']; T=g['BVHTree']; C1={'1':400,'2':430,'3':470}[f]
ts=[(i,T.FromPolygons([V(p) for p in q[2]],[tuple(a) for a in q[3]])) for i,q in enumerate(B.P) if len(q[2]) and len(q[3])]
off=len(B.P)-len(g['WH'])
for a in sys.argv[3:]:
    x,y=map(float,a.split(',')); O,D={0:((x+1,y,900),(0,0,-1)),1:((1412,y,C1-x),(-1,0,0)),2:((1020-x,y,-1300),(0,0,1)),3:((-400,y,x-604),(1,0,0))}[v]; R=[]
    for i,t in ts:
        r=t.ray_cast(V(O),V(D))
        if r[0] is not None: R.append((round(r[3],1),i,B.P[i][1],[round(c) for c in r[0]],g['WH'][i-off] if i>=off else None))
    print(a); [print('   ',*q) for q in sorted(R,key=lambda q:q[0])[:4]]
