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
M['k2']=dict(hit=.130,k=[   # 踏みこんだまま 腰のひねりで 左下→右上へ斬り上げ
 (.03, (.28,.64,-.04),(.66,-.25,-.71),66,30,42,6,[.46,-.40,.15,44,.38,.15,0],0,(.44,.80,-.20)),
 (.075,(.30,.54,.10),(.86,-.42,-.28),50,24,46,8,[.41,-.41,.15,44,.42,.15,0],0,(.40,.70,-.10)),
 (.105,(.27,.62,.34),(.78,-.34,.52),22,10,34,4,[.44,-.41,.15,44,.43,.15,0],0,(.44,.80,-.10)),
 (.13, (.06,.88,.50),(.16,.04,.99),-6,-4,16,0,[.51,-.40,.15,42,.43,.15,0],0,(.46,.92,-.14)),
 (.148,(-.18,1.10,.42),(-.44,.42,.79),-26,-14,3,-4,[.56,-.39,.15,40,.43,.15,0],0,(.42,.94,-.24)),
 (.175,(-.36,1.24,.20),(-.80,.55,.23),-42,-22,-5,-7,[.585,-.38,.15,40,.43,.15,0],0,(.36,.92,-.30)),
 (.23, (-.41,1.26,.05),(-.88,.42,-.22),-50,-28,-8,-9,[.59,-.38,.15,40,.43,.15,0],0,(.32,.90,-.30)),
 (.36, (-.40,1.24,.05),(-.88,.40,-.26),-48,-26,-6,-8,[.58,-.38,.15,38,.43,.15,0],0,(.32,.90,-.28)),
 (.52, (-.40,1.24,.05),(-.88,.40,-.26),-48,-26,-6,-8,[.58,-.38,.15,38,.43,.15,0],0,(.32,.90,-.28))])
A=lambda a,r,y:(r*np.sin(np.radians(a)),y,r*np.cos(np.radians(a))); B=lambda a,y:(np.cos(np.arcsin(y))*np.sin(np.radians(a)),y,np.cos(np.arcsin(y))*np.cos(np.radians(a)))
M['k3']=dict(hit=.162,spin=(0,.205),k=[   # 回転斬り: 右上の剣ごと右回りに360度, 剣は遅れてついてきて 上から前へ斬り落とし, 右下の後ろへ抜ける
 (.035,A(-94,.40,1.20),B(-116,.38),-52,-28,-2,-8,[.56,-.28,.14,38,.28,.15,0],0,(.36,.92,-.26)),
 (.085,A(-60,.42,1.26),B(-72,.46),-30,-20,4,-6,[.60,-.08,.13,28,.10,.13,18],0,(.44,.98,-.14)),
 (.13, A(-20,.46,1.18),B(-20,.32),-12,-6,16,0,[.56,.18,.13,12,-.16,.14,30],0,(.47,.95,-.20)),
 (.162,A(-26,.52,.88),B(-34,-.12),-16,-10,34,4,[.46,.40,.15,0,-.38,.17,36],0,(.46,.92,-.24)),
 (.185,A(-50,.50,.66),B(-82,-.34),-32,-22,42,6,[.41,.43,.15,0,-.41,.18,38],0,(.42,.90,-.30)),
 (.22, A(-78,.45,.55),B(-126,-.32),-46,-30,41,6,[.40,.44,.15,0,-.41,.19,36],0,(.38,.84,.02)),
 (.29, A(-84,.43,.55),B(-142,-.22),-50,-32,37,6,[.415,.44,.15,0,-.41,.19,34],0,(.34,.80,.16)),
 (.40, A(-82,.43,.56),B(-138,-.24),-47,-30,34,6,[.43,.43,.15,0,-.41,.19,32],0,(.34,.80,.16)),
 (.60, A(-82,.43,.56),B(-138,-.24),-47,-30,34,6,[.43,.43,.15,0,-.41,.19,32],0,(.34,.80,.16))])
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
MAE=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'ken_mae.json')))   # 前の型
OUT={'k1':MAE['k1'],'k2':OUT['k2'],'k3':OUT['k3'],'k4':MAE['k4'][1:]}   # 4段目: 最初のキーを外し, 回転斬りの勢いから そのまま振りかぶる
SLN.update(k1=[0.705,0.702,0.1],k4=[0.895,0.431,0.114])
src=open('/home/claude/game/js/motion.js').read();i=src.index('const CUT={');j=src.index('\n',src.index('k4:[[',i));j=src.index('}',src.rfind(']]',i,src.index('\nfor(const n in CUT)')))+1
fmt=lambda ob:'{'+','.join(f"{k}:{json.dumps(v,separators=(',',':'))}" for k,v in ob.items())+'}'
new='const CUT={'+',\n'.join(nm+':['+','.join(f'[{t},{fmt(o)}]' for t,o in OUT[nm])+']' for nm in OUT)+'}'
src=src[:i]+new+src[j:]
sl=json.loads(re.search(r'export const SL=(\{.*?\});',src).group(1));sl.update(SLN);src=re.sub(r'export const SL=\{.*?\};',lambda _:'export const SL='+json.dumps(sl,separators=(',',':'))+';',src);open('/home/claude/game/js/motion.js','w').write(src)
