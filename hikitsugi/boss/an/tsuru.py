# 体と服の表面に そう 細いつる(金)。絵から読んだ (まん中からのよこ, 高さ)
_v=[];_f=[]
for q in B.P:
    if q[1] in (HA_,HN_,GD,GR) or 'gem' in q[1] or q[1]=='glow' or q[0][:3] in ('arm','for','han','hal'): continue
    k_0=len(_v); _v+=q[2]; _f+=[tuple(k_0+i for i in g) for g in q[3]]
_TT=BVHTree.FromPolygons(_v,_f)
def _sf(x,y,sg,k,T=None):
    z=[]
    for dx,dy in ((0,0),(2.5,0),(-2.5,0),(0,2.5),(0,-2.5)):
        r=(T or _TT).ray_cast(V((X+x+dx,y+dy,600*sg)),V((0,0,-sg)))
        if r[0] is not None: z.append(r[0].z*sg)
    if not z and T is not None:      # 足より外なら 足のふちまで よせる
        c=(1 if x>0 else -1)*{1:33,2:40,3:34}[AN]
        for i in range(1,14):
            xx=x+(c-x)*i/14; r=T.ray_cast(V((X+xx,y,600*sg)),V((0,0,-sg)))
            if r[0] is not None and r[0].z*sg>-20: x=xx+(x-xx)*.08; z=[r[0].z*sg]; break
    z.sort(); return V((X+x,y,((z[len(z)//2] if z else 40)+k)*sg))
def tsuru(LS,sg=1,k=.9,tone=.0,lim=None,wm=1.,T=None,mt=None):
    lim=lim or cr-78
    for P,w in LS:
        w*=wm; mid=sum(p[1] for p in P)/len(P); wt=bw if mid<lim else sx_
        for sd in ((1,-1) if max(abs(x) for x,_ in P)>1 else (1,)):
            n=max(5,int(sum(hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(len(P)-1))/3.2)); a=cat2(P,n); Q=[_sf(sd*x,y,sg,k,T) for x,y in a]; m=len(Q)
            for _ in range(2): Q=[Q[0]]+[V((Q[i].x,Q[i].y,(Q[i-1].z+Q[i].z*2+Q[i+1].z)/4)) for i in range(1,m-1)]+[Q[-1]]
            parts=[([tuple(q) for q in Q],[(max(.25,w*I(i/(m-1),[0,.16,.6,1],[.4,1.,.9,.12])),)*2 for i in range(m)],tone)]
            if m>8:
                for j,g in ((int(m*.32),1),(int(m*.55),-1),(int(m*.78),1)):      # 小さなとげ
                    (x0,y0),(x1,y1)=a[j-1],a[j+1]; l=max(.01,hypot(x1-x0,y1-y0)); tx,ty=(x1-x0)/l,(y1-y0)/l; x,y=a[j]; e=w*2.7; z=Q[j].z
                    parts.append(([(X+sd*(x+p),y+q,z) for p,q in ((0,0),(tx*e*.5-ty*g*e*.55,ty*e*.5+tx*g*e*.55),(tx*e*1.2-ty*g*e,ty*e*1.2+tx*g*e))],[(w*.66,)*2,(w*.42,)*2,(.12,.12)],tone+.04))
            for T3_,W3_,tn in parts: B.rod("belly",mt or GD,T3_,W3_,tn,5,1); k_=len(B.P)-1; B.WT[k_]=wt(B.P[k_][2]); B.keep.add(k_)

_v=[V(p) for p in BVa]; _f=[]      # 足だけの面(スカートや たれ布に かからない)
_f=list(BF0); 
for q in B.P:
    if q[0][:3] in ('foo','toe','shi') and q[1] in (KU,SI): k_0=len(_v); _v+=q[2]; _f+=[tuple(k_0+i for i in g) for g in q[3]]
_TL=BVHTree.FromPolygons(_v,_f)
def ashi(LS,k=3.4,wm=1.,both=True,mt=None):
    for sg in ((1,-1) if both else (1,)): tsuru(LS,sg,k,lim=9999,wm=wm,T=_TL,mt=mt)

# 足の横: (足のまん中からの 前うしろ, 高さ)
def yoko(LS,k=2.2,wm=1.):
    dk=G['kn']-1010; zc=lambda y:I(y-dk,[800,900,1050,1172,1364],[16,14,4,-8,-26])
    for P,w in LS:
        w*=wm; P=[(a,y+dk) for a,y in P]
        for sd in (1,-1):
            n=max(5,int(sum(hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(len(P)-1))/3.4)); a=cat2(P,n); Q=[]
            for u,y in a:
                for sh_ in (1,.8,.6,.4,0):
                    z=zc(y)+u*sh_; r=_TL.ray_cast(V((X+sd*400,y,z)),V((-sd,0,0)))
                    if r[0] is not None and abs(r[0].x-X)>14: Q.append(V((r[0].x+sd*(k+2.6*sst(1230,1290,y-dk)),y,z))); break
            m=len(Q)
            if m<5: continue
            for _ in range(2): Q=[Q[0]]+[V(((Q[i-1].x+Q[i].x*2+Q[i+1].x)/4,Q[i].y,Q[i].z)) for i in range(1,m-1)]+[Q[-1]]
            parts=[([tuple(q) for q in Q],[(max(.25,w*I(i/(m-1),[0,.16,.6,1],[.4,1.,.9,.12])),)*2 for i in range(m)],0)]
            for j,g in ((int(m*.3),1),(int(m*.55),-1),(int(m*.8),1)):
                if 0<j<m-1: d=(Q[j+1]-Q[j-1]).normalized(); b=V((0,-d.z,d.y))*g; e=w*2.7; parts.append(([tuple(Q[j]),tuple(Q[j]+(b*.55+d*.5)*e+V((sd*.5,0,0))),tuple(Q[j]+(b+d*1.2)*e+V((sd*1.5,0,0)))],[(w*.66,)*2,(w*.42,)*2,(.12,.12)],.04))
            for T3_,W3_,tn in parts: B.rod("belly",GD,T3_,W3_,tn,5,1); k_=len(B.P)-1; B.WT[k_]=bw(B.P[k_][2]); B.keep.add(k_)
_YL=[([(-22,824),(2,858),(-12,900),(12,950),(-4,996)],2.1),([(20,830),(2,858)],1.6),([(-12,900),(-28,940),(-20,984)],1.7),([(2,858),(18,886),(12,950)],1.6),([(28,1006),(2,1026),(-26,1004)],2.8),([(28,1036),(0,1058),(-28,1034)],2.6),([(14,1016),(10,1034),(16,1048)],1.8),([(-12,1016),(-8,1032),(-14,1046)],1.8),([(0,1058),(10,1100),(-6,1150),(6,1200),(-4,1260)],2.1),([(10,1100),(22,1140),(16,1180)],1.5),([(-6,1150),(-22,1190),(-16,1236)],1.7),([(6,1200),(16,1228)],1.3)]
