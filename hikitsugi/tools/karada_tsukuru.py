# やられ・吹き飛び・倒れる・起き上がり・癒し・負け を作る: 体のかたむき・腰の場所・両手・両足・剣 を 時刻ごとに書くと, 全身の関節を計算して motion.js の表(ZW)を書く。 python3 karada_tsukuru.py [-n 書かない]
# 座標(m): 前=+z 左=+x 上=+y 床=0。 q=(たおれ +前 -後ろ, 腰の高さ, 腰の前後, 腰の左右) b=(腰のひねり, 腰の横, 背中の曲げ, 背中のひねり, 背中の横, 頭の曲げ, 頭のひねり)
# L=左手 ('w',手首の場所,ひじの向き) か ('b',上腕の向き,前腕の向き ※胸から見て)  R=右手 同じ + 剣の向き(wは世界, bは胸から見て)  FL/FR=(足首の場所, かかと上げ角, つま先の外, ひざの向き)
import numpy as np,re,json,sys
from scipy.spatial.transform import Rotation as R
from scipy.interpolate import PchipInterpolator as PI_
E=lambda v:R.from_euler('XYZ',v,degrees=True); N=lambda v:np.array(v,float)/max(1e-9,np.linalg.norm(v))
# 骨の 本当の初めの場所(_kihon.py で測った)。骨は まっすぐ下を向いていないので, その分を 直して使う
AP=dict(hips=[-.007,.8537,.042],chest=[-.007,1.0199,.042],up=[-.007,1.1287,.032],armR=[-.098,1.2071,.0087],foreR=[-.1854,1.0182,.0052],handR=[-.2677,.8083,.0157],armL=[.1225,1.2071,-.0105],foreL=[.1924,.9902,-.0175],handL=[.2257,.8118,-.0122],legL=[.0805,.7838,.042],shinL=[.0997,.4829,.021],footL=[.1347,.1155,-.0262],legR=[-.0875,.7838,.056],shinR=[-.098,.4829,.0385],footR=[-.1225,.1155,-.0105])
SP=dict(hips=[-.0035,.8293,.042],chest=[-.0035,.9762,.042],up=[-.0035,1.0776,.032],armR=[-.0787,1.1477,-.007],foreR=[-.1312,.9552,-.0017],handR=[-.2222,.768,.0052],armL=[.0857,1.1477,-.007],foreL=[.1382,.9552,-.0017],handL=[.2292,.768,.0052],legL=[.0647,.7628,.0402],shinL=[.0542,.4759,.028],footL=[.063,.1155,0],legR=[-.0717,.7628,.056],shinR=[-.07,.4759,.042],footR=[-.0787,.1155,.014])
def hone0(P,W):
    P={k:np.array(v) for k,v in P.items()};B=dict(W=W,REST=dict(chest=P['chest']-P['hips'],up=P['up']-P['chest'],legR=P['legR']-P['hips'],legL=P['legL']-P['hips'],armR=P['armR']-P['up'],armL=P['armL']-P['up']))
    for s in 'LR':
        for a,b,n in(('arm','fore','LU'),('fore','hand','LF'),('leg','shin','TH'),('shin','foot','SH')):
            d=P[b+s]-P[a+s];B[n+s]=np.linalg.norm(d);u=N(d);ax=np.cross(u,[0,-1,0]);B['A'+a+s]=R.from_rotvec(N(ax)*np.arccos(np.clip(-u[1],-1,1)))   # 初めの向き → まっすぐ下
    return B
A_=hone0(AP,(-.15,1.03));S_=hone0(SP,(-1.0,.52))
OFF=np.array([-.004,-.062,.012]);U=(0,1,.35)
def arm(S,H,pole,Lup,B,s):
    LU,LF=B['LU'+s],B['LF'+s];d=H-S;D=np.linalg.norm(d);mx=(LU+LF)*.985;over=max(0,D-mx);D=np.clip(D,.09,mx);u=N(d);c=(LU*LU+D*D-LF*LF)/(2*LU*D);a=np.arccos(np.clip(c,-1,1))
    p=N(pole-pole@u*u);el=S+u*np.cos(a)*LU+p*np.sin(a)*LU;h=S+u*D;U_=N(el-S);F=N(h-el);z=F-F@U_*U_;z=N(z) if np.linalg.norm(z)>1e-3 else N(np.cross(Lup.apply([1,0,0]),-U_));y=-U_;x=np.cross(y,z)
    La=R.from_matrix(np.stack([x,y,z],1));be=np.degrees(np.arccos(np.clip(U_@F,-1,1)));return La*B['Aarm'+s],La*R.from_euler('X',-be,degrees=True)*B['Afore'+s],h,over,el
def leg(H,F,pole,B,s):
    TH,SH=B['TH'+s],B['SH'+s];d=F-H;D0=np.linalg.norm(d);D=min(D0,(TH+SH)*.992);u=N(d);a=np.arccos(np.clip((TH*TH+D*D-SH*SH)/(2*TH*D),-1,1));p=N(pole-pole@u*u);K=H+u*np.cos(a)*TH+p*np.sin(a)*TH;U_=N(K-H);S=N(H+u*D-K);y=-U_;x=N(np.cross(p,u));z=np.cross(x,y)   # ひざの軸は いつも同じ向き(深くたたんでも ももが裏返らない)
    L=R.from_matrix(np.stack([np.cross(y,z),y,z],1));be=np.degrees(np.arccos(np.clip(U_@S,-1,1)));return L*B['Aleg'+s],L*E([be,0,0])*B['Ashin'+s],K,H+u*D,D0-D
def frame(b,e): z=N(b);y=N(e-e@z*z);return R.from_matrix(np.stack([np.cross(y,z),y,z],1))
def twist(q): v=q.as_quat();return 2*np.degrees(np.arctan2(v[1],v[3]))
def hone(k,B):
    th,hy,hz,hx=k['q'];y,r,bp,by,br,_,_=k['b'];G=R.from_euler('X',th,degrees=True);Lh=G*E([0,y,r]);Lc=Lh*E([bp*.5,by*.5,br*.5]);Lu=Lc*E([bp*.5,by*.5,br*.5]);ph=np.array([hx,hy,hz]);pc=ph+Lh.apply(B['REST']['chest']);pu=pc+Lc.apply(B['REST']['up']);return G,Lh,Lc,Lu,ph,pc,pu
def solve(nm,keys,B,dt=1/40,log=True):
    K=[]
    for k in keys: K.append({**(K[-1] if K else {}),**k})
    for k in K:   # すべて 世界の 手首の場所+ひじの向き に直す
        G,Lh,Lc,Lu,ph,pc,pu=hone(k,B)
        for s in 'LR':
            v=k[s]
            if v[0]=='b':
                u,f=Lu.apply(N(v[1])),Lu.apply(N(v[2]));S=pu+Lu.apply(B['REST']['arm'+s]);k['_'+s]=S+u*B['LU'+s]+f*B['LF'+s];k['_p'+s]=N(u-f*.98)
                if s=='R': k['_z']=N(Lu.apply(N(v[3])))
            else:
                k['_'+s]=np.array(v[1],float);k['_p'+s]=N(v[2])
                if s=='R': k['_z']=N(v[3])
    T=np.array([k['t'] for k in K]);I=lambda f:PI_(T,np.array([np.array(f(k),float).ravel() for k in K]),axis=0)
    q,b=I(lambda k:k['q']),I(lambda k:k['b']);h={s:I(lambda k:k['_'+s]) for s in 'LR'};p={s:I(lambda k:k['_p'+s]) for s in 'LR'};z=I(lambda k:k['_z']);F={s:I(lambda k:np.concatenate([k['F'+s][0],[k['F'+s][1],k['F'+s][2]],N(k['F'+s][3])])) for s in 'LR'}
    for s,tr in (K[0].get('TR') or {}).items(): F[s]=PI_([x[0] for x in tr],np.array([np.concatenate([x[1],[x[2],x[3]],N(x[4])]) for x in tr],float),axis=0)   # 足だけ 細かく書いた通り道
    ts=np.arange(T[0],T[-1]+1e-6,dt);ts=ts if abs(ts[-1]-T[-1])<.004 else np.append(ts,T[-1]);rows=[];pv=None;tp=None;low={}
    mk=lambda n,y,t:low.__setitem__(n,(round(float(y),3),round(float(t),2))) if y<low.get(n,(9,))[0] else None
    for t in ts:
        k=dict(q=q(t),b=b(t));G,Lh,Lc,Lu,ph,pc,pu=hone(k,B);o={};o['hips']=[0,k['b'][0],k['b'][1]];o['chest']=(Lh.inv()*Lc);o['up']=(Lc.inv()*Lu);o['head']=[k['b'][5],k['b'][6],0]
        SR,SL=pu+Lu.apply(B['REST']['armR']),pu+Lu.apply(B['REST']['armL'])
        A3,F4,hl,ov,el=arm(SL,h['L'](t),p['L'](t),Lu,B,'L');mk('左手とどかない',-ov,t);mk('左ひじ',el[1],t);mk('左手首',hl[1],t);o['armL'],o['foreL'],o['handL']=Lu.inv()*A3,A3.inv()*F4,R.identity()
        # 左手: 床の近くなら 手のひらを床へ
        if hl[1]<.16 and nm!='down':
            w=np.clip((.16-hl[1])/.08,0,1);from scipy.spatial.transform import Slerp
            fd=F4.apply([0,-1,0]);d=N([fd[0],0,fd[2]]) if np.hypot(fd[0],fd[2])>.1 else np.array([0,0,1.]);y=-d;up=np.array([0,1.,0]);x=np.cross(y,up);cand=[R.from_matrix(np.stack([np.cross(y,s*N(np.cross(up,y))),y,s*N(np.cross(up,y))],1)) for s in(1,-1)];tg=min(cand,key=lambda c:(F4.inv()*c).magnitude())
        z_=N(z(t));best=None;HR=h['R'](t)
        for w in B['W']:   # 剣(杖)の両はしが 床に入らない
            gy=HR[1]+.0
            if gy+z_[1]*w<.06: y_=np.clip((.06-gy)/w,-.98,.98);hr_=N([z_[0],0,z_[2]])*np.sqrt(1-y_*y_);z_=np.array([hr_[0],y_,hr_[2]])
        for a in range(0,360,8):   # 剣の柄のまわりの回し方: 手首が 一番らく
            e=R.from_rotvec(z_*np.radians(a)).apply(N(np.cross([.31,.9,.2] if abs(z_@N([.31,.9,.2]))<.95 else [1,0,0],z_)));Lw=frame(z_,e);La,Lf,hr,ov,er=arm(SR,HR,p['R'](t),Lu,B,'R');c=np.degrees((Lf.inv()*Lw*E([-55,0,0])).magnitude())*.6+(min(90,np.degrees((pv.inv()*Lw).magnitude()))*.9 if pv else 0)
            if best is None or c<best[0]: best=(c,Lw,La,Lf,hr,ov,er)
        _,Lw,La,Lf,hr,ov,er=best;pv=Lw;mk('右手とどかない',-ov,t);tt=twist(Lf.inv()*Lw);tt-=360*np.round((tt-(tp if tp is not None else 0))/360);tp=tt;Lf2=Lf*R.from_euler('Y',tt*.6,degrees=True);o['armR'],o['foreR'],o['handR']=Lu.inv()*La,La.inv()*Lf2,Lf2.inv()*Lw
        gp=hr+Lw.apply(OFF);mk('右手首',hr[1],t)
        for w in B['W']: mk('剣'+('先' if w==max(B['W']) else '尻'),(gp+z_*w)[1],t)
        for s in 'LR':
            f=F[s](t);H=ph+Lh.apply(B['REST']['leg'+s]);Lg,Ls,kn,an,ov=leg(H,f[:3],f[5:8],B,s);o['leg'+s]=Lh.inv()*Lg;o['shin'+s]=Lg.inv()*Ls;o['foot'+s]=Ls.inv()*R.from_euler('YX',[f[4]*(1 if s=='L' else -1),f[3]],degrees=True);mk(s+'ひざ',kn[1],t);mk(s+'足のこり',-ov,t);mk(s+'足首',an[1],t)
        for n,v in(('腰',ph),('胸',pu)): mk(n,v[1],t)
        rows.append((round(float(t),3),[int(round(x*10)) for n in ORD for x in (o[n].as_euler('XYZ',degrees=True) if hasattr(o[n],'as_euler') else o[n])]+[int(round(k['q'][0]*10))]+[int(round(x*1000)) for x in k['q'][1:]]))
    if log: print(nm,len(rows),{a:v for a,v in low.items() if not(a.endswith(('とどかない','のこり')) and v[0]>-.02)})
    return rows
ORD=['hips','chest','up','head','armL','foreL','handL','armR','foreR','handR','legL','shinL','footL','legR','shinR','footR']
exec(open('/home/claude/karada_kata.py').read())
if __name__=='__main__':
    OUT={};only=sys.argv[1:]
    for c,B,M in(('A',A_,MA),('S',S_,MS)): OUT[c]={n:solve(c+' '+n,k,B,dt=1/60 if n=='rise' else 1/40) for n,k in M.items()}
    if '-n' not in only:
        s=open('/home/claude/game/js/motion.js').read();a,b='// 倒れる・起きる・癒し(karada_tsukuru.py が書く)\n','// 倒れるここまで\n';t='const ZW='+json.dumps({c:{n:[[r[0]]+r[1] for r in v] for n,v in m.items()} for c,m in OUT.items()},separators=(',',':'))+';\n'
        t+="{const N="+json.dumps(ORD)+";for(const [P,c] of [[A,'A'],[I,'A'],[S,'S']])for(const n in ZW[c]){if(P[n]===undefined&&P.idle===undefined)continue;P[n]={Z:1,...(n==='blow'||n==='hurt'?{}:{BL:Math.max(.07,ZW[c][n][0][0])}),K:ZW[c][n].map(r=>{const o={};N.forEach((j,i)=>o[j]=[r[1+i*3]/10,r[2+i*3]/10,r[3+i*3]/10]);o.Q=[r[49]/10,r[50]/1000,r[51]/1000,r[52]/1000];return[r[0],o]})}}}\n"
        if a in s: s=s[:s.index(a)]+a+t+s[s.index(b):]
        else: q='export const SETS=';s=s.replace(q,a+t+b+q,1)
        open('/home/claude/game/js/motion.js','w').write(s);print('書いた',len(t))
