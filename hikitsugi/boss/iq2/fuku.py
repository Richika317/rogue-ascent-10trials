# 胸〜腰の服: 素体の面をそのまま外へ少しふくらませる
_y0=lambda x:I(abs(x-X),[0,8,18,34,50,62,70,110],[512,506,492,482,482,490,504,520])      # 胸のふちの線
_kp=[i for i,p in enumerate(SO.vs) if p.y>_y0(p.x)-9 and p.y<768 and SO.aw[i]<.35]; _ks=set(_kp); _fs=[f for f in SO.fs if all(i in _ks for i in f)]; _u=sorted({i for f in _fs for i in f}); _m={i:k for k,i in enumerate(_u)}
_N=[V((0,0,0)) for _ in SO.vs]
for f in SO.fs:
    n=(SO.vs[f[1]]-SO.vs[f[0]]).cross(SO.vs[f[2]]-SO.vs[f[0]])
    for i in f: _N[i]+=n
def _p(i):
    p=SO.vs[i]; q=p+_N[i].normalized()*(3.2+2.2*sst(600,690,p.y)); y=_y0(p.x)
    if p.y<y: q=V((q.x,min(q.y+(y-p.y)*.9,y+2),q.z))
    return q
_v=[_p(i) for i in _u]; B.put('chest',WH,_v,[tuple(_m[i] for i in f) for f in _fs],[(1.,.5+.10+.05*sin((p.x-X)*.12+p.z*.05)*sst(540,570,p.y),.5) for p in _v],True,SO.W[_u])
DR=len(B.P)-1; DT=BVHTree.FromPolygons([V(p) for p in B.P[DR][2]],B.P[DR][3])
