# アストラルの連続攻撃を 一から作る: 手(にぎり)の通り道・刃の向き・体のひねり・足の場所 を書くと, 全身の関節の角度(motion.js の CUT)を計算する。 python3 ken_tsukuru.py
# 座標: 体の前=+z, 左=+x, 上=+y (m)。体のひねり yaw は +で左へ, pitch は +で前へたおす。F2=[腰の高さ, 左足 前後,横,かかと, 右足 前後,横,かかと]
import numpy as np,re,json,sys
from scipy.spatial.transform import Rotation as R
from scipy.interpolate import PchipInterpolator as PI_
E=lambda v:R.from_euler('XYZ',v,degrees=True); N=lambda v:np.array(v,float)/np.linalg.norm(v)
REST=dict(hips=[-.0,.847,.0],chest=[0,.167,0],up=[0,.108,0],armR=[-.10,.078,-.01],armL=[.10,.078,-.01],legR=[-.083,-.070,.008],legL=[.083,-.070,.008]); LU,LF=.208,.225; TH,SH=.300,.365
OFF=np.array([-.004,-.062,.012])   # 手首の骨 → にぎりの中心(手の座標)
# t, にぎり(x,y,z), 刃の向き(x,y,z), 腰yaw, 胸yaw(足す), pitch, roll, F2, 両手(0〜1), 左腕(片手の時の左手の場所)
M={}   # 1段目と4段目は 前の型(ken_mae.json)をそのまま使う。ここで作るのは 2段目と3段目だけ
M['k1']=dict(kc=.26,hit=.172,kao=1,hz=1,k=[   # 右上から左下へ(片手)。左足前で 右後ろ上へ引く → 右足を大きく踏みこむ → 右足前・左足は後ろで まっすぐ・左腕は後ろへ(お手本: リンク・クロム・ヒカリの横強。34章)
 (.050,('腕',(-.45,.45,-.77),(-.10,.90,-.42)),(.10,.35,-.93),-34,-40,-6,4,[.67,.30,.14,0,-.24,.15,30,0,0],0,('胸',(.94,.02,.34),(.95,.10,.28))),
 (.108,('腕',(-.28,.62,-.73),(.10,.86,-.50)),(.28,-.05,-.96),-40,-47,-10,6,[.65,.27,.14,0,-.30,.15,44,0,0],0,('胸',(.96,.10,.26),(.97,.12,.20))),
 (.128,('腕',(-.55,.55,-.63),(-.25,.90,-.35)),(.05,.25,-.97),-12,-48,4,3,[.58,.04,.14,0,.02,.14,10,0,.12],0,('胸',(.88,-.10,.46),(.70,.20,.68))),
 (.148,('腕',(-.72,.55,.42),(-.25,.90,.35)),(-.10,.90,-.42),16,-38,20,-2,[.50,-.24,.14,40,.38,.14,0,0,.06],0,('胸',(.80,-.35,.48),(.35,.15,.92))),
 (.166,('腕',(-.38,.22,.90),(-.10,.15,.98)),(.04,.42,.90),34,-14,32,-5,[.45,-.42,.14,52,.47,.15,0,0,0],0,('胸',(.80,-.50,.10),(.40,-.10,.91))),
 (.184,('腕',(-.02,-.22,.98),(.22,-.34,.91)),(.42,-.30,.86),44,4,40,-7,[.42,-.56,.14,54,.48,.15,0,0,0],0,('胸',(.86,-.35,-.30),(.75,-.20,.55))),
 (.200,('腕',(.16,-.42,.89),(.52,-.58,.63)),(.88,-.42,.22),52,16,44,-8,[.405,-.66,.14,54,.475,.15,0,0,0],0,('胸',(.90,-.12,-.40),(.92,.0,.10))),
 (.250,('腕',(.22,-.50,.84),(.66,-.60,.45)),(.93,-.12,-.35),56,24,46,-8,[.39,-.74,.14,53,.47,.15,0,0,0],0,('胸',(.90,.10,-.42),(.95,.22,-.15))),
 (.400,('腕',(.24,-.50,.83),(.68,-.58,.44)),(.92,-.02,-.39),56,25,48,-8,[.39,-.735,.14,53,.465,.15,0,0,0],0,('胸',(.90,.06,-.42),(.95,.16,-.15))),
 (.560,('腕',(.24,-.50,.83),(.68,-.58,.44)),(.92,-.02,-.39),55,25,47,-8,[.395,-.73,.14,53,.465,.15,0,0,0],0,('胸',(.90,.04,-.42),(.95,.14,-.15)))])
M['k2']=dict(hit=.132,kao=1,hz=1,k=[   # 両手の切り上げ(左下→右上)。前の低い形のまま 両手を左の腰へ → 左足を踏みこみながら 突き上げる → 左足前・右足は後ろで まっすぐ・剣は右の上後ろ(お手本: ルキナ・アイクの横強。34章)
 (.030,(.30,.50,.08),(.66,-.22,-.72),50,34,42,6,[.42,-.50,.15,56,.42,.15,8,.01,0],0,(.40,.72,-.02)),
 (.068,(.34,.44,.12),(.80,-.30,-.52),48,38,43,8,[.42,-.24,.15,44,.28,.15,30,.05,0],1,(.36,.66,.08)),
 (.098,(.30,.48,.26),(.86,-.36,.10),30,30,38,6,[.43,.10,.15,8,-.06,.15,34,.07,0],1,(.36,.66,.10)),
 (.118,(.16,.64,.46),(.55,-.16,.82),10,18,28,3,[.46,.38,.15,0,-.36,.14,50,.04,0],1,(.36,.66,.10)),
 (.132,(.00,.84,.48),(.08,.12,.99),-6,6,20,0,[.47,.45,.15,0,-.50,.14,52,0,0],1,(.36,.66,.10)),
 (.146,(-.15,1.00,.39),(-.46,.50,.73),-22,-8,12,-3,[.475,.45,.15,0,-.60,.14,53,0,0],1,(.36,.66,.10)),
 (.165,(-.30,1.13,.23),(-.72,.66,.20),-36,-20,8,-6,[.47,.445,.15,0,-.67,.14,53,0,0],1,(.36,.66,.10)),
 (.215,(-.40,1.18,.10),(-.74,.60,-.30),-46,-30,10,-9,[.455,.44,.15,0,-.72,.14,53,0,0],1,(.36,.66,.10)),
 (.360,(-.40,1.15,.08),(-.74,.55,-.38),-46,-30,16,-9,[.45,.435,.15,0,-.725,.14,52,0,0],1,(.36,.66,.10)),
 (.520,(-.40,1.14,.08),(-.74,.55,-.38),-46,-30,17,-9,[.45,.435,.15,0,-.725,.14,52,0,0],1,(.36,.66,.10))])
A=lambda a,r,y:(r*np.sin(np.radians(a)),y,r*np.cos(np.radians(a))); B=lambda a,y:(np.cos(np.arcsin(y))*np.sin(np.radians(a)),y,np.cos(np.arcsin(y))*np.cos(np.radians(a)))
# 回転の進み方(腰の世界での向き): ため → 一気に → 振りぬく前に腰が止まる。ゲームの main.js も同じ表(SPC)を読む
SPT=[0,.045,.08,.11,.14,.165,.19,.215,.235];SPV=[0,.035,.155,.375,.625,.815,.945,.992,1.];SPF=PI_(SPT,SPV)
M['k3']=dict(kc=.216,hz=1,pr=((.20,None),(.25,(-.1,-.45,-.9))),hit=.212,spin=(0,.235),k=[   # 回転斬り: 腰が先に回り, 胸・腕・剣は その場に残って おくれる(ため)。腰が止まる所で 上半身が追いこし, 上から右下へ 一気に叩き切る
 (.030,A(-90,.40,1.18),B(-112,.36),-54,-10,8,-8,[.50,.30,.14,18,-.34,.16,48],0,('胸',(.90,-.20,.38),(.80,.10,.58))),
 (.080,A(-40,.39,1.22),B(-44,.40),-44,30,10,-4,[.47,.12,.14,26,-.06,.16,30],0,('胸',(.93,-.08,.30),(.86,.12,.48))),
 (.110,A(18,.35,1.34),B(42,.42),-26,48,2,2,[.62,.04,.12,30,-.02,.13,34],0,('胸',(.95,.05,.05),(.92,.18,.30))),
 (.140,A(56,.32,1.46),B(96,.46),-14,50,-8,4,[.73,.13,.12,30,-.11,.13,44],0,('胸',(.96,.08,-.10),(.94,.22,.20))),
 (.165,A(70,.33,1.50),B(112,.50),-14,48,-10,5,[.745,.23,.13,14,-.19,.14,48],0,('胸',(.96,.05,-.10),(.94,.20,.20))),
 (.190,A(42,.43,1.24),B(78,.36),-18,20,12,5,[.60,.36,.15,0,-.35,.17,38],0,('胸',(.94,-.05,.05),(.90,.05,.35))),
 (.203,A(6,.51,.98),B(24,.08),-22,-2,27,5,[.485,.41,.15,0,-.37,.175,38],0,('胸',(.92,-.05,.20),(.84,.05,.50))),
 (.215,A(-24,.53,.84),B(-30,-.12),-28,-16,36,5,[.44,.44,.15,0,-.48,.16,46],0,('胸',(.92,.0,.28),(.86,.12,.45))),
 (.236,A(-60,.50,.64),B(-66,-.30),-35,-35,46,6,[.39,.46,.15,0,-.62,.15,52],0,('胸',(.92,.08,.32),(.89,.24,.36))),
 (.265,A(-84,.45,.55),B(-70,-.05),-37,-47,48,7,[.375,.47,.15,0,-.73,.14,53],0,('胸',(.92,.14,.34),(.90,.30,.30))),
 (.320,A(-92,.44,.55),B(-64,.12),-38,-48,46,7,[.38,.47,.15,0,-.745,.14,53],0,('胸',(.92,.12,.34),(.90,.28,.32))),
 (.430,A(-88,.44,.57),B(-62,.12),-37,-44,43,6,[.39,.465,.15,0,-.745,.14,52],0,('胸',(.91,.06,.38),(.89,.22,.38))),
 (.640,A(-88,.44,.57),B(-62,.12),-36,-43,42,6,[.395,.46,.15,0,-.74,.14,52],0,('胸',(.91,.04,.38),(.89,.20,.40)))])
# 反撃(居合): 左の腰にためて 深く前へ → 横一文字に 切りぬける → 剣を右後ろへ伸ばした 低い形で止まる(27章)
M['ct']=dict(kc=.285,hit=.250,kao=1,hz=1,k=[   # お手本: ルキナ・マルス・ロイの反撃(32章)+大げさに(33章)。体を後ろへ引いて沈む(ため) → 左足を大きく踏みこみながら切る → 左足前・右足後ろ・剣は右の後ろで 長く止める(残心)
 (.055,('腕',(.32,-.62,.72),(.64,.46,-.42)),(.22,.62,-.75),40,32,20,5,[.50,-.12,.17,36,.50,.17,0,0,0],0,('柄',.13)),
 (.120,('腕',(.30,-.46,.84),(.80,.22,-.50)),(.26,.30,-.92),46,46,30,8,[.42,-.12,.18,44,.54,.17,0,0,0],0,('柄',.13)),
 (.155,('腕',(.24,-.42,.88),(.84,.16,-.40)),(.34,.18,-.92),34,48,34,7,[.45,-.40,.16,62,.20,.16,10,.0,0],0,('柄',.13)),
 (.185,('腕',(.14,-.36,.92),(.86,.08,-.22)),(.50,.06,-.86),10,49,38,5,[.47,.02,.15,20,-.12,.15,46,.13,0],0,('胸',(.42,-.80,.42),(-.40,.15,.90))),
 (.213,('腕',(.04,-.26,.97),(.50,.04,.86)),(.96,.02,-.10),-12,49,42,3,[.44,.42,.15,0,-.42,.14,58,.06,0],0,('胸',(.66,-.60,.40),(.10,.05,.99))),
 (.238,('腕',(-.10,-.16,.98),(.06,.04,.99)),(.42,.04,.90),-27,43,44,1,[.415,.49,.15,0,-.62,.14,57,0,0],0,('胸',(.82,-.30,.45),(.48,.15,.86))),
 (.256,('腕',(-.60,-.06,.80),(-.44,.06,.89)),(-.42,.12,.90),-40,24,44,-3,[.40,.485,.15,0,-.70,.14,55,0,0],0,('胸',(.90,-.08,.43),(.74,.26,.62))),
 (.274,('腕',(-.96,.04,.26),(-.90,.12,.42)),(-.92,.22,.32),-49,8,42,-6,[.385,.48,.15,0,-.745,.14,54,0,0],0,('胸',(.92,.08,.40),(.86,.32,.40))),
 (.318,('腕',(-.76,.22,-.61),(-.83,.30,-.47)),(-.80,.46,-.40),-57,-10,40,-10,[.38,.475,.15,0,-.775,.14,53,0,0],0,('胸',(.91,.18,.37),(.90,.36,.26))),
 (.400,('腕',(-.64,.14,-.76),(-.70,.20,-.68)),(-.70,.30,-.65),-59,-18,45,-11,[.375,.47,.15,0,-.785,.14,53,0,0],0,('胸',(.92,.16,.36),(.91,.34,.24))),
 (.560,('腕',(-.63,-.10,-.77),(-.69,-.06,-.72)),(-.70,.02,-.71),-58,-18,48,-10,[.38,.465,.15,0,-.785,.14,53,0,0],0,('胸',(.91,.08,.41),(.88,.30,.37))),
 (.900,('腕',(-.63,-.16,-.76),(-.69,-.12,-.71)),(-.70,-.05,-.71),-57,-17,48,-10,[.385,.46,.15,0,-.78,.14,52,0,0],0,('胸',(.90,.04,.43),(.86,.28,.43)))])
# ため: 深くしゃがみ, 剣を右肩へ引きつける(刃は 後ろ上)。腕を下げたまま 刃を後ろへ向けると 逆手に見えるので しない(27章)
M['tame']=dict(jin=1,hit=.07,k=[
 (.04,(-.24,.92,.20),(-.12,.90,-.42),-24,-12,20,3,[.52,.30,.15,0,-.28,.16,44],0,(.24,.90,.36)),
 (.12,(-.25,.73,.20),(-.12,.88,-.46),-36,-20,38,5,[.38,.42,.16,0,-.43,.17,64],1,(.18,.74,.40)),
 (.34,(-.25,.68,.20),(-.12,.87,-.48),-40,-22,42,5,[.34,.44,.16,0,-.45,.17,64],1,(.16,.70,.40)),
 (.80,(-.25,.68,.20),(-.12,.87,-.48),-40,-22,42,5,[.34,.44,.16,0,-.45,.17,64],1,(.16,.70,.40))])
# とび上がって 両手で 頭の上へ かかげる(大技)。右肩から そのまま上へ
M['imU']=dict(jin=1,hit=.10,hop=(0,9),k=[
 (.04,(-.23,1.02,.20),(-.12,.86,-.50),-30,-14,20,3,[.70,.10,.12,0,-.12,.14,40],1,(.10,1.30,.20)),
 (.12,(-.16,1.26,.16),(-.08,.86,-.50),-18,-7,0,2,[.72,.10,.12,20,-.12,.14,50],1,(.10,1.30,.20)),
 (.22,(-.05,1.42,.12),(-.03,.72,-.69),-9,-3,-14,0,[.74,.10,.12,30,-.12,.14,60],1,(.10,1.30,.20)),
 (.36,(-.01,1.42,.09),(.0,.57,-.82),-6,-2,-21,0,[.74,.10,.12,30,-.12,.14,60],1,(.10,1.30,.20)),
 (1.3,(-.01,1.42,.09),(.0,.57,-.82),-6,-2,-21,0,[.74,.10,.12,30,-.12,.14,60],1,(.10,1.30,.20))])
def arm(S,H,pole,Lup):
    d=H-S;D=np.linalg.norm(d);mx=(LU+LF)*.985;over=max(0,D-mx);D=min(D,mx);u=N(d);c=(LU*LU+D*D-LF*LF)/(2*LU*D);a=np.arccos(np.clip(c,-1,1))
    p=pole-pole@u*u;p=N(p);el=S+u*np.cos(a)*LU+p*np.sin(a)*LU;h=S+u*D;U=N(el-S);F=N(h-el);z=F-F@U*U;z=N(z) if np.linalg.norm(z)>1e-4 else N(np.cross([1,0,0],-U));y=-U;x=np.cross(y,z)
    La=R.from_matrix(np.stack([x,y,z],1));be=np.degrees(np.arccos(np.clip(U@F,-1,1)));return La,La*R.from_euler('X',-be,degrees=True),h,over
def hineri(SR,el,h,z):   # 前腕のひねり: 0=ふつう(親指がわ=ひじの曲がる方), 80をこえると 人には できない
    f=N(h-el);u=N(el-SR);b=z-z@f*f;fl=-(u-u@f*f);k=np.linalg.norm(b)
    if k<.12 or np.linalg.norm(fl)<.08: return 0,k
    return np.degrees(np.arccos(np.clip(N(b)@N(fl),-1,1))),k
def hiji(SR,H,Lu,z,pc,pu,prev=None):
    d=N(H-SR);a=N(np.cross(d,[.02,1,.03]));b=np.cross(d,a);best=None
    for q in range(0,360,6):
        p=a*np.cos(np.radians(q))+b*np.sin(np.radians(q));La,Lf,h,ov=arm(SR,H,p,Lu);el=SR+La.apply([0,-LU,0]);tw,k=hineri(SR,el,h,z);c=max(0,tw-62)*3*min(1,k*2)
        t=Lu.inv().apply(N(el-SR))                       # 体から見た 上腕の向き x+=左 z+=前
        c+=max(0,-t[2]-.55)*300+max(0,t[0]-.62)*300+max(0,t[1]-.75)*200+np.degrees(np.arccos(np.clip(Lu.inv().apply(p)@N([-.45,-.85,.2]),-1,1)))*.55
        for w in (el,(el+h)/2,h*.8+el*.2):               # 胴に めりこまない
            ax=pu-pc;s_=np.clip((w-pc)@ax/(ax@ax),-.6,1);v=Lu.inv().apply(w-(pc+ax*s_));c+=max(0,1-np.hypot(v[0]/.135,v[2]/.115))*160
        if prev is not None: c+=np.degrees(np.arccos(np.clip(p@prev,-1,1)))*.25
        if best is None or c<best[0]: best=(c,p,tw)
    return best[1],best[2]
def leg(H,F,yk=0):
    d=F-H;D=min(np.linalg.norm(d),(TH+SH)*.99);u=N(d);a=np.arccos(np.clip((TH*TH+D*D-SH*SH)/(2*TH*D),-1,1));p=np.array([np.sin(yk),0,np.cos(yk)]);p=N(p-p@u*u);K=H+u*np.cos(a)*TH+p*np.sin(a)*TH;U=N(K-H);S=N(H+u*D-K);z=-(S-S@U*U);z=N(z);y=-U
    L=R.from_matrix(np.stack([np.cross(y,z),y,z],1));return L,np.degrees(np.arccos(np.clip(U@S,-1,1)))
def frame(b,e): z=N(b);y=N(e-e@z*z);return R.from_matrix(np.stack([np.cross(y,z),y,z],1))
def twist(q): v=q.as_quat();return 2*np.degrees(np.arctan2(v[1],v[3]))
LP=eval(__import__('os').environ.get('LP',"{'k2':[0,-1,.3]}"))   # 両手の時の 左ひじの向き(胸から見て)
def karada(k,n='armR'):   # 体のひねりから 肩の場所
    hy,cy,pt,rl=k[3:7];Lh=E([pt*.42,hy,rl*.4]);Lc=Lh*E([pt*.26,cy*.5,rl*.3]);Lu=Lc*E([pt*.32,cy*.5,rl*.3]);return np.array([0,k[7][0]+.070,0.])+Lh.apply(REST['chest'])+Lc.apply(REST['up'])+Lu.apply(REST[n]),Lu
for m in M.values():   # ('腕',上腕,前腕) → にぎりの場所
    if not any(isinstance(x[0],str) for k in m['k'] for x in (k[1],k[9]) if x): continue
    P_=[];K_=[]
    for k in m['k']:
        if not isinstance(k[1][0],str): K_.append(k);continue
        u,f,z=N(k[1][1]),N(k[1][2]),N(k[2]);G=karada(k)[0]+u*LU+f*LF+N(f-f@z*z)*.062+z*.012;P_.append(u-f);K_.append((k[0],tuple(G))+k[2:]);print('腕',k[0],'ひじの角%.0f'%np.degrees(np.arccos(np.clip(-u@f,-1,1))),'前腕と剣%.0f'%np.degrees(np.arccos(np.clip(f@z,-1,1))),'にぎり',G.round(2))
    Q_=[]
    for i,k in enumerate(K_):   # 左腕
        l=k[9]
        if not l or not isinstance(l[0],str): continue
        S_,Lu_=karada(k,'armL')
        if l[0]=='柄': P=np.array(k[1])-N(k[2])*l[1]+np.array([.03,-.03,0]);pl=Lu_.apply(N([.75,-.60,.10]))
        else: u,f=Lu_.apply(N(l[1])),Lu_.apply(N(l[2]));P=S_+u*LU+f*LF;pl=u-f*.98
        P=P-np.array([0,k[7][0]-.70,0]);K_[i]=k[:9]+(tuple(P),);Q_.append((k[0],N(pl)));print('左',k[0],'肩から手 %.2f'%np.linalg.norm(P+np.array([0,k[7][0]-.70,0])-S_),'(とどくのは %.2f)'%((LU+LF)*.985))
    if len(Q_)>1: m['pll']=PI_([q[0] for q in Q_],np.array([q[1] for q in Q_]),axis=0)
    m['k']=K_
    if P_: m['pl']=PI_([k[0] for k in K_],np.array([N(p) for p in P_]),axis=0)
OUT={};SLN={}
for nm,m in M.items():
    K=m['k'];T=np.array([k[0] for k in K]);col=lambda f:PI_(T,np.array([f(k) for k in K],float),axis=0)
    g,b=col(lambda k:k[1]),col(lambda k:N(k[2]));bd=col(lambda k:k[3:7]);tw=col(lambda k:k[8]);F=[k for k in K if k[7]];f2=PI_([k[0] for k in F],np.array([k[7] for k in F],float),axis=0)
    la=[k for k in K if k[9]];lp=PI_([k[0] for k in la],np.array([k[9] for k in la],float),axis=0) if len(la)>1 else None
    s0,s1=m.get('spin',(0,0));th=lambda t:0 if not s1 else -360*float(SPF(np.clip(t,s0,s1))); Y=lambda t:R.from_euler('Y',th(t),degrees=True)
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
        PR=Lu.apply([-.8,-.55,-.2])
        if m.get('pr'):
            (t0,p0),(t1,p1)=m['pr'];u_=np.clip((t-t0)/max(t1-t0,1e-6),0,1);PR=N((PR if p0 is None else N(p0))*(1-u_)+N(p1)*u_)
        if m.get('pl'): PR=N(m['pl'](t))
        if m.get('jin') and t<m.get('je',9): PR,tw_=hiji(SR,G,Lu,z,pc,pu,prevE.get('pr'));prevE['pr']=PR;print('  ',nm,t,'ひねり%.0f'%tw_,'体から見たひじ',Lu.inv().apply(PR).round(1))
        # 刃の向き: 速い時は動く向き, おそい時は手首が楽な向き
        tf=min(fast,key=lambda q:abs(q-t)) if fast else None;w=np.clip((es[t][1]-1.2)/2.0,0,1);best=None
        for a in range(0,360,10):
            r0=N(np.cross([0.31,.9,.2],z));e=R.from_rotvec(z*np.radians(a)).apply(r0);Lw=frame(z,e);La,Lf,h,ov=arm(SR,G-Lw.apply(OFF),PR,Lu);rel=Lf.inv()*Lw*E([-55,0,0]);cost=np.degrees(rel.magnitude())*.6
            cost+=w*140*(1-abs(e@es[t][0])) 
            if 'e' in prevE: cost+=min(90,np.degrees((prevE['e'].inv()*Lw).magnitude()))*(4 if t>m.get('kc',9) else .35)
            if m.get('fl') and 'e' in prevE and e@prevE['e'].apply([0,1,0])<.5: cost+=300
            if best is None or cost<best[0]: best=(cost,Lw,La,Lf,h,ov,e)
        _,Lw,La,Lf,h,ov,e=best
        if m.get('fl') and not rows: e=-e;Lw=frame(z,e);La,Lf,h,ov=arm(SR,G-Lw.apply(OFF),PR,Lu)
        if w>.6:
            q=es[t][0]*np.sign(e@es[t][0]);Lw=frame(z,q);La,Lf,h,ov=arm(SR,G-Lw.apply(OFF),PR,Lu)
        prevE['e']=Lw
        if ov>.02: warn=max(warn,ov);pf.append((t,'右',round(ov,2)))
        hd=Lf.inv()*Lw;tt=twist(hd);tt=(tt+180)%360-180;tt-=360*np.round((tt-prevE.get('tt',tt))/360) if nm not in('k2','k3') else 0;prevE['tt']=tt;Lf2=Lf*R.from_euler('Y',tt*.6,degrees=True);o={}
        o['hips'],o['chest'],o['up']=[Lh.as_euler('XYZ',degrees=True),(Lh.inv()*Lc).as_euler('XYZ',degrees=True),(Lc.inv()*Lu).as_euler('XYZ',degrees=True)];o['head']=[-pt*.62,-float(np.clip((hy+cy)*.9,-62,62)) if m.get('kao') else 0,-rl*.4]
        o['armR']=(Lu.inv()*La).as_euler('XYZ',degrees=True);o['foreR']=(La.inv()*Lf2).as_euler('XYZ',degrees=True);o['handR']=(Lf2.inv()*Lw).as_euler('XYZ',degrees=True)
        # 左手: 両手の時は 柄の下。片手の時は つりあいを取る場所
        k2=float(np.clip(tw(t),0,1));GL=G-z*.105;bl=None
        for a in range(0,360,15):
            r0=N(np.cross([0.31,.9,.2],z));Lq=frame(z,R.from_rotvec(z*np.radians(a)).apply(r0));A2,F_,h2,ov2=arm(SL_,GL-Lq.apply(OFF*[-1,1,1]),Lu.apply(LP.get(nm,[.8,-.55,-.2])),Lu);c=np.degrees((F_.inv()*Lq*E([-55,0,0])).magnitude())+ov2*400+(min(90,np.degrees((prevE['l'].inv()*Lq).magnitude()))*.4 if 'l' in prevE else 0)
            if bl is None or c<bl[0]: bl=(c,Lq,A2,F_,ov2)
        if k2>.5:
            prevE['l']=bl[1]
            if bl[4]>.03: pf.append((t,'左',round(bl[4],2)))
        _,Lq,A2,F_,_=bl;tl=(twist(F_.inv()*Lq)+180)%360-180;F3=F_*R.from_euler('Y',tl*.6,degrees=True);two=[(Lu.inv()*A2),(A2.inv()*F3),(F3.inv()*Lq)]
        if lp is not None and k2<1:
            P=lp(np.clip(t,la[0][0],la[-1][0]))+[0,hj-.70,0];A3,F4,_,_=arm(SL_,P,Lu.apply([.75,-.3,-.6]) if not m.get('pll') else N(m['pll'](t)),Lu);one=[Lu.inv()*A3,A3.inv()*F4,R.identity()]
            from scipy.spatial.transform import Slerp
            two=[Slerp([0,1],R.concatenate([x,y]))(k2) for x,y in zip(one,two)]
        for n_,r in zip(('armL','foreL','handL'),two): o[n_]=r.as_euler('XYZ',degrees=True)
        fv=f2(np.clip(t,F[0][0],F[-1][0]))
        air=m.get('hop') and .05<t<m['hop'][1]-.01
        for S,i,sg in(('L',1,1),('R',4,-1)):
            hp=ph+Lh.apply(REST['leg'+S]);q=np.radians(max(0,fv[i+2]));ft=np.array([sg*fv[i+1],.115*np.cos(q)+.10*np.sin(q)+(fv[7 if S=='L' else 8] if len(fv)>7 else 0),fv[i]+.10*(1-np.cos(q))+.115*np.sin(q)])
            if air: ft=hp+np.array([0,-.46 if S=='R' else -.40,-.26 if S=='R' else .10])
            Lg,be=leg(hp,ft,np.radians(hy*np.interp(fv[i],[-.4,.1],[.75,.25])) if m.get('hz') else 0);o['leg'+S]=(Lh.inv()*Lg).as_euler('XYZ',degrees=True);o['shin'+S]=[be,0,0]
        ob={n_:[round(float(x),1)+0. for x in v] for n_,v in o.items()};ob['M']=[0,0];ob['R']=0;ob['H2']=round(k2,2)
        if not air: ob['F2']=[round(float(x),3) for x in fv]
        kk=[k for k in K if abs(k[0]-t)<1e-6]
        if rows and kk and any(k[1:]==kk[0][1:] and k[0]<t for k in K): ob=dict(next(o_ for t_,o_ in rows if any(abs(k[0]-t_)<1e-3 and k[1:]==kk[0][1:] for k in K)))   # 同じ形で止まる所は 同じ角度
        rows.append([round(float(t),3),ob])
    if nm not in('tame','imU'): rows[-1][1]=dict(rows[-1][1]);rows[-1][1]['B']=.7 if nm=='k4' else .5
    if nm=='k3':
        q=np.arange(0,.33,.004);hw=np.array([th(t)+bd(np.clip(t,T[0],T[-1]))[0] for t in q]);cw=hw+np.array([bd(np.clip(t,T[0],T[-1]))[1] for t in q]);gw=np.unwrap(np.radians([th(t)+np.degrees(np.arctan2(g(np.clip(t,T[0],1))[0],g(np.clip(t,T[0],1))[2])) for t in q]));tp=[Y(t).apply(g(np.clip(t,T[0],1))+N(b(np.clip(t,T[0],1)))*1.0) for t in q];ts_=np.linalg.norm(np.diff(tp,axis=0),axis=1)/.004
        for nn,v in(('腰',-np.diff(hw)/.004),('胸',-np.diff(cw)/.004),('手',-np.diff(np.degrees(gw))/.004),('剣先m/s',ts_)):k_=int(np.argmax(v));print(nn,'一番速い時刻',round(float(q[k_]),3),'速さ',round(float(v[k_])),'| .02ごと',v[::5].round().astype(int).tolist())
    OUT[nm]=rows;print(nm,'キー',len(rows),'光の面',SLN[nm],'手がとどかない所',pf)
MAE=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'ken_mae.json')))   # 前の型
for _,o_ in MAE['k4']:   # 4段目: 背中の そりすぎを 人の範囲に
    for n_ in('chest','up','head'):
        if o_['chest'][0]<0 or n_!='chest' and o_['up'][0]<0: o_[n_][0]=round(o_[n_][0]*.6,1)
for t_,o_ in MAE['k4']:   # 4段目: 着地で 体を折りすぎない
    if t_>.3: o_['hips'][0]=round(o_['hips'][0]*.78,1)
CTOUT={k:OUT[k] for k in('ct','tame','imU')}
OUT={'k1':OUT['k1'],'k2':OUT['k2'],'k3':OUT['k3'],'k4':MAE['k4'][1:]}   # 4段目: 最初のキーを外し, 回転斬りの勢いから そのまま振りかぶる
# 4段目(両手): 体と足は 前の型のまま。両手の通り道だけ 作り直す(24・26章)。頭の上に両手 → ひじを伸ばしながら 前へ落とす → 地面すれすれの前で止める
K4=[(.10,(-.035,.62,-.085),(.25,-.30,-.92)),(.215,(-.035,.62,-.085),(.22,-.34,-.92)),(.24,(-.02,.71,.04),(.05,.30,-.95)),(.268,(-.05,.64,.33),(.03,.97,.10)),(.292,(.02,.42,.64),(.0,.30,.95)),
 (.314,(.07,.10,.72),(.12,-.38,.92)),(.345,(.22,-.09,.66),(.36,-.34,.87)),(.40,(.26,-.11,.60),(.56,-.32,.76)),(.47,(.27,-.10,.58),(.62,-.30,.72)),(.62,(.10,.03,.50),(.36,-.32,.87)),(.71,(.10,.03,.50),(.36,-.32,.87)),(.79,(.10,.03,.50),(.36,-.32,.87)),(.98,(.10,.03,.50),(.36,-.32,.87))]
F4T=[.10,.185,.215,.292,.314,.345,.47,.62,.98];F4=PI_(F4T,np.array([[.42,.46,.15,0,-.74,.14,52,0,0],[.44,.12,.14,0,-.24,.16,38,0,0],[.44,.12,.14,0,-.24,.16,38,0,0],[.46,-.46,.14,46,.40,.15,0,0,0],[.41,-.62,.14,52,.46,.15,0,0,0],[.385,-.74,.14,54,.47,.15,0,0,0],[.385,-.75,.14,53,.47,.15,0,0,0],[.44,-.66,.14,48,.43,.15,0,0,0],[.45,-.64,.14,46,.42,.15,0,0,0]],float),axis=0)
def yon(K4,tb=lambda t:t,last=.75,lw=None):
    from scipy.spatial.transform import Slerp
    B=MAE['k4'][1:];BT=np.array([k[0] for k in B]);KT=np.array([k[0] for k in K4]);g=PI_(KT,np.array([k[1] for k in K4]),axis=0);b=PI_(KT,np.array([N(k[2]) for k in K4]),axis=0)
    q={n:Slerp(BT,R.concatenate([E(k[1][n]) for k in B])) for n in('hips','chest','up','head','legR','shinR','legL','shinL')};Mo=PI_(BT,np.array([k[1]['M'] for k in B],float),axis=0)
    ts=sorted(set([round(float(x),3) for x in KT]+[.228,.254,.28,.303,.33]));tip=lambda t:g(t)+N(b(t))*.6;rows=[];prev=None;pl=None;tp=None;ql=None;n=np.zeros(3)
    vel=lambda t:(tip(min(t+.002,KT[-1]))-tip(max(t-.002,.1)))/.004
    for t in np.arange(.27,.325,.002): n+=np.cross(N(b(t)),N(vel(t)))
    for t in ts:
        Lh=q['hips'](tb(t));Lc=Lh*q['chest'](tb(t));Lu=Lc*q['up'](tb(t));pu=Lh.apply(REST['chest'])+Lc.apply(REST['up']);SR,SL_=pu+Lu.apply(REST['armR']),pu+Lu.apply(REST['armL']);G=g(t);z=N(b(t));v=vel(t);v=v-v@z*z;sp=np.linalg.norm(v);ev=N(v) if sp>1e-6 else z
        w=np.clip((sp-1.2)/2,0,1);best=None;u_=np.clip((t-.235)/.05,0,1)*(1-np.clip((t-(last-.27))/.12,0,1));pr=N(Lu.apply([-.8,-.55,-.2])*(1-u_)+np.array([-.92,.34,-.1])*u_)   # 右ひじ: 切る時は 外から上へ(下に入ると 手首が裏返る)
        for a in range(0,360,10):
            e=R.from_rotvec(z*np.radians(a)).apply(N(np.cross([.31,.9,.2],z)));Lw=frame(z,e);La,Lf,h,ov=arm(SR,G-Lw.apply(OFF),pr,Lu);c=np.degrees((Lf.inv()*Lw*E([-55,0,0])).magnitude())*.6+w*140*(1-abs(e@ev))+(200 if prev and e@prev.apply([0,1,0])<0 else 0)+(min(90,np.degrees((prev.inv()*Lw).magnitude()))*(3 if t>.33 else .35) if prev else 0)
            if best is None or c<best[0]: best=(c,Lw,La,Lf,ov,e)
        _,Lw,La,Lf,ov,e=best
        if w>.6: Lw=frame(z,ev*np.sign((prev.apply([0,1,0]) if prev else e)@ev));La,Lf,h,ov=arm(SR,G-Lw.apply(OFF),pr,Lu)
        prev=Lw;tt=twist(Lf.inv()*Lw);tt-=360*np.round((tt-(tp if tp is not None else 0))/360);tp=tt;Lf2=Lf*R.from_euler('Y',tt*.6,degrees=True);GL=G-z*.105;bl=None
        for a in range(0,360,15):
            Lq=frame(z,R.from_rotvec(z*np.radians(a)).apply(N(np.cross([.31,.9,.2],z))));A2,F_,_,o2=arm(SL_,GL-Lq.apply(OFF*[-1,1,1]),Lu.apply([.8,-.55,-.2]) if lw is None else N(Lu.apply([.8,-.55,-.2])*(1-u_)+np.array(lw)*u_),Lu);c=np.degrees((F_.inv()*Lq*E([-55,0,0])).magnitude())+o2*400+(min(90,np.degrees((pl.inv()*Lq).magnitude()))*.4 if pl else 0)
            if bl is None or c<bl[0]: bl=(c,Lq,A2,F_,o2)
        _,Lq,A2,F_,o2=bl;pl=Lq;tl=twist(F_.inv()*Lq);tl-=360*np.round((tl-(ql if ql is not None else 0))/360);ql=tl;F3=F_*R.from_euler('Y',tl*.6,degrees=True);o={}
        for n_ in('hips','chest','up','head','legR','shinR','legL','shinL'): o[n_]=q[n_](tb(t))
        o.update(armR=Lu.inv()*La,foreR=La.inv()*Lf2,handR=Lf2.inv()*Lw,armL=Lu.inv()*A2,foreL=A2.inv()*F3,handL=F3.inv()*Lq);ob={n_:[round(float(x),1)+0. for x in r.as_euler('XYZ',degrees=True)] for n_,r in o.items()};ob.update(M=[round(float(x),2) for x in Mo(tb(t))],R=0,H2=1.0 if t<last else 0.0,F2=[round(float(x)+(float(Mo(tb(t))[1]) if i in(1,4) else 0),3) for i,x in enumerate(F4(tb(t)))]);ob.update(dict(armL=[-24,0,16],foreL=[-34,0,0],handL=[0,0,0]) if t>=last else {});rows.append([t,ob]);print('4段目',t,'右ののこり%.2f 左ののこり%.2f'%(ov,o2),'速さ%.0f'%sp)
    rows[-1][1]['B']=.7;return rows,[round(float(x),3) for x in N(n)]
OUT['k4'],SLN['k4']=yon(K4);print('4段目 光の面',SLN['k4'])
# 大技の切り下ろし: 剣は まっすぐ前。巨大な剣が消えるまで 低い形のまま動かない
LWP=eval(__import__('os').environ.get('LWP','(.8,.25,-.2)'))
KI=[K4[1],K4[2],K4[3],(.292,(.02,.42,.64),(.0,.30,.95)),(.314,(.04,.10,.72),(.02,-.30,.95)),(.345,(.09,-.08,.70),(.03,-.17,.98)),(.47,(.11,-.09,.68),(.03,-.16,.98)),(1.80,(.11,-.08,.68),(.03,-.15,.98)),(1.98,(.10,.03,.52),(.20,-.30,.93)),(2.05,(.10,.03,.52),(.30,-.32,.90)),(2.20,(.10,.03,.52),(.20,-.30,.93))]
K_,_=yon(KI,lambda t:t if t<.47 else .47 if t<1.80 else min(.62,.47+.15*(t-1.80)/.18),2.0,LWP);OUT4=[[round(t-.185,3),o] for t,o in K_ if t>=.215]
OUT={'k1':OUT['k1'],'k2':OUT['k2'],'k3':OUT['k3'],'k4':OUT['k4'],'ct':CTOUT['ct'],'tame':CTOUT['tame'],'imU':CTOUT['imU'],'imC':OUT4}

src=open('/home/claude/game/js/motion.js').read();i=src.index('const CUT={');j=src.index('\n',src.index('k4:[[',i));j=src.index('}',src.rfind(']]',i,src.index('\nfor(const n in CUT)')))+1
fmt=lambda ob:'{'+','.join(f"{k}:{json.dumps(v,separators=(',',':'))}" for k,v in ob.items())+'}'
new='const CUT={'+',\n'.join(nm+':['+','.join(f'[{t},{fmt(o)}]' for t,o in OUT[nm])+']' for nm in OUT)+'}'
src=src[:i]+new+src[j:]
sl=json.loads(re.search(r'export const SL=(\{.*?\});',src).group(1));sl.update(SLN);spc=[round(float(SPF(x)),4) for x in np.linspace(0,SPT[-1],25)];src=re.sub(r'export const KSP=\[.*?\];\n','',src);src=re.sub(r'export const SL=\{.*?\};',lambda _:'export const SL='+json.dumps(sl,separators=(',',':'))+';\nexport const KSP='+json.dumps(spc)+';\n',src);open('/home/claude/game/js/motion.js','w').write(src)
