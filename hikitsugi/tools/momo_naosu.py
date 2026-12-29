# ももの前上げが 122度をこえるポーズ: 骨盤のかたむきを d だけ起こし, その分を背骨(chest, up)へ。脚・胸・腕・頭の 見た目の向きは変わらない
import re,numpy as np
from scipy.spatial.transform import Rotation as R
p='/home/claude/game/js/motion.js';s=open(p).read();LIM=-122;n=0;LOG=[]
pat=re.compile(r'\{[^{}]*hips:\[[^\]]*\][^{}]*\}')
g=lambda b,k:(lambda m:[float(x) for x in m.group(1).split(',')] if m else None)(re.search(r'(?<![A-Za-z])'+k+r':\[([^\]]*)\]',b))
E=lambda v:R.from_euler('XYZ',(v+[0,0,0])[:3],degrees=True); X=lambda a:R.from_euler('X',a,degrees=True)
def put(b,k,r):
    v=r.as_euler('XYZ',degrees=True); t='['+','.join(('%.1f'%x).rstrip('0').rstrip('.') if abs(x)>=.05 else '0' for x in v)+']'
    if g(b,k) is None: return b[:-1]+','+k+':'+t+'}'
    return re.sub(r'(?<![A-Za-z])'+k+r':\[[^\]]*\]',k+':'+t,b,count=1)
def fix(m):
    global n
    b=m.group(0); l=g(b,'legR'); l2=g(b,'legL')
    if not l or not l2: return b
    if min(l[0],l2[0])<-125: d=LIM-min(l[0],l2[0])
    elif max(l[0],l2[0])>35: d=34-max(l[0],l2[0])
    else: return b
    h=g(b,'hips'); c=g(b,'chest') or [0,0,0]; u=g(b,'up')
    C,H=E(c),E(h); two=u is not None; a=d/2 if two else d
    b=put(b,'hips',H*X(-d)); b=put(b,'legR',X(d)*E(l)); b=put(b,'legL',X(d)*E(l2)); b=put(b,'chest',X(a)*C)
    if two: b=put(b,'up',C.inv()*X(d-a)*C*E(u)) 
    n+=1; LOG.append((round(l[0]),round(l2[0]),round(d,1),g(b,'hips'),g(b,'chest'),g(b,'up'))); return b
s2=pat.sub(fix,s); s2=re.sub(r'(fore[RL]:\[)-150\.[12],',r'\1-149,',s2); open(p,'w').write(s2); print(n); [print(x) for x in LOG]
