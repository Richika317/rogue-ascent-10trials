# アストラルの勝ちの動き(人間らしく): 体の部分ごとに ちがう時刻で動かす表 → うでと剣は 手の場所と刃の向きから逆算 → motion.js に入れる
import os,json,re,numpy as np,sys
from scipy.interpolate import PchipInterpolator as PC
from playwright.sync_api import sync_playwright as P
from kachi_h import open_
PRI='/home/claude/kachi_tegakari.npy';END=2.85;DT=1/60
W=json.load(open('/tmp/_w.json')) if 0 else None
# 腰→胸→肩→頭 と 少しずつおくれる。x+ 前へかがむ, y+ 左を向く, z+ 右へかたむく
# ===== 前の動き(kachi_moto.json)を そのまま使い, 体に「足す」だけ =====
END=2.6;TH=1.02          # TH までは 右うで・剣は 前と まったく同じ
AD={ # 足す角度 [時刻, x前へ, y左へ, z右へ]
'hips':[(0,0,0,0),(.16,3,3,-1),(.30,5,8,-3),(.40,6,9,-4),(.50,8,-2,2),(.60,10,-9,6),(.70,9,-9,6),(1.02,6,-5,4),(1.22,-1,0,1),(1.55,-3,0,0),(1.72,-3,0,0),(1.80,8,0,0),(1.90,13,0,0),(2.02,9,0,0),(2.30,2,-4,-4),(2.6,2,-5,-5)],
'chest':[(0,0,0,0),(.20,3,2,-1),(.34,2,4,-2),(.42,2,4,-2),(.54,5,0,1),(.64,7,-4,3),(.75,6,-4,3),(1.02,4,-2,2),(1.27,-3,0,0),(1.60,-4,0,0),(1.75,-4,0,0),(1.84,9,0,0),(1.94,12,0,0),(2.07,7,0,0),(2.36,0,5,6),(2.6,1,6,5)],
'up':[(0,0,0,0),(.38,-2,2,-1),(.46,0,2,0),(.67,5,-3,2),(.80,4,-3,2),(1.02,2,-1,1),(1.32,-3,0,0),(1.78,-3,0,0),(1.88,5,0,0),(1.98,8,0,0),(2.12,4,0,0),(2.42,1,3,4.5),(2.6,2,3,4)],
'head':[(0,0,0,0),(.22,4,-8,1),(.40,2,-26,2),(.50,-2,-10,0),(.66,-8,20,-4),(.80,-7,24,-5),(1.02,-4,20,-4),(1.25,0,8,0),(1.55,-3,3,0),(1.78,-2,2,0),(1.90,8,0,0),(2.02,12,0,-1),(2.18,6,-1,2),(2.44,-1,4,-10),(2.6,1,4,-9)],
'armL':[(0,0,0,0),(.18,-6,0,2),(.34,-16,0,2),(.42,-16,0,2),(.55,6,0,12),(.68,22,0,24),(.80,18,0,20),(1.02,14,0,14),(1.35,0,0,4),(1.72,-8,0,10),(1.84,-4,0,16),(1.96,10,0,6),(2.14,5,0,-3),(2.40,11,0,-6),(2.6,8,0,-4)],
'foreL':[(0,0,0,0),(.24,-14,0,0),(.42,-20,0,0),(.60,-6,0,0),(.73,8,0,0),(.88,0,0,0),(1.40,-10,0,0),(1.76,-16,0,0),(1.92,4,0,0),(2.06,-8,0,0),(2.34,-10,0,-4),(2.48,-24,0,-9),(2.6,-20,0,-8)]}
# 足: 腰の高さ, 左前後, 左横, 左かかと, 右前後, 右横, 右かかと, 左の上げ, 右の上げ。剣が一番速い .50 → 一番沈む .64 → ゆっくり起きる
FT=[(0,.776,.086,.199,0,-.076,.131,0,0,0),(.14,.752,.086,.199,0,-.076,.131,4,0,0),(.27,.728,.086,.199,0,-.076,.131,18,0,0),(.41,.720,.086,.199,0,-.076,.131,26,0,0),(.48,.728,.086,.199,6,-.040,.178,8,0,.042),(.545,.716,.086,.199,16,-.014,.209,-5,0,.010),(.57,.706,.086,.199,20,-.013,.210,0,0,0),(.67,.672,.086,.199,28,-.013,.210,0,0,0),(.80,.682,.086,.199,27,-.013,.210,0,0,0),(1.02,.708,.086,.199,20,-.013,.210,2,0,0),(1.14,.742,.086,.199,8,-.050,.202,14,0,.032),(1.26,.766,.086,.199,2,-.095,.190,0,0,0),(1.50,.784,.086,.199,8,-.095,.190,10,0,0),(1.70,.782,.086,.199,8,-.095,.190,10,0,0),(1.80,.722,.086,.199,0,-.095,.190,3,0,0),(1.90,.676,.086,.199,0,-.095,.190,3,0,0),(2.00,.692,.086,.199,4,-.095,.190,2,0,0),(2.10,.722,.084,.204,18,-.095,.190,0,.010,0),(2.19,.746,.110,.222,12,-.095,.190,0,.030,0),(2.29,.762,.135,.232,0,-.095,.190,0,0,0),(2.42,.772,.135,.232,4,-.095,.190,0,0,0),(2.6,.768,.135,.232,5,-.095,.190,0,0,0)]
MT=[(0,0,0),(.27,.026,0),(.39,.032,-.004),(.49,.0,.012),(.62,-.040,.026),(.78,-.040,.026),(1.02,-.030,.020),(1.26,-.004,.008),(1.70,.004,.012),(1.84,0,.035),(1.96,-.010,.032),(2.16,-.040,.010),(2.40,-.050,-.012),(2.6,-.046,-.012)]
ss_=lambda t:np.clip(t/.1,0,1)
def smp(a,t):a=np.array(a,float);return PC(a[:,0],a[:,1:],axis=0)(np.clip(t,a[0,0],a[-1,0]))
if __name__=='__main__':
    ts=np.arange(0,END+1e-6,DT);M0=json.load(open('kachi_moto.json'));tO=np.array([q['t'] for q in M0])
    og=lambda n,t:np.stack([np.interp(t,tO,np.array([q[n][c] for q in M0])) for c in range(3)],-1);pg=lambda n,t:np.stack([np.interp(t,tO,np.array([q['p'][n][c] for q in M0])) for c in range(3)],-1)
    lead={'hips':.030,'chest':.012,'up':0,'head':0,'armL':-.02,'foreL':-.035,'handL':-.05}      # 腰が先, 左うでは おくれる
    S={n:og(n,np.maximum(0,ts+lead[n]*ss_(ts))) for n in lead}
    for n in AD:S[n]=S[n]+smp(AD[n],ts)
    tau=np.maximum(0,ts-.66);wob=np.exp(-6.5*tau)*np.sin(13*tau)*(ts>.66)*(ts<1.3);tu2=np.maximum(0,ts-1.98);wb2=np.exp(-7*tu2)*np.sin(12*tu2)
    for n,(ax,ay) in {'hips':(1.5,2.5),'chest':(2,-2.5),'up':(1.5,-2),'head':(-3,1.5),'armL':(6,0),'foreL':(-8,0)}.items():S[n][:,0]+=ax*wob+ax*.7*wb2;S[n][:,1]+=ay*wob
    S['F2']=smp(FT,ts);S['M']=smp(MT,ts);Z0=np.zeros((len(ts),1));S['F']=Z0.copy();S['G']=Z0.copy()
    O=np.load('kachi_mae.npy');IP=lambda c:np.stack([np.interp(ts,O[:,0],O[:,q]) for q in c],-1);S['hand']=IP([1,2,3]);D=IP([4,5,6]);sh=IP([25,26,27]);PR=np.c_[og('armR',ts),og('foreR',ts),og('handR',ts)];PR0=PR.copy();S['P0']=PR0;S['TH']=np.array([TH]);R0=np.interp(ts,tO,[q['R'] for q in M0]);S['R0']=R0
    H2=[(TH,*[float(np.interp(TH,ts,S['hand'][:,q])) for q in range(3)]),(1.18,-.40,1.02,.12),(1.36,-.35,1.12,.25),(1.52,-.32,1.16,.28),(1.67,-.31,1.15,.27),(1.74,-.295,1.06,.24),(1.80,-.28,.945,.20),(END,-.28,.945,.20)]
    D1=D[int(TH/DT)];B2=[(TH,np.degrees(np.arcsin(D1[1])),np.degrees(np.arctan2(-D1[0],D1[2]))),(1.18,-20,64),(1.36,8,34),(1.52,2,24),(1.67,-34,21),(1.74,-62,20),(1.80,-80,18),(END,-80,18)]
    w2=ts>=TH;S['hand'][w2]=smp(H2,ts)[w2];q2=smp(B2,ts);e2,h2=np.radians(q2[:,0]),np.radians(q2[:,1]);D[w2]=np.stack([-np.cos(e2)*np.sin(h2),np.sin(e2),np.cos(e2)*np.cos(h2)],-1)[w2]
    f2=np.clip((ts-TH)/.45,0,1)[:,None];f2=f2*f2*(3-2*f2);PR=PR*(1-f2)+np.array([-10,8,-14,-22,20,-5,78,4,-4])*f2;fw=np.clip((ts-1.86)/.10,0,1)[:,None]
    tp_=S['hand']+.75*D;ve=np.gradient(tp_,DT,axis=0);ve-=(ve*D).sum(1,keepdims=True)*D;spd=np.linalg.norm(ve,axis=1);S['vu']=ve/np.maximum(spd,1e-6)[:,None];from scipy.ndimage import maximum_filter1d as mx,gaussian_filter1d as g1;S['vw']=g1(np.clip((mx(spd,5)-2.5)/4,0,1),2)[:,None];S['R']=np.zeros((len(ts),1))
    S['sh']=sh;fw=np.clip((ts-1.67)/.12,0,1)[:,None];S['fo']=(1-fw)*np.interp(ts,[0,.40,.62,TH,1.3],[.25,.25,.55,.55,.5])[:,None];S['hiji']=np.full((len(ts),1),-.05)
    with P() as p:
        b,g=open_(p)
        R=g.evaluate('''async([S,D,n,PR])=>{globalThis.KANSEI=0;const T=TH,R=RG,V=T.Vector3,Dg=Math.PI/180,G=R.k.root.parent,N=['armR','foreR','handR'],e=new T.Euler(),q=new T.Quaternion(),inv=new T.Matrix4(),v=new V(),out=[],rep=[];
          let x=[-18.3,10,2.9,-3.8,8.6,-.8,61.6,-11.3,-16.8];const LO=[-190,-90,-95,-150,-75,-22,-75,-55,-50],HI=[70,90,60,-4,75,22,88,55,50];let Rp=0,Fp=0,WB=0;
          for(let i=0;i<n;i++){const o={hips:S.hips[i],chest:S.chest[i],up:S.up[i],head:S.head[i],armL:S.armL[i],foreL:S.foreL[i],handL:S.handL[i],armR:x.slice(0,3),foreR:x.slice(3,6),handR:x.slice(6,9),F2:S.F2[i],M:S.M[i],F:S.F[i][0],G:S.G[i][0],R:0,legR:[2,0,-3],shinR:[20,0,0],legL:[-4,0,12],shinL:[20,0,0]};PO(o);inv.copy(G.matrixWorld).invert();const H=S.hand[i].slice(),d=D[i],x0=x.slice();{const s=GP('armR');for(let k=0;k<3;k++)H[k]+=(s[k]-S.sh[i][k])*S.fo[i][0]}
            const fl=i=>S.F[i][0],free=true;const RN=R.k.roll;const res=y=>{if(y.length>10&&RN)RN.rotation.z=y[10]*Dg;if(y.length>9)R.n.weaponR.quaternion.copy(R.wb).multiply(q.setFromEuler(e.set(y[9]*Dg,0,0)));for(let k=0;k<3;k++){const Q=R.k.q[N[k]];e.set(y[k*3]*Dg,y[k*3+1]*Dg,y[k*3+2]*Dg);R.n[N[k]].quaternion.copy(Q.p).multiply(q.setFromEuler(e)).multiply(Q.q)}R.n.armR.updateMatrixWorld(true);const r=[];R.n.handR.getWorldPosition(v).applyMatrix4(inv);r.push((v.x-H[0])*40,(v.y-H[1])*40,(v.z-H[2])*40);const a=R.n.weaponR.localToWorld(new V()).applyMatrix4(inv),b=R.n.weaponR.localToWorld(new V(0,0,1)).applyMatrix4(inv).sub(a).normalize();{const xa=RN.localToWorld(new V(1,0,0)).applyMatrix4(inv).sub(RN.localToWorld(new V()).applyMatrix4(inv)).normalize(),u=S.vu[i];r.push((xa.x*u[0]+xa.y*u[1]+xa.z*u[2])*1.6*S.vw[i][0]);r.push((y[10]-S.R0[i])*.004,Math.max(0,Math.abs(y[10])-22)*.1,(y[10]-Rp)*.012)}r.push((b.x-d[0])*3,(b.y-d[1])*3,(b.z-d[2])*3);R.n.foreR.getWorldPosition(v).applyMatrix4(inv);r.push(Math.max(0,v.x-S.hiji[i][0])*9);if(y.length>9){const mv=fl(i)>.5&&fl(i)<179.5;r.push((y[9]-fl(i))*(mv?.004:.012));r.push(Math.max(0,Math.abs(y[9]-fl(i))-32)*.1);r.push((y[9]-Fp)*.004)}const E=R.n.foreR.getWorldPosition(new V()),K=R.n.handR.getWorldPosition(new V()),Y=R.n.fgR21.getWorldPosition(new V()),bd=Y.sub(K).normalize().angleTo(K.clone().sub(E).normalize())*57.3;WB=bd;r.push(Math.max(0,bd-48)*.03);for(let k=0;k<9;k++){r.push((y[k]-x0[k])*.0045);if(PR)r.push((y[k]-PR[i][k])*(i/60<=S.TH[0]?.010:.005));r.push((Math.max(0,y[k]-HI[k])+Math.max(0,LO[k]-y[k]))*.12)}return r};
            if(i===0){x=S.P0[0].slice();Fp=0;Rp=S.R0[0]}let y=x.slice();if(free){y.push(i?Fp:0);y.push(i?Rp:0)};const NV=y.length;let r=res(y),c=r.reduce((a,b)=>a+b*b,0),la=.01;
            for(let it=0;it<60;it++){const J=[];for(let k=0;k<NV;k++){const z=y.slice();z[k]+=.5;const q=res(z);J.push(q.map((u,m)=>(u-r[m])/.5))}
              const A=[...Array(NV)].map((_,a)=>[...Array(NV)].map((_,b)=>J[a].reduce((s,u,m)=>s+u*J[b][m],0))),gr=J.map(j=>-j.reduce((s,u,m)=>s+u*r[m],0));let ok=0;
              for(let tr=0;tr<6;tr++){const M=A.map((w,a)=>[...w.map((u,b)=>a===b?u*(1+la)+1e-6:u),gr[a]]);for(let a=0;a<NV;a++){let pv=a;for(let b=a+1;b<NV;b++)if(Math.abs(M[b][a])>Math.abs(M[pv][a]))pv=b;[M[a],M[pv]]=[M[pv],M[a]];for(let b=0;b<NV;b++)if(b!==a){const f=M[b][a]/M[a][a];for(let m=a;m<=NV;m++)M[b][m]-=f*M[a][m]}}const z=y.map((u,a)=>u+Math.max(-15,Math.min(15,M[a][NV]/M[a][a]))),q=res(z),c2=q.reduce((a,b)=>a+b*b,0);if(c2<c){ok=c-c2;y=z;r=q;c=c2;la=Math.max(1e-5,la/4);break}la*=6}
              if(!ok||ok<1e-7)break}
            res(y);const wb=WB;Fp=free?y[9]:fl(i);Rp=y[10];x=y.slice(0,9);out.push([...x,Fp,Rp].map(u=>+u.toFixed(2)));rep.push([Math.hypot(r[0],r[1],r[2])/40*1000,Math.hypot(r[3],r[4],r[5])/3*57,wb])}
          return[out,rep]}''',[{k:v.tolist() for k,v in S.items()},D.tolist(),len(ts),PR.tolist()]);b.close()
    out,rep=np.array(R[0]),np.array(R[1]);np.save('/tmp/kachi_out.npy',out[:,:9]);print('手のずれ mm 最大',rep[:,0].max().round(1),'時',ts[rep[:,0].argmax()].round(2),'| 刃のずれ 度 最大',rep[:,1].max().round(1),'時',ts[rep[:,1].argmax()].round(2))
    print('手首の曲がり 度 最大',rep[:,2].max().round(),'時',ts[rep[:,2].argmax()].round(2),'平均',rep[:,2].mean().round());print('ひじ',out[:,3].min(),out[:,3].max(),'前腕ひねり',out[:,4].min(),out[:,4].max())
    bad=[(round(float(t),2),round(float(a)),round(float(c))) for t,a,c in zip(ts,rep[:,0],rep[:,1]) if a>25 or c>12];print('大きい所(時刻,mm,度)',bad)
    print('うでの速さ 最高 度/秒',np.abs(np.diff(out,axis=0)).max(0)*60)
    from scipy.ndimage import gaussian_filter1d as gf
    o2=gf(out,1.2,axis=0,mode='nearest');w=(ts<1.70)[:,None]+np.clip((1.76-ts)/.06,0,1)[:,None]*(ts>=1.70)[:,None];out=out*(1-w)+o2*w;S['F']=out[:,9:10];S['R']=out[:,10:11];out=out[:,:9]
    rows=np.c_[S['hips'],S['chest'],S['up'],S['head'],S['armL'],S['foreL'],S['handL'],out,S['F2'],S['M'],S['G'],S['F'],S['R']]
    sc=np.r_[np.full(30,10),[1000,1000,1000,10,1000,1000,10,10,10],[1000,1000],[1000],[1],[1]]
    I=np.rint(rows*sc).astype(int);txt='// 勝ち: 人間らしい動き(kachi.py で作る)。1/60秒ごとの表 [腰 胸 肩 頭 左うで3 右うで3 足 重心 にぎり]\nconst KW=%s;\n{const N=["hips","chest","up","head","armL","foreL","handL","armR","foreR","handR"];A.win={BL:.16,K:KW.map((r,i)=>{const o={R:r[43]};N.forEach((n,k)=>o[n]=[r[k*3]/10,r[k*3+1]/10,r[k*3+2]/10]);const f=r.slice(30,39);o.F2=[f[0]/1000,f[1]/1000,f[2]/1000,f[3]/10,f[4]/1000,f[5]/1000,f[6]/10,f[7]/1000,f[8]/1000];o.M=[r[39]/1000,r[40]/1000];o.G=r[41]/1000;o.F=r[42];const e=i===KW.length-1;return[(i+1)/60,e?{...o,legR:A.winS.legR,shinR:A.winS.shinR,legL:A.winS.legL,shinL:A.winS.shinL}:{...o,legR:A.winS.legR,shinR:A.winS.shinR,legL:A.winS.legL,shinL:A.winS.shinL}]})}}\n// 勝ちここまで\n'%json.dumps(I.tolist(),separators=(',',':'))
    f='game/js/motion.js';s=open(f).read()
    if '// 勝ちここまで' in s:s=re.sub(r'// 勝ち: 人間らしい.*?// 勝ちここまで\n',lambda m:txt,s,flags=re.S)
    else:s=s.replace('// 振りここまで\n','// 振りここまで\n'+txt,1)
    open(f,'w').write(s);print('書いた',len(txt))
