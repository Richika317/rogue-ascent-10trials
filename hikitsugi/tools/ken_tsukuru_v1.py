# アストラルの連続攻撃を 一から作る: 手(にぎり)の通り道・刃の向き・体のひねり・足の場所 を書くと, 全身の関節の角度(motion.js の CUT)を計算する。 python3 ken_tsukuru.py
# 座標: 体の前=+z, 左=+x, 上=+y (m)。体のひねり yaw は +で左へ, pitch は +で前へたおす。F2=[腰の高さ, 左足 前後,横,かかと, 右足 前後,横,かかと]
import numpy as np,re,json,sys
from scipy.spatial.transform import Rotation as R
from scipy.interpolate import PchipInterpolator as PI_
E=lambda v:R.from_euler('XYZ',v,degrees=True); N=lambda v:np.array(v,float)/np.linalg.norm(v)
REST=dict(hips=[-.0,.847,.0],chest=[0,.167,0],up=[0,.108,0],armR=[-.10,.078,-.01],armL=[.10,.078,-.01],legR=[-.083,-.070,.008],legL=[.083,-.070,.008]); LU,LF=.208,.225; TH,SH=.300,.365
OFF=np.array([-.004,-.062,.012])   # 手首の骨 → にぎりの中心(手の座標)
# t, にぎり(x,y,z), 刃の向き(x,y,z), 腰yaw, 胸yaw(足す), pitch, roll, F2, 両手(0〜1), 左腕(片手の時の左手の場所)
M={}
M['k1']=dict(hit=.184,k=[   # 引きずり斬り上げ
 (.045,(-.30,.70,-.12),(-.38,-.44,-.81),-46,-26,20,-6,[.56,.16,.12,0,-.24,.14,14],0,(.30,.98,.34)),
 (.10, (-.27,.52,-.14),(-.30,-.24,-.92),-60,-34,38,-10,[.44,.30,.14,0,-.36,.17,28],0,(.30,.78,.44)),
 (.145,(-.36,.50,.14),(-.64,-.36,-.68),-26,-24,36,-12,[.43,.42,.14,0,-.38,.17,34],0,(.38,.80,.24)),
 (.166,(-.32,.58,.32),(-.88,-.38,.28),2,-10,26,-9,[.47,.43,.14,0,-.39,.17,38],0,(.42,.86,.02)),
 (.184,(-.14,.82,.46),(-.42,-.02,.91),24,6,10,-2,[.52,.43,.14,0,-.40,.17,42],0,(.42,.92,-.20)),
 (.204,(.08,1.14,.42),(.22,.66,.72),40,18,-6,4,[.57,.43,.14,0,-.40,.17,44],0,(.38,.94,-.32)),
 (.235,(.18,1.34,.24),(.46,.88,-.05),52,26,-15,8,[.60,.42,.14,0,-.39,.17,44],0,(.34,.92,-.36)),
 (.29, (.18,1.39,.14),(.44,.70,-.56),56,28,-18,9,[.605,.41,.14,0,-.38,.17,42],0,(.34,.90,-.36)),
 (.42, (.18,1.37,.15),(.42,.74,-.53),54,26,-15,8,[.59,.41,.14,0,-.38,.17,40],.0,(.32,.90,-.32)),
 (.58, (.18,1.37,.15),(.42,.74,-.53),54,26,-15,8,[.59,.41,.14,0,-.38,.17,40],.0,(.32,.90,-.32))])
M['k2']=dict(hit=.130,k=[   # 両手の袈裟斬り
 (.03, (.08,1.44,.14),(.14,.74,-.66),24,10,-18,4,[.66,.26,.13,0,-.10,.14,34],.3,None),
 (.065,(-.10,1.46,.10),(-.36,.52,-.78),-22,-22,-20,-6,[.68,.02,.13,14,.22,.14,0],1,None),
 (.10, (-.16,1.36,.30),(-.46,.86,.22),-8,-10,-2,-5,[.60,-.24,.14,30,.42,.14,0],1,None),
 (.13, (-.04,.98,.50),(-.18,.10,.98),14,4,24,0,[.50,-.36,.15,40,.45,.14,0],1,None),
 (.148,(.10,.70,.48),(.30,-.44,.85),28,12,40,3,[.44,-.40,.15,44,.45,.14,0],1,None),
 (.175,(.24,.50,.32),(.74,-.40,.54),42,18,50,6,[.40,-.42,.15,46,.45,.14,0],1,None),
 (.23, (.29,.47,.18),(.94,-.32,.10),50,20,52,7,[.395,-.42,.15,46,.45,.14,0],1,None),
 (.36, (.29,.50,.16),(.94,-.32,-.12),50,20,47,7,[.415,-.42,.15,44,.45,.14,0],1,None),
 (.52, (.29,.50,.16),(.94,-.32,-.12),50,20,47,7,[.415,-.42,.15,44,.45,.14,0],1,None)])
A=lambda a,r,y:(r*np.sin(np.radians(a)),y,r*np.cos(np.radians(a))); B=lambda a,y:(np.cos(np.arcsin(y))*np.sin(np.radians(a)),y,np.cos(np.arcsin(y))*np.cos(np.radians(a)))
M['k3']=dict(hit=.162,spin=(0,.205),k=[   # 一回転の横なぎ(体は右回りに360度)
 (.04, A(60,.30,.62),B(108,-.22),46,20,36,4,[.45,-.28,.14,34,.28,.14,0],.35,(.30,.74,.14)),
 (.085,A(48,.36,.80),B(86,-.10),30,14,22,0,[.55,-.10,.13,28,.12,.13,16],0,(.46,.84,.02)),
 (.13, A(14,.44,.92),B(30,.0),4,2,14,0,[.55,.14,.13,20,-.12,.14,28],0,(.50,.96,-.12)),
 (.162,A(-26,.48,.95),B(-34,.03),-18,-12,16,4,[.49,.32,.14,0,-.32,.17,30],0,(.44,1.06,-.26)),
 (.185,A(-54,.50,.97),B(-82,.02),-32,-22,18,6,[.46,.41,.15,0,-.38,.19,28],0,(.36,1.10,-.12)),
 (.22, A(-80,.49,.98),B(-122,.02),-44,-30,19,8,[.445,.43,.15,0,-.40,.20,26],0,(.26,1.08,.22)),
 (.29, A(-88,.48,.96),B(-136,.0),-50,-32,20,9,[.44,.43,.15,0,-.40,.20,26],0,(.20,1.04,.32)),
 (.40, A(-86,.47,.94),B(-130,-.05),-47,-30,18,8,[.455,.43,.15,0,-.40,.20,24],0,(.20,1.02,.32)),
 (.60, A(-86,.47,.94),B(-130,-.05),-47,-30,18,8,[.455,.43,.15,0,-.40,.20,24],0,(.20,1.02,.32))])
M['k4']=dict(hit=.312,hop=(0,.24),k=[   # 跳びこみ振り下ろし(両手)
 (.04, (-.28,.74,.20),(-.74,-.10,-.66),-30,-16,34,0,[.43,.20,.14,14,-.24,.16,36],.3,None),
 (.10, (-.10,1.36,.22),(-.32,.70,-.64),-12,-8,-10,0,None,1,None),
 (.17, (-.02,1.47,.06),(-.04,.10,-.99),-4,-2,-36,0,None,1,None),
 (.235,(-.02,1.47,.05),(-.02,-.06,-.99),0,0,-42,0,[.70,.24,.13,0,-.16,.14,24],1,None),
 (.27, (-.01,1.48,.26),(0,.80,-.60),0,0,-12,0,[.65,.38,.14,0,-.30,.15,34],1,None),
 (.29, (0,1.30,.46),(0,.88,.47),0,0,20,0,[.55,.43,.15,0,-.38,.16,40],1,None),
 (.312,(0,.84,.58),(0,.04,1),0,0,46,0,[.44,.46,.16,0,-.42,.17,44],1,None),
 (.332,(0,.48,.56),(0,-.36,.93),0,0,62,0,[.375,.46,.16,0,-.43,.17,46],1,None),
 (.365,(0,.49,.54),(0,-.32,.95),2,0,57,0,[.39,.46,.16,0,-.43,.17,46],1,None),
 (.41, (0,.46,.54),(0,-.36,.93),2,0,61,0,[.38,.46,.16,0,-.43,.17,46],1,None),
 (.56, (0,.49,.53),(0,-.36,.93),2,0,55,0,[.41,.46,.16,0,-.43,.17,44],1,None),
 (.92, (0,.60,.47),(0,-.40,.92),2,0,38,0,[.49,.40,.15,0,-.38,.16,34],1,None)])
def arm(S,H,pole,Lup):
    d=H-S;D=np.linalg.norm(d);mx=(LU+LF)*.985;over=max(0,D-mx);D=min(D,mx);u=N(d);c=(LU*LU+D*D-LF*LF)/(2*LU*D);a=np.arccos(np.clip(c,-1,1))
    p=pole-pole@u*u;p=N(p);el=S+u*np.cos(a)*LU+p*np.sin(a)*LU;h=S+u*D;U=N(el-S);F=N(h-el);z=F-F@U*U;z=N(z) if np.linalg.norm(z)>1e-4 else N(np.cross([1,0,0],-U));y=-U;x=np.cross(y,z)
    La=R.from_matrix(np.stack([x,y,z],1));be=np.degrees(np.arccos(np.clip(U@F,-1,1)));return La,La*R.from_euler('X',-be,degrees=True),h,over
def leg(H,F):
    d=F-H;D=min(np.linalg.norm(d),(TH+SH)*.99);u=N(d);a=np.arccos(np.clip((TH*TH+D*D-SH*SH)/(2*TH*D),-1,1));p=np.array([0,0,1.])-u[2]*u;p=N(p);K=H+u*np.cos(a)*TH+p*np.sin(a)*TH;U=N(K-H);S=N(H+u*D-K);z=-(S-S@U*U);z=N(z);y=-U
    L=R.from_matrix(np.stack([np.cross(y,z),y,z],1));return L,np.degrees(np.arccos(np.clip(U@S,-1,1)))
def frame(b,e): z=N(b);y=N(e-e@z*z);return R.from_matrix(np.stack([np.cross(y,z),y,z],1))
def twist(q): v=q.as_quat();return 2*np.degrees(np.arctan2(v[1],v[3]))
OUT={};SLN={}
for nm,m in M.items():
    K=m['k'];T=np.array([k[0] for k in K]);col=lambda f:PI_(T,np.array([f(k) for k in K],float),axis=0)
    g,b=col(lambda k:k[1]),col(lambda k:N(k[2]));bd=col(lambda k:k[3:7]);tw=col(lambda k:k[8]);F=[k for k in K if k[7]];f2=PI_([k[0] for k in F],np.array([k[7] for k in F],float),axis=0)
    la=[k for k in K if k[9]];lp=PI_([k[0] for k in la],np.array([k[9] for k in la],float),axis=0) if len(la)>1 else None
    s0,s1=m.get('spin',(0,0));th=lambda t:0 if not s1 else -360*(lambda u:u*u*(3-2*u))(np.clip((t-s0)/(s1-s0),0,1)); Y=lambda t:R.from_euler('Y',th(t),degrees=True)
    tip=lambda t:Y(t).apply(g(t)+N(b(t))*.6)
    ts=sorted(set([round(x,3) for x in T]+[round(x,3) for x in np.arange(m['hit']-.06,m['hit']+.05,.014)])); ts=[t for i,t in enumerate(ts) if t in [round(x,3) for x in T] or min(abs(t-x) for x in T)>.006]
    vel=lambda t:Y(t).inv().apply((tip(min(t+.002,T[-1]))-tip(max(t-.002,T[0])))/.004); ed=None;prev=None;rows=[];warn=0
    es={}
    for t in ts:   # 刃は動く向きへ
        z=N(b(t));v=vel(t);v=v-v@z*z;es[t]=(N(v) if np.linalg.norm(v)>1e-6 else np.array([0,1,0.]),np.linalg.norm(v))
    fast=[t for t in ts if es[t][1]>3.2]
    n=np.zeros(3)
    for t in np.arange(m['hit']-.022,m['hit']+.022,.002): n+=np.cross(Y(t).apply(N(b(t))),N(Y(t).apply(vel(t))))
    SLN[nm]=[round(float(x),3) for x in N(n)]
    pf=[];prevE={}
    for t in ts:
        hy,cy,pt,rl=bd(t);hj=float(f2(np.clip(t,F[0][0],F[-1][0]))[0]);hipy=hj+.070
        Lh=E([pt*.42,hy,rl*.4]);Lc=Lh*E([pt*.26,cy*.5,rl*.3]);Lu=Lc*E([pt*.32,cy*.5,rl*.3]);ph=np.array([0,hipy,0.]);pc=ph+Lh.apply(REST['chest']);pu=pc+Lc.apply(REST['up'])
        SR,SL_=pu+Lu.apply(REST['armR']),pu+Lu.apply(REST['armL']);G=g(t);z=N(b(t))
        # 刃の向き: 速い時は動く向き, おそい時は手首が楽な向き
        tf=min(fast,key=lambda q:abs(q-t)) if fast else None;w=np.clip((es[t][1]-1.2)/2.0,0,1);best=None
        for a in range(0,360,10):
            r0=N(np.cross([0.31,.9,.2],z));e=R.from_rotvec(z*np.radians(a)).apply(r0);Lw=frame(z,e);La,Lf,h,ov=arm(SR,G-Lw.apply(OFF),Lu.apply([-.8,-.55,-.2]),Lu);rel=Lf.inv()*Lw*E([-55,0,0]);cost=np.degrees(rel.magnitude())*.6
            cost+=w*140*(1-abs(e@es[t][0])) 
            if 'e' in prevE: cost+=min(90,np.degrees((prevE['e'].inv()*Lw).magnitude()))*.35
            if best is None or cost<best[0]: best=(cost,Lw,La,Lf,h,ov,e)
        _,Lw,La,Lf,h,ov,e=best
        if w>.6:
            q=es[t][0]*np.sign(e@es[t][0]);Lw=frame(z,q);La,Lf,h,ov=arm(SR,G-Lw.apply(OFF),Lu.apply([-.8,-.55,-.2]),Lu)
        prevE['e']=Lw
        if ov>.02: warn=max(warn,ov);pf.append((t,'右',round(ov,2)))
        hd=Lf.inv()*Lw;tt=twist(hd);tt=(tt+180)%360-180;Lf2=Lf*R.from_euler('Y',tt*.6,degrees=True);o={}
        o['hips'],o['chest'],o['up']=[Lh.as_euler('XYZ',degrees=True),(Lh.inv()*Lc).as_euler('XYZ',degrees=True),(Lc.inv()*Lu).as_euler('XYZ',degrees=True)];o['head']=[-pt*.62,0,-rl*.4]
        o['armR']=(Lu.inv()*La).as_euler('XYZ',degrees=True);o['foreR']=(La.inv()*Lf2).as_euler('XYZ',degrees=True);o['handR']=(Lf2.inv()*Lw).as_euler('XYZ',degrees=True)
        # 左手: 両手の時は 柄の下。片手の時は つりあいを取る場所
        k2=float(np.clip(tw(t),0,1));GL=G-z*.105;bl=None
        for a in range(0,360,15):
            r0=N(np.cross([0.31,.9,.2],z));Lq=frame(z,R.from_rotvec(z*np.radians(a)).apply(r0));A2,F_,h2,ov2=arm(SL_,GL-Lq.apply(OFF*[-1,1,1]),Lu.apply([.8,-.55,-.2]),Lu);c=np.degrees((F_.inv()*Lq*E([-55,0,0])).magnitude())+ov2*400+(min(90,np.degrees((prevE['l'].inv()*Lq).magnitude()))*.4 if 'l' in prevE else 0)
            if bl is None or c<bl[0]: bl=(c,Lq,A2,F_,ov2)
        if k2>.5:
            prevE['l']=bl[1]
            if bl[4]>.03: pf.append((t,'左',round(bl[4],2)))
        _,Lq,A2,F_,_=bl;tl=(twist(F_.inv()*Lq)+180)%360-180;F3=F_*R.from_euler('Y',tl*.6,degrees=True);two=[(Lu.inv()*A2),(A2.inv()*F3),(F3.inv()*Lq)]
        if lp is not None and k2<1:
            P=lp(np.clip(t,la[0][0],la[-1][0]))+[0,hj-.70,0];A3,F4,_,_=arm(SL_,P,Lu.apply([.75,-.3,-.6]),Lu);one=[Lu.inv()*A3,A3.inv()*F4,R.identity()]
            from scipy.spatial.transform import Slerp
            two=[Slerp([0,1],R.concatenate([x,y]))(k2) for x,y in zip(one,two)]
        for n_,r in zip(('armL','foreL','handL'),two): o[n_]=r.as_euler('XYZ',degrees=True)
        fv=f2(np.clip(t,F[0][0],F[-1][0]))
        air=m.get('hop') and .05<t<m['hop'][1]-.01
        for S,i,sg in(('L',1,1),('R',4,-1)):
            hp=ph+Lh.apply(REST['leg'+S]);q=np.radians(max(0,fv[i+2]));ft=np.array([sg*fv[i+1],.115*np.cos(q)+.10*np.sin(q),fv[i]+.10*(1-np.cos(q))+.115*np.sin(q)])
            if air: ft=hp+np.array([0,-.46 if S=='R' else -.40,-.26 if S=='R' else .10])
            Lg,be=leg(hp,ft);o['leg'+S]=(Lh.inv()*Lg).as_euler('XYZ',degrees=True);o['shin'+S]=[be,0,0]
        ob={n_:[round(float(x),1)+0. for x in v] for n_,v in o.items()};ob['M']=[0,0];ob['R']=0;ob['H2']=round(k2,2)
        if not air: ob['F2']=[round(float(x),3) for x in fv]
        rows.append([round(float(t),3),ob])
    rows[-1][1]['B']=.7 if nm=='k4' else .5
    OUT[nm]=rows;print(nm,'キー',len(rows),'光の面',SLN[nm],'手がとどかない所',pf)
src=open('/home/claude/game/js/motion.js').read();i=src.index('const CUT={');j=src.index('\n',src.index('k4:[[',i));j=src.index('}',src.rfind(']]',i,src.index('\nfor(const n in CUT)')))+1
fmt=lambda ob:'{'+','.join(f"{k}:{json.dumps(v,separators=(',',':'))}" for k,v in ob.items())+'}'
new='const CUT={'+',\n'.join(nm+':['+','.join(f'[{t},{fmt(o)}]' for t,o in OUT[nm])+']' for nm in OUT)+'}'
src=src[:i]+new+src[j:]
sl=json.loads(re.search(r'export const SL=(\{.*?\});',src).group(1));sl.update(SLN);src=re.sub(r'export const SL=\{.*?\};',lambda _:'export const SL='+json.dumps(sl,separators=(',',':'))+';',src);open('/home/claude/game/js/motion.js','w').write(src)
