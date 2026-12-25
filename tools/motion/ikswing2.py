# 剣の振り 作り直し: 足の踏み場所 → 腰 → 胸(遅れてひねる) → 手と刃 の順に決めて関節を逆算
import json,math,sys,numpy as np
from scipy.spatial.transform import Rotation as RR
from playwright.sync_api import sync_playwright as P
nz=lambda v:[x/math.sqrt(sum(a*a for a in v)) for x in v]; dot=lambda a,b:sum(x*y for x,y in zip(a,b)); sub=lambda a,b:[x-y for x,y in zip(a,b)]
HIP=np.array([0,.854,.042]); OFF=dict(R=np.array([-.079,-.072,.014]),L=np.array([.089,-.069,0])); TH=dict(R=np.array([-.013,-.301,-.015]),L=np.array([.022,-.300,-.019])); SH=dict(R=np.array([-.033,-.365,-.057]),L=np.array([.041,-.368,-.043]))
def leg(S,hy,hx,hz,drop,M,foot,toe):
    H=RR.from_euler('XYZ',[hx,hy,hz],degrees=True); hip=HIP+[M[0],-drop,M[1]]; j=hip+H.apply(OFF[S]); d=np.array([foot[0],.117+(foot[2] if len(foot)>2 else 0),foot[1]])-j; D=np.linalg.norm(d)
    best=min(np.arange(4,140,.5),key=lambda f:abs(np.linalg.norm(TH[S]+RR.from_euler('x',f,degrees=True).apply(SH[S]))-D)); v=TH[S]+RR.from_euler('x',best,degrees=True).apply(SH[S])
    def fr(a,x): a=a/np.linalg.norm(a); x=x-a*(x@a); x/=np.linalg.norm(x); return np.stack([x,a,np.cross(x,a)],1)
    c,s=math.cos(math.radians(toe)),math.sin(math.radians(toe)); W=fr(d,np.array([c,0,-s]))@fr(v,np.array([1.,0,0])).T
    e=(H.inv()*RR.from_matrix(W)).as_euler('XYZ',degrees=True); e[1]-=8 if S=='R' else -8
    return [round(float(a),1) for a in e],[round(float(best),1),0,0],max(0,D-.672)
# t, 腰の向き, 肩の向き(全体), 腰の前傾, 背中の丸め(-は反り), 横傾き(+で剣側の肩が落ちる), 腰を落とす量, 腰の移動[x,z], 右足(x,z,浮き), 左足, 手, 刃, 左腕(肩,ひじ)|grip
C={
'k1':[(.07,-56,-112,-12,-22,-16,.12,[-.05,-.22],(-.14,-.34),(.12,.14),(-.06,1.46,-.28),(.36,.16,-.92),([-30,0,74],[-12,0,0])),
      (.12,-22,-96,6,-24,-16,.16,[-.03,-.02],(-.12,.14,.15),(.12,.06),(-.12,1.42,-.26),(.38,-.42,-.82),([-34,0,68],[-14,0,0])),
      (.150,28,-42,22,-6,-6,.19,[0,.20],(-.12,.60,.03),(.12,-.10,.05),(-.32,1.34,.02),(-.20,.62,-.76),([-10,0,56],[-16,0,0])),
      (.172,56,6,31,18,4,.23,[.02,.32],(-.11,.68),(.13,-.18,.08),(-.18,1.13,.42),(-.38,.55,.74),([12,0,50],[-18,0,0])),
      (.187,72,48,36,32,14,.27,[.03,.37],(-.11,.68),(.14,-.22,.10),(.04,.84,.52),(0,-.06,1.0),([26,0,46],[-20,0,0])),
      (.212,83,92,38,38,18,.29,[.04,.40],(-.11,.68),(.15,-.24,.11),(.32,.60,.34),(.72,-.38,.58),([38,0,42],[-20,0,0])),
      (.262,82,106,38,36,16,.30,[.05,.42],(-.11,.68),(.16,-.25,.12),(.43,.57,.02),(.70,-.18,-.69),([46,0,38],[-20,0,0])),
      (.44,81,104,36,34,15,.29,[.05,.42],(-.11,.68),(.16,-.25,.12),(.42,.59,-.01),(.62,-.10,-.78),([42,0,36],[-20,0,0]))],
'k2':[(.05,70,116,35,38,26,.29,[.03,.04],(-.11,.28),(.14,-.42,.09),(.40,.54,-.04),(.50,-.46,-.73),([34,0,34],[-40,0,0])),
      (.095,22,108,34,36,28,.28,[.02,.15],(-.11,.25),(.13,.10,.12),(.42,.52,.04),(.70,-.58,-.42),([36,0,32],[-38,0,0])),
      (.118,-16,68,25,18,18,.22,[.01,.25],(-.12,.20,.03),(.12,.56,.03),(.38,.66,.34),(.80,-.46,.38),([44,0,28],[-36,0,0])),
      (.134,-34,18,12,-6,7,.17,[0,.31],(-.13,.13,.06),(.12,.61),(.0,.98,.56),(.02,.14,.99),([56,0,24],[-36,0,0])),
      (.156,-44,-14,1,-28,-6,.12,[-.01,.34],(-.13,.09,.08),(.12,.61),(-.35,1.23,.30),(-.66,.48,.58),([68,0,22],[-34,0,0])),
      (.21,-50,-44,-7,-42,-14,.09,[-.02,.35],(-.14,.06,.10),(.12,.61),(-.40,1.36,-.06),(-.62,.70,-.35),([76,0,24],[-30,0,0])),
      (.38,-49,-42,-6,-40,-13,.09,[-.02,.34],(-.14,.06,.10),(.12,.61),(-.39,1.34,-.09),(-.52,.74,-.43),([72,0,23],[-33,0,0]))],
'k3':[(.07,-62,-114,16,10,15,.27,[-.03,-.18],(-.15,-.38,.07),(.12,.20),(-.10,.92,-.46),(.48,.10,-.87),([-24,0,78],[-10,0,0])),
      (.125,-18,-94,20,8,17,.26,[-.02,.02],(-.13,.20,.14),(.12,.10),(-.28,.88,-.38),(.14,.02,-.99),([-24,0,72],[-12,0,0])),
      (.148,32,-42,24,12,17,.26,[0,.22],(-.12,.64,.03),(.13,-.04,.07),(-.48,.88,-.02),(-.80,.04,-.60),([-4,0,64],[-14,0,0])),
      (.166,58,6,27,16,15,.27,[.02,.34],(-.12,.72),(.13,-.14,.09),(-.32,.88,.42),(-.55,.0,.83),([14,0,58],[-16,0,0])),
      (.190,62,48,27,16,12,.28,[.03,.39],(-.12,.72),(.14,-.18,.10),(.08,.90,.56),(.45,.0,.89),([32,0,54],[-18,0,0])),
      (.225,70,78,26,14,8,.28,[.05,.42],(-.12,.72),(.15,-.21,.11),(.36,.92,.40),(.92,.03,.38),([44,0,52],[-18,0,0])),
      (.29,72,90,25,12,5,.28,[.06,.43],(-.12,.72),(.16,-.22,.12),(.44,.95,.17),(.96,.08,-.26),([50,0,50],[-18,0,0])),
      (.46,71,88,24,11,5,.27,[.06,.42],(-.12,.72),(.16,-.22,.11),(.44,.95,.14),(.93,.10,-.36),([46,0,46],[-18,0,0]))],
'k4':[(.12,-28,-40,-8,-18,-4,.16,[-.02,-.14],(-.12,.02,.08),(.12,.02),(-.14,1.40,.0),(-.02,.50,-.86),'grip'),
      (.205,-38,-60,-19,-34,-8,.09,[-.02,-.16],(-.12,.24,.32),(.13,-.08),(-.13,1.44,-.13),(.18,-.50,-.85),'grip'),
      (.240,-14,-46,4,-24,-5,.14,[-.01,.20],(-.12,.76),(.13,-.10,.05),(-.14,1.42,.0),(.08,.30,-.95),'grip'),
      (.262,6,-26,18,-8,-2,.24,[0,.34],(-.12,.76),(.13,-.18,.09),(-.14,1.32,.22),(-.02,.96,-.28),'grip'),
      (.282,24,4,32,18,4,.31,[.01,.42],(-.12,.76),(.13,-.24,.12),(-.06,1.02,.54),(-.02,.52,.85),'grip'),
      (.305,38,34,42,40,10,.35,[.02,.45],(-.12,.76),(.14,-.27,.13),(.08,.60,.52),(.16,-.32,.93),'grip'),
      (.345,50,62,42,46,15,.36,[.03,.47],(-.12,.76),(.15,-.28,.13),(.28,.48,.24),(.82,-.30,.48),'grip'),
      (.50,53,68,40,44,15,.35,[.03,.47],(-.12,.76),(.15,-.28,.13),(.32,.50,.08),(.80,-.14,-.58),'grip'),
      (.74,20,26,22,18,6,.20,[.01,.28],(-.12,.52),(.13,-.08,.05),(.12,.74,.32),(.56,-.42,.70),'grip')]}
ALL=json.load(open('swing.json')); W=[7e-6,1.6e-5,1.6e-5,3e-6,8e-6,8e-6,3e-6,3e-6,3e-6]; only=sys.argv[1:] or list(C)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8123/ik.html'); g.wait_for_function('window.rdy',timeout=60000)
    for n in only:
        K=C[n]; x=[-60,0,-40,-60,0,0,20,0,0]; xl=[-60,0,-20,-40,0,0,0,0,0]; R=[]; TP=[[a+q*.85 for a,q in zip(k[10],nz(k[11]))] for k in K]; lv=None
        PRE={}
        if n=='k2':
            X=[-70,40,-8,-3,-8,-3,76,-45,-52]
            for ki in range(len(K)-1,-1,-1):
                t,hy,sy,hx,cr,sd,drop,M,fr,fl,pos,d,la=K[ki]; d=nz(d); tw=max(-78,min(78,sy-hy)); ps=dict(hips=[hx,hy,-sd*.15],chest=[cr*.42,tw*.48,sd*.5],up=[cr*.58,tw*.52,sd*.5],head=[0,0,0]); 
                for S,f in (('R',fr),('L',fl)): l,q_,_e=leg(S,hy,hx,round(-sd*.15,1),drop,M,f,max(-44,min(44,hy*.52))); ps['leg'+S],ps['shin'+S]=l,q_
                i_=max(1,ki); v=sub(TP[min(len(K)-1,i_+1)],TP[i_-1]); v=sub(TP[-2],TP[-3]) if ki==len(K)-1 else v; v=nz(sub(v,[y*dot(v,d) for y in d])); bt=[float(z) for z in np.cross(v,d)]
                C_=[g.evaluate('([c,q])=>go(c,q)',['astral',dict(p=ps,S='R',pos=pos,dir=d,x0=x_,w=W,kn=v,bt=bt,kw=1.2)]) for x_ in (X,[-70,40,-8,-3,-8,-3,76,-45,-52],[-40,20,30,-30,-10,0,60,-20,-20])]
                r=min(C_,key=lambda r:r['e']+2e-5*sum((a-b)**2 for a,b in zip(sum(r['x'],[]),X))); X=sum(r['x'],[]); PRE[ki]=X
        for ki,k in enumerate(K):
            t,hy,sy,hx,cr,sd,drop,M,fr,fl,pos,d,la=k; d=nz(d); tw=max(-78,min(78,sy-hy)); hz=round(-sd*.15,1)
            pose=dict(hips=[hx,hy,hz],chest=[round(cr*.42,1),round(tw*.48,1),round(sd*.5,1)],up=[round(cr*.58,1),round(tw*.52,1),round(sd*.5,1)],head=[round(-(hx+cr)*.45,1),0,round(-sd*.5,1)])
            for S,f in (('R',fr),('L',fl)):
                toe=hy*.52; l,s,e=leg(S,hy,hx,hz,drop,M,f,max(-44,min(44,toe))); pose['leg'+S],pose['shin'+S]=l,s
                if e>.015: print('  足が届かない',n,t,S,round(e,3))
            if la!='grip': pose['armL'],pose['foreL'],pose['handL']=la[0],la[1],[0,0,0]
            i_=max(1,ki); a_,b2=(i_-1,min(len(K)-1,i_+1)); v=sub(TP[b2],TP[a_]); v=lv if ki==len(K)-1 else v; lv=v; v=nz(sub(v,[y*dot(v,d) for y in d])); kw=(.35 if n!='k4' else 0)*(.3 if ki<2 or n=='k2' and ki>4 else 1)
            pos=[pos[0]-M[0]*0,pos[1],pos[2]]
            kw=(2.2 if n=='k2' else (.08 if ki<6 else .5) if n=='k1' else .3 if n=='k3' else 0)*(.5 if ki==0 else 1); bt=np.cross(v,d)
            ST=[x] if n!='k2' else [PRE[ki]]
            r=min((g.evaluate('([c,q])=>go(c,q)',['astral',dict(p=pose,S='R',pos=pos,dir=d,x0=x_,w=W,kn=v,bt=[float(z) for z in bt],kw=kw)]) for x_ in ST),key=lambda r:r['e'])
            print('   手の甲',r['bk'],'目標',[round(float(z),2) for z in bt],'一致',round(float(np.dot(r['bk'],bt)),2))
            x=sum(r['x'],[]); pose['armR'],pose['foreR'],pose['handR']=r['x']; le=0
            if la=='grip':
                q=[a-z*.105 for a,z in zip(r['pos'],r['dir'])]; l=g.evaluate('([c,q])=>go(c,q)',['astral',dict(p=pose,S='L',pos=q,dir=r['dir'],x0=xl,w=W)]); xl=sum(l['x'],[]); pose['armL'],pose['foreL'],pose['handL']=l['x']; le=l['e']
            pose['M']=M; R.append((t,pose,r)); print(n,t,round(r['e'],3),round(le,3),'手',r['pos'],pos,'刃',r['dir'],[round(z,2) for z in d],r['x'])
        tip=[[a+z*.85 for a,z in zip(r['pos'],r['dir'])] for _,_,r in R]; last=None
        for i,(t,pose,r) in enumerate(R):
            a,b_=max(0,i-1),min(len(R)-1,i+1); v=sub(tip[b_],tip[a]); v=sub(v,[y*dot(v,r['dir']) for y in r['dir']]); ro=math.degrees(math.atan2(-dot(v,r['wx']),dot(v,r['wy'])))
            if last is None: ro=(ro+90)%180-90
            else:
                while ro-last>90: ro-=180
                while ro-last<-90: ro+=180
            last=ro; pose['R']=round(ro)
        ALL[n]=[[t,q] for t,q,_ in R]
json.dump(ALL,open('swing.json','w'))
