# 人の関節の範囲と くらべる(姿勢で 範囲が変わる): python3 kata_dump.py k.json astral; python3 kansetsu.py k.json [何度こえたら出すか=8] [技,…|-] [-v]
# 数字は NASA-STD-3000・CDC・論文の値(MANABI 45章の表)。コードは 自分の物
import sys,json,numpy as np
from scipy.spatial.transform import Rotation as R
F=sys.argv[1];MIN=float(sys.argv[2]) if len(sys.argv)>2 else 8;ONLY=sys.argv[3].split(',') if len(sys.argv)>3 and sys.argv[3]!='-' else None;V='-v' in sys.argv
J=json.load(open(F));B=J['B'];ix={n:i for i,n in enumerate(B)};RI=[R.from_quat(q).inv() for q in J['rest']]
deg=np.degrees;N=lambda v:v/max(np.linalg.norm(v),1e-9);YL=np.array([0,-1.,0]);X,Y,Z=np.eye(3)
al=lambda t,x:float(np.interp(x,[a for a,_ in t],[b for _,b in t]))
def tw(q,ax): v=q.as_quat();return (2*deg(np.arctan2(v[:3]@ax,v[3]))+180)%360-180
def swing(d):  # 下 → d へ 最短で
    c=np.cross(YL,d);k=np.linalg.norm(c);return R.from_rotvec(c/k*np.arctan2(k,YL@d)) if k>1e-6 else R.identity()
# ももの 曲げで変わる 範囲 [曲げ, 度]
OPEN=[[-17,35],[0,45],[60,60],[90,60],[125,45]];CLOSE=[[-17,12],[0,20],[60,25],[90,25],[125,15]];HOUT=[[-17,30],[0,51],[90,43],[125,40]];HIN=[[-17,38],[0,47],[90,43],[125,20]]
BACK=[[0,-180],[12,-180],[20,-100],[60,-90],[90,-30],[164,-30],[173,-180]];ACR=[[0,180],[12,180],[20,135],[150,135],[172,180]]
def ana(f):
    P=[np.array(a) for a in f[3]];W=[R.from_quat(q)*r for q,r in zip(f[4],RI)];g=lambda n:P[ix[n]];w=lambda n:W[ix[n]];o={}
    def put(k,v,lo,hi): o[k]=(v,lo,hi)
    T=w('hips').inv()*w('up');y=T.apply(Y);b=deg(np.arctan2(y[2],y[1]));put('胴 前後',b,-30,45);put('胴 ひねり',tw(T,Y),-40-0*b,40);put('胴 横',deg(np.arcsin(y[0])),-50,50)
    H=w('up').inv()*w('head');y=H.apply(Y);b=deg(np.arctan2(y[2],y[1]));t=80*(1-(.44 if b>0 else .25)*min(1,(b/62)**2));put('首 前後',b,-65,60);put('首 ひねり',tw(H,Y),-t,t);put('首 横',deg(np.arcsin(y[0])),-50,50)
    for S,s,j in(('R',-1,'右'),('L',1,'左')):
        C=w('up').inv();d=N(C.apply(g('fore'+S)-g('arm'+S)));e=N(C.apply(g('hand'+S)-g('fore'+S)));el=deg(np.arccos(np.clip(d@e,-1,1)));put(j+'ひじ 曲げ',el,-5,145)
        up=deg(np.arctan2(np.hypot(d[0],d[2]),-d[1]));hd=deg(np.arctan2(d[2],s*d[0]))  # 高さ(0=下 180=真上) 向き(0=横 90=前 -90=後ろ)
        if up>20:
            lo,hi=al(BACK,up),al(ACR,up);k=np.sin(np.radians(up));hh=hd if hd>-135 else hd+360   # 端は 見かけの角度に なおす
            put(j+'肩 後ろへ',-hh*k,-999,-lo*k);put(j+'肩 前を横切る',hh*k,-999,hi*k)
        if el>32: r=swing(d).inv().apply(N(e-e@d*d));put(j+'上腕 ひねり(+内)',deg(np.arctan2(r[0]*-s,r[2])),-95,95)
        # 手: 甲→指のつけ根, 親指がわ
        k1,k4=g('fg'+S+'11'),g('fg'+S+'41');h=N(C.apply((k1+k4)/2-g('palm'+S)));th=C.apply(k1-k4);th=N(th-th@h*h)
        if el>20:
            ax=N(np.cross(d,e));fw=N(np.cross(ax,e))    # ひじの曲がる方 = 親指の向き(ひねり0)
            q=swing_ab(e,h);t0=q.inv().apply(th);put(j+'前腕 ひねり',deg(np.arctan2(np.cross(fw,t0)@e,fw@t0))*s,-90,90)
        t0=swing_ab(e,h).inv().apply(th);pn=np.cross(t0,e)*s;hh=h-0
        put(j+'手首 手のひらがわ(-)甲がわ(+)',deg(np.arcsin(np.clip(h@pn,-1,1))),-90,70);put(j+'手首 小指(-)親指(+)',deg(np.arcsin(np.clip(h@t0,-1,1))),-43,25)
        Hi=w('hips').inv();t=N(Hi.apply(g('shin'+S)-g('leg'+S)));c=N(Hi.apply(g('foot'+S)-g('shin'+S)));kn=deg(np.arccos(np.clip(t@c,-1,1)));fl=deg(np.arctan2(t[2],-t[1]));fl=fl if fl>-120 else fl+360;ld=g('foot'+S)[1]<.2 and f[5]<.05
        put(j+'もも 前後',fl,-17-10,min(125,90+kn*1.0));put(j+'もも 開き',deg(np.arcsin(np.clip(t[0]*s,-1,1))),-al(CLOSE,fl),al(OPEN,fl));put(j+'ひざ',kn,-1,150 if ld else 145)
        if kn>32: r=swing(t).inv().apply(N(c-c@t*t));put(j+'もも ひねり(+外)',-deg(np.arctan2(r[0]*s,-r[2])),-al(HIN,fl),al(HOUT,fl))
        fd=w('foot'+S).apply(Z);sd=N(g('foot'+S)-g('shin'+S));an=90-deg(np.arccos(np.clip(fd@sd,-1,1)));k=min(1,kn/30);put(j+'足首 そらし(-)のばし(+)',an,-((34+6*k) if ld else (13+7*k)),55)
    return o
def swing_ab(a,b):
    c=np.cross(a,b);k=np.linalg.norm(c);return R.from_rotvec(c/k*np.arctan2(k,a@b)) if k>1e-6 else R.identity()
def mm(a):
    o=[]
    for i in a:
        if o and o[-1][1]==i-1:o[-1][1]=i
        else:o.append([i,i])
    return ','.join(str(x) if x==y else f'{x}〜{y}' for x,y in o)
tot=bad=0
for k,D in J['D'].items():
    if ONLY and k not in ONLY: continue
    T={};nb=0
    for i,f in enumerate(D):
        ng=0
        for q,(v,lo,hi) in ana(f).items():
            x=max(lo-v,v-hi)
            if x>MIN: ng=1;T.setdefault((f[0],q),[]).append((i,v,lo,hi,x))
        nb+=ng
    tot+=len(D);bad+=nb;print(f'== {k}: はみ出し {nb}/{len(D)}コマ')
    for (n,q),v in sorted(T.items(),key=lambda a:-max(x[4] for x in a[1])):
        if len(v)>1 or V: m=max(v,key=lambda x:x[4]);print(f'   [{n}] {q} {m[1]:.0f}度(人は {m[2]:.0f}〜{m[3]:.0f}) +{m[4]:.0f} コマ{mm([x[0] for x in v])}')
print('全部 %d/%d = %.1f%%'%(bad,tot,bad/tot*100))
