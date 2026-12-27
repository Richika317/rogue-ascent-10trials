# アストラルの剣の振り(/tmp/ast.json) を ボスの骨に写す → game/js/bsword.js
import json,struct,numpy as np
from scipy.spatial.transform import Rotation as R
A=json.load(open('/tmp/ast.json')); A.update({k:v for k,v in json.load(open('/tmp/elf.json')).items() if k!='rest'}); REST=json.load(open('/tmp/elf.json'))['rest']; LA=.665; n=lambda v:np.asarray(v)/np.linalg.norm(v); eu=lambda e:R.from_euler('XYZ',e,degrees=True)
def rest(m):
    b=open(f'game/out/{m}.glb','rb').read(); L=struct.unpack('<I',b[12:16])[0]; N=json.loads(b[20:20+L])['nodes']; par={c:i for i,x in enumerate(N) for c in x.get('children',[])}
    def w(i): return np.array(N[i].get('translation',[0,0,0]))+(w(par[i]) if i in par else 0)
    return {x['name']:w(i) for i,x in enumerate(N) if 'name' in x}
def swing(a,b):
    a,b=n(a),n(b); c=np.cross(a,b); s=np.linalg.norm(c); d=np.dot(a,b)
    return R.identity() if s<1e-6 else R.from_rotvec(c/s*np.arctan2(s,d))
def lim(q,mx):
    v=q.as_rotvec(); a=np.linalg.norm(v); return R.from_rotvec(v/a*np.radians(mx)) if a>np.radians(mx) else q
# 刃の向き: 振りの速さに沿う軸
def edge():
    a=b=0
    for k in ('k1','k2','k3'):
        L=[s for t,s in A[k]]
        for i in range(24,50): W=np.array(L[i]['W']); v=np.array(L[i+1]['W'][6:9])-W[6:9]; a+=abs(v@W[:3]); b+=abs(v@W[3:6])
    print('刃の軸 x',round(a,2),'y',round(b,2)); return 0 if a>b else 1
EG=edge()
def at(k,t): L=A[k]; i=int(np.clip(round(t*240)-1,0,len(L)-1)); return L[i][1]
def conv(s,B,o):
    E=s['E']; P={k:np.array(v) for k,v in s['P'].items()}; g=lambda e,x,y:[e[0]*x,e[1]*y,e[2]*.8]; r={}
    T=E['hips'][1]+E['chest'][1]+E['up'][1]; o={**o,'yaw':o['yaw'] if T>0 else o['yaw']*(1-.27*min(1,-T/60))}   # 構えでは敵のほうを向いたままに
    h,b,c=g(E['hips'],o['pit'],o['yaw']),g(E['chest'],o['pit'],o['yaw']),g(E['up'],o['pit'],o['yaw']); r['hips'],r['belly'],r['chest']=h,b,c
    Ga=eu(E['hips'])*eu(E['chest'])*eu(E['up']); Gb=eu(h)*eu(b)*eu(c)
    D=Gb*Ga.inv(); D=R.from_rotvec(D.as_rotvec()*o['fol'])                       # 胴を浅くした分だけ, 腕もいっしょに向きを変える
    hd=lim(Gb.inv()*eu([6,0,0]),78); r['neck']=R.from_rotvec(hd.as_rotvec()*.25).as_euler('XYZ',degrees=True); r['head']=(eu(r['neck']).inv()*hd).as_euler('XYZ',degrees=True)
    W=np.array(s['W']); z=D.apply(W[6:9]); y=D.apply(W[EG*3:EG*3+3]); y=n(y-z*(y@z)); Wg=R.from_matrix(np.stack([np.cross(y,z),y,z],1))
    for S in 'RL':
        cl=0; up=n(P['fore'+S]-P['arm'+S])[1]; cl=22*np.clip((up+.1)/1.1,0,1); r['clav'+S]=[0,0,-cl if S=='R' else cl]; Gc=Gb*eu(r['clav'+S])
        qa=D*Ga*eu(E['arm'+S]); d1=D.apply(P['fore'+S]-P['arm'+S]); q1=swing(qa.apply(B['fore'+S]-B['arm'+S]),d1)*qa
        qf=q1*eu(E['fore'+S]); d2=D.apply(P['hand'+S]-P['fore'+S]); q2=swing(qf.apply(B['hand'+S]-B['fore'+S]),d2)*qf
        r['arm'+S]=(Gc.inv()*q1).as_euler('XYZ',degrees=True); r['fore'+S]=(q1.inv()*q2).as_euler('XYZ',degrees=True)
        if S=='R':
            best=None                                                           # 手首を一番むりなく曲げる, 柄の握りの角度をさがす
            for fl in (0,180):
                for a in range(20,96,5):
                    qh=lim(q2.inv()*(Wg*eu([0,0,fl])*eu([a,0,0]).inv()),62); w=(q2*qh).inv()*Wg*eu([0,0,fl]); u=np.degrees(np.linalg.norm(qh.as_rotvec()))+np.degrees((w*eu([a,0,0]).inv()).magnitude())*3+abs(a-62)*.15
                    if best is None or u<best[0]: best=(u,qh,w,fl)
            r['handR']=best[1].as_euler('XYZ',degrees=True); r['weapon']=best[2].as_euler('XYZ',degrees=True); r['_']=best[0]
        else: r['handL']=[x*.6 for x in E['handL']]
    H=(P['hips']-[0,o.get('hy',.846),0])/LA; r['H']=[H[0]*.8,max(-.34,H[1]*.8),H[2]*o['z']]
    for S,sx in (('R',-.125),('L',.125)):
        f=(P['foot'+S]-[sx,.115,0])/LA; q=eu(E['hips'])*eu(E['leg'+S])*eu(E['shin'+S])*eu(E['foot'+S]); d=q.apply([0,0,1]); yw=np.degrees(np.arctan2(d[0],d[2])); pt=np.degrees(np.arcsin(np.clip(-d[1],-1,1)))
        r['F'+S]=[f[0]*.8+(-.05 if S=='R' else .05),max(0,f[1])*o['lift'],f[2]*o['z'],np.clip(pt,0,32) if f[1]>.03 else 0,np.clip(yw*.6,-34,34)]
        if r['F'+S][1]<.09 : r['F'+S][1]=0
    return r
def fmt(r):
    o=[]
    for k,v in r.items():
        if k=='_': continue
        if isinstance(v,(int,float)): o.append(f'{k}:{v:g}'); continue
        p=3 if k=='H' else None; o.append(k+':['+','.join(f'{round(float(x),3 if k=="H" or (k[0]=="F" and i<3) else 1)+0:g}' for i,x in enumerate(v))+']')
    return '{'+','.join(o)+'}'
SW={ # 構え[(時刻,元の時刻)], 振り 元の始まり, 当たり, 伸ばし, 元の終わり
 'w1 s1':('k1',[(.30,.036),(.62,.055),(1.5,.08)],.088,.168,.42),
 'w1m s1m':('k2',[(.26,.036),(.55,.055),(1.3,.075)],.078,.130,.31),
 'spinW spin':('k3',[(.30,.036),(.60,.055),(1.4,.08)],.088,.158,.38),
 'w3 s3':('k4',[(.34,.05),(.72,.11),(1.6,.19)],.21,.302,.47)}
def make(m,o,SW=SW):
    B=rest(m); out={}; wr=0
    for nm,(k,W,t0,tc,t1) in SW.items():
        w,s=nm.split(); two=k in('k4','e4'); L=[]
        for t,q in W:
            r=conv(at(k,q),B,{**o,'lift':.35}); r['fistL']=.5
            if two: r['two']=1
            L.append((t,r))
        out[w]=L; L=[]; st=.125/(tc-t0)
        q=t0+.008
        while q<t1+1e-6:
            r=conv(at(k,q),B,{**o,'lift':.8}); r['fistL']=.5
            if two: r['two']=1
            wr=max(wr,r['_']); t=(q-t0)*st if q<=tc else .125+(q-tc)*max(1.7,st*.8); L.append((round(t,3),r)); q+=.012 if q<tc+.05 else .04
        e=dict(L[-1][1]); L.append((L[-1][0]+.28,{**e})); out[s]=L
    print(m,'手首のむり',round(wr),{k:(len(v),v[-1][0]) for k,v in out.items()}); return '{'+',\n '.join(f'{k}:['+','.join(f'[{t},{fmt(r)}]' for t,r in v)+']' for k,v in out.items())+'}'
O=dict(pit=.68,yaw=.86,fol=.6,z=.62)
# 杖の女王: エルフィンの杖の振り(e1〜e4) + 横なぎはアストラルの k3
SWQ={'w1 s1':('e1',[(.32,.05),(.66,.075),(1.5,.10)],.112,.176,.40),'w1m s1m':('e2',[(.28,.05),(.58,.08),(1.4,.12)],.13,.236,.42),
 'wT sT':('e3',[(.32,.05),(.66,.075),(1.5,.105)],.112,.168,.38),'spinW spin':('k3',[(.30,.036),(.60,.055),(1.4,.08)],.088,.158,.38),'w3 s3':('e4',[(.34,.10),(.72,.20),(1.6,.245)],.25,.345,.60)}
def aim(rd,rn,d,nn):
    f=lambda a,b:np.stack([n(a),n(np.array(b)-n(a)*(np.array(b)@n(a))),np.cross(n(a),n(np.array(b)-n(a)*(np.array(b)@n(a))))],1); return R.from_matrix(f(d,nn)@f(rd,rn).T)
def arms(m,up,fo,hd,pn,cl=0):
    """腕の向き(右)を決めて, 左右対称の姿勢にする。up 上腕, fo 前腕, hd 指の向き, pn 手のひらの向き(y が上)"""
    B=rest(m); q1=swing(B['foreR']-B['armR'],up); q2=swing(q1.apply(B['handR']-B['foreR']),fo)*q1; rf=n(B['f2bR']-B['handR']); q3=aim(rf,np.cross(rf,[0,0,1]) if np.cross(rf,[0,0,1])[0]>0 else -np.cross(rf,[0,0,1]),hd,pn); e=lambda q:[round(float(x),1) for x in q.as_euler('XYZ',degrees=True)]; o={}
    for k,q in (('arm',q1),('fore',q1.inv()*q2),('hand',lim(q2.inv()*q3,95))): a=e(q); o[k+'R']=a; o[k+'L']=[a[0],-a[1],-a[2]]
    return '{'+','.join(f'{k}:{v}' for k,v in o.items())+'}'
Q1='b_icequeen1'; Q2='b_icequeen2'
idle2=conv(REST,rest(Q2),{**O,'lift':1,'hy':.825,'yaw':.6}); idle2={k:v for k,v in idle2.items() if k[:3] in('arm','for','han','wea')}
js='// 自動で作ったファイル: アストラルの剣の振り(k1〜k4) と エルフィンの杖の振り(e1〜e4) を ボスの骨に写したもの (hakaru.py, hakaru_elf.py → utsusu.py)\n'+'\n'.join(f'export const {v}={make(m,{**O,**x},w)};' for v,m,x,w in (('SW_SKEL','b_skel2',{},SW),('SW_DK1','b_dknight',{},SW),('SW_DK2','b_dknight2',{'yaw':.82},SW),('SW_IQ2',Q2,{'pit':.55,'yaw':.7,'z':.5,'hy':.825},SWQ),('SW_AN3','b_angel3',{'pit':.62,'yaw':.82},SW)))
js+='\nexport const IQI2='+fmt(idle2)+';'
js+='\nexport const IQA={open:'+arms(Q1,(-.66,-.74,.10),(-.86,-.18,.46),(-.80,.02,.60),(.1,1,.1))+',rest:'+arms(Q1,(-.40,-.90,.04),(-.30,-.90,.32),(-.12,-.94,.30),(.9,-.2,.1))+',up:'+arms(Q1,(-.62,.66,.30),(-.30,.90,.32),(-.2,.95,.2),(.3,.2,.9))+',fwd:'+arms(Q1,(-.34,-.40,.84),(-.10,.14,.98),(0,.35,.94),(.0,-.94,.35))+',wide:'+arms(Q1,(-.94,-.18,.24),(-.90,.22,.36),(-.86,.34,.36),(.2,.5,.8))+',low:'+arms(Q1,(-.52,-.82,.24),(-.42,-.70,.58),(-.36,-.62,.70),(.2,-.7,-.6))+',back:'+arms(Q1,(-.60,-.62,-.50),(-.76,-.40,-.50),(-.80,-.30,-.52),(.2,-.3,.9))+'};'
Q1='b_angel1'
js+='\nexport const ANA={open:'+arms(Q1,(-.62,-.76,.14),(-.80,-.34,.46),(-.76,-.10,.62),(.1,1,.1))+',rest:'+arms(Q1,(-.42,-.90,.02),(-.34,-.88,.30),(-.18,-.94,.28),(.9,-.2,.1))+',up:'+arms(Q1,(-.62,.66,.30),(-.30,.90,.32),(-.2,.95,.2),(.3,.2,.9))+',fwd:'+arms(Q1,(-.34,-.40,.84),(-.10,.14,.98),(0,.35,.94),(.0,-.94,.35))+',wide:'+arms(Q1,(-.94,-.18,.24),(-.90,.22,.36),(-.86,.34,.36),(.2,.5,.8))+',low:'+arms(Q1,(-.52,-.82,.24),(-.42,-.70,.58),(-.36,-.62,.70),(.2,-.7,-.6))+',back:'+arms(Q1,(-.60,-.62,-.50),(-.76,-.40,-.50),(-.80,-.30,-.52),(.2,-.3,.9))+',hug:'+arms(Q1,(-.50,-.62,.60),(.62,.30,.72),(.70,.66,.24),(.2,-.2,-.95))+'};'
open('game/js/bsword.js','w').write(js); print(len(js)//1024,'KB')
