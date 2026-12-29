# アストラルの勝ちの動き(人間らしく): 体の部分ごとに ちがう時刻で動かす表 → うでと剣は 手の場所と刃の向きから逆算 → motion.js に入れる
import os,json,re,numpy as np,sys
from scipy.interpolate import PchipInterpolator as PC
from playwright.sync_api import sync_playwright as P
from kachi_h import open_
PRI='/home/claude/kachi_tegakari.npy';END=2.85;DT=1/60
W=json.load(open('/tmp/_w.json')) if 0 else None
# 腰→胸→肩→頭 と 少しずつおくれる。x+ 前へかがむ, y+ 左を向く, z+ 右へかたむく
T={
# サッと左へ構える(〜.30) → グッとため(〜.52) → バッと振る(〜.68) → 行きすぎて ピタッと止まる(〜1.28) → 起きて クルッ(〜1.80) → ドン(1.96)
'hips':[(0,0,-14,1),(.10,3,-20,2),(.28,8,28,-5),(.52,10,36,-7),(.575,12,6,0),(.64,14,-32,8),(.72,13,-43,11),(.86,11,-37,9),(1.26,9,-34,8),(1.44,-3,-16,1),(1.62,-6,-10,-1),(1.84,-7,-10,-2),(1.96,14,-12,1),(2.05,17,-11,1),(2.18,13,-10,1),(2.48,-1,-5,-4),(2.85,0,-6,-3)],
'chest':[(0,0,-2,3),(.12,4,-8,2),(.31,3,22,-4),(.52,2,28,-6),(.60,8,8,0),(.665,12,-24,6),(.75,12,-34,8),(.89,8,-28,6),(1.28,6,-26,5),(1.47,-6,-10,1),(1.66,-9,-4,1),(1.86,-10,-4,1),(1.98,13,1,3),(2.08,16,2,3),(2.22,11,2,4),(2.54,-4,4,10),(2.85,-2,4,8)],
'up':[(0,0,0,0),(.14,3,-3,0),(.34,0,10,-1),(.52,-1,14,-2),(.62,5,6,0),(.69,9,-10,3),(.78,9,-15,4),(.92,5,-11,3),(1.30,4,-10,2),(1.50,-5,-3,0),(1.69,-7,0,0),(1.88,-7,0,0),(2.00,8,1,0),(2.11,10,1,0),(2.26,6,1,0),(2.60,-2,0,1),(2.85,0,0,0)],
'head':[(0,2,8,-2),(.12,5,0,0),(.32,4,-34,3),(.52,3,-44,4),(.63,-3,-4,0),(.72,-9,44,-6),(.83,-10,60,-8),(1.00,-7,58,-7),(1.24,-6,52,-6),(1.40,0,24,-1),(1.58,-4,10,0),(1.84,-5,6,0),(2.01,10,5,0),(2.13,15,5,-1),(2.30,8,3,2),(2.50,3,2,8),(2.68,1,5,5),(2.85,3,4,6)],
'armL':[(0,6,0,13),(.12,12,0,16),(.32,-38,0,12),(.52,-46,0,12),(.62,-10,0,30),(.70,34,0,58),(.79,44,0,64),(.92,34,0,54),(1.28,30,0,50),(1.48,2,0,34),(1.68,-14,0,40),(1.86,-18,0,46),(1.98,-6,0,48),(2.08,16,0,30),(2.26,14,0,18),(2.46,3,0,23),(2.66,9,0,19),(2.85,8,0,20)],
'foreL':[(0,-20,0,-6),(.14,-30,0,-6),(.36,-62,0,-8),(.54,-66,0,-8),(.66,-40,0,-4),(.75,-10,0,0),(.84,-6,0,0),(.98,-20,0,0),(1.30,-22,0,0),(1.54,-48,0,0),(1.76,-56,0,0),(1.90,-52,0,0),(2.02,-26,0,0),(2.14,-8,0,0),(2.32,-24,0,0),(2.52,-10,0,0),(2.70,-18,0,0),(2.85,-16,0,0)],
'handL':[(0,0,0,0),(.36,-10,0,0),(.56,-14,0,0),(.68,-26,0,0),(.80,18,0,0),(.94,6,0,0),(1.34,6,0,0),(1.60,-16,0,0),(1.90,-22,0,0),(2.06,14,0,0),(2.22,4,0,0),(2.54,-3,0,0),(2.85,4,0,0)],
# 足: 腰の高さ, 左前後, 左横, 左かかと, 右前後, 右横, 右かかと, 左の上げ, 右の上げ
'F2':[(0,.776,.086,.199,0,-.076,.131,0,0,0),(.12,.752,.086,.199,0,-.076,.131,6,0,0),(.30,.700,.086,.199,0,-.076,.131,26,0,0),(.50,.682,.086,.199,0,-.076,.131,32,0,.0),(.545,.690,.086,.199,4,-.01,.21,12,0,.045),(.60,.668,.086,.199,16,.045,.285,-4,0,.010),(.63,.645,.086,.199,24,.050,.292,0,0,0),(.72,.602,.086,.199,42,.050,.292,0,0,0),(.86,.622,.086,.199,38,.050,.292,0,0,0),(1.24,.636,.086,.199,34,.050,.292,2,0,0),(1.36,.712,.086,.199,14,.02,.27,22,0,.012),(1.46,.768,.086,.199,2,-.06,.21,18,0,.050),(1.56,.790,.086,.199,2,-.095,.190,4,0,0),(1.68,.800,.086,.199,16,-.095,.190,18,0,0),(1.86,.806,.086,.199,22,-.095,.190,26,0,0),(1.93,.770,.086,.199,8,-.095,.190,14,0,0),(1.98,.690,.086,.199,0,-.095,.190,4,0,0),(2.06,.640,.086,.199,0,-.095,.190,6,0,0),(2.18,.668,.086,.200,8,-.095,.190,4,0,0),(2.28,.715,.080,.212,20,-.095,.190,0,.015,0),(2.36,.748,.064,.232,10,-.095,.190,0,.032,0),(2.45,.772,.053,.245,0,-.095,.190,0,0,0),(2.56,.781,.053,.245,0,-.095,.190,0,0,0),(2.85,.777,.053,.245,0,-.095,.190,0,0,0)],
'M':[(0,0,0),(.10,-.015,0),(.30,.045,-.01),(.52,.058,-.015),(.59,.01,.02),(.68,-.075,.045),(.80,-.090,.050),(1.24,-.080,.045),(1.46,-.01,.01),(1.66,.01,.02),(1.86,.012,.015),(1.98,0,.05),(2.10,-.005,.055),(2.30,-.03,.02),(2.52,-.024,-.012),(2.85,0,-.01)],
'F':[(0,0),(1.53,0),(1.77,180),(2.85,180)],'G':[(0,0),(1.55,0),(1.97,-.04),(2.85,-.04)]}
# 前の動き(kachi_mae.npy)の時刻 → 今の時刻。剣の通り道は 前のまま, 強弱だけ つける
TM=[(0,0),(.30,.27),(.52,.40),(.565,.467),(.605,.533),(.645,.60),(.70,.667),(.84,.80),(1.28,1.0),(1.42,1.2),(1.53,1.333),(1.77,1.60),(1.87,1.66),(1.93,1.74),(1.97,1.80),(2.85,1.80)]
def smp(a,t):a=np.array(a,float);return PC(a[:,0],a[:,1:],axis=0)(np.clip(t,a[0,0],a[-1,0]))
if __name__=='__main__':
    ts=np.arange(0,END+1e-6,DT);S={k:smp(v,ts) for k,v in T.items()}
    O=np.load('kachi_mae.npy');tm=np.array(TM);u=PC(tm[:,0],tm[:,1])(ts);IP=lambda c:np.stack([np.interp(u,O[:,0],O[:,q]) for q in c],-1)
    S['hand']=IP([1,2,3]);D=IP([4,5,6]);sh=IP([25,26,27]);PR=IP(range(13,22));S['R']=IP([8]);fw=np.clip((ts-1.86)/.10,0,1)[:,None];fw=fw*fw*(3-2*fw)
    Hn=np.array([-.2194,.9084,.2145]);dn=np.array([-.0785,-.9892,-.1234]);S['hand']=S['hand']*(1-fw)+Hn*fw;D=D*(1-fw)+dn*fw;D/=np.linalg.norm(D,axis=1,keepdims=True);W=np.array([-1.5,3.9,3.5,-59,7.7,1,-18,5,0]);PR=PR*(1-fw)+W*fw
    S['sh']=sh;S['fo']=(1-fw)*.65;S['hiji']=np.full((len(ts),1),-.05)
    with P() as p:
        b,g=open_(p)
        R=g.evaluate('''async([S,D,n,PR])=>{globalThis.KANSEI=0;const T=TH,R=RG,V=T.Vector3,Dg=Math.PI/180,G=R.k.root.parent,N=['armR','foreR','handR'],e=new T.Euler(),q=new T.Quaternion(),inv=new T.Matrix4(),v=new V(),out=[],rep=[];
          let x=[-18.3,10,2.9,-3.8,8.6,-.8,61.6,-11.3,-16.8];const LO=[-190,-90,-95,-150,-75,-22,-75,-55,-50],HI=[70,90,60,-4,75,22,88,55,50];let Fp=0,WB=0;
          for(let i=0;i<n;i++){const o={hips:S.hips[i],chest:S.chest[i],up:S.up[i],head:S.head[i],armL:S.armL[i],foreL:S.foreL[i],handL:S.handL[i],armR:x.slice(0,3),foreR:x.slice(3,6),handR:x.slice(6,9),F2:S.F2[i],M:S.M[i],F:S.F[i][0],G:S.G[i][0],R:0,legR:[2,0,-3],shinR:[20,0,0],legL:[-4,0,12],shinL:[20,0,0]};PO(o);inv.copy(G.matrixWorld).invert();const H=S.hand[i].slice(),d=D[i],x0=x.slice();{const s=GP('armR');for(let k=0;k<3;k++)H[k]+=(s[k]-S.sh[i][k])*S.fo[i][0]}
            const fl=i=>S.F[i][0],free=i/60<1.96;const res=y=>{if(y.length>9)R.n.weaponR.quaternion.copy(R.wb).multiply(q.setFromEuler(e.set(y[9]*Dg,0,0)));for(let k=0;k<3;k++){const Q=R.k.q[N[k]];e.set(y[k*3]*Dg,y[k*3+1]*Dg,y[k*3+2]*Dg);R.n[N[k]].quaternion.copy(Q.p).multiply(q.setFromEuler(e)).multiply(Q.q)}R.n.armR.updateMatrixWorld(true);const r=[];R.n.handR.getWorldPosition(v).applyMatrix4(inv);r.push((v.x-H[0])*40,(v.y-H[1])*40,(v.z-H[2])*40);const a=R.n.weaponR.localToWorld(new V()).applyMatrix4(inv),b=R.n.weaponR.localToWorld(new V(0,0,1)).applyMatrix4(inv).sub(a).normalize();r.push((b.x-d[0])*3,(b.y-d[1])*3,(b.z-d[2])*3);R.n.foreR.getWorldPosition(v).applyMatrix4(inv);r.push(Math.max(0,v.x-S.hiji[i][0])*9);if(y.length>9){const mv=fl(i)>.5&&fl(i)<179.5;r.push((y[9]-fl(i))*(mv?.004:.012));r.push(Math.max(0,Math.abs(y[9]-fl(i))-(mv?70:30))*.1);r.push((y[9]-Fp)*.004)}const E=R.n.foreR.getWorldPosition(new V()),K=R.n.handR.getWorldPosition(new V()),Y=R.n.fgR21.getWorldPosition(new V()),bd=Y.sub(K).normalize().angleTo(K.clone().sub(E).normalize())*57.3;WB=bd;r.push(Math.max(0,bd-48)*.03);for(let k=0;k<9;k++){r.push((y[k]-x0[k])*.0045);if(PR)r.push((y[k]-PR[i][k])*(i/60>1.90?.02:.007));r.push((Math.max(0,y[k]-HI[k])+Math.max(0,LO[k]-y[k]))*.12)}return r};
            let y=x.slice();if(free)y.push(i?Fp:0);const NV=y.length;let r=res(y),c=r.reduce((a,b)=>a+b*b,0),la=.01;
            for(let it=0;it<60;it++){const J=[];for(let k=0;k<NV;k++){const z=y.slice();z[k]+=.5;const q=res(z);J.push(q.map((u,m)=>(u-r[m])/.5))}
              const A=[...Array(NV)].map((_,a)=>[...Array(NV)].map((_,b)=>J[a].reduce((s,u,m)=>s+u*J[b][m],0))),gr=J.map(j=>-j.reduce((s,u,m)=>s+u*r[m],0));let ok=0;
              for(let tr=0;tr<6;tr++){const M=A.map((w,a)=>[...w.map((u,b)=>a===b?u*(1+la)+1e-6:u),gr[a]]);for(let a=0;a<NV;a++){let pv=a;for(let b=a+1;b<NV;b++)if(Math.abs(M[b][a])>Math.abs(M[pv][a]))pv=b;[M[a],M[pv]]=[M[pv],M[a]];for(let b=0;b<NV;b++)if(b!==a){const f=M[b][a]/M[a][a];for(let m=a;m<=NV;m++)M[b][m]-=f*M[a][m]}}const z=y.map((u,a)=>u+Math.max(-15,Math.min(15,M[a][NV]/M[a][a]))),q=res(z),c2=q.reduce((a,b)=>a+b*b,0);if(c2<c){ok=c-c2;y=z;r=q;c=c2;la=Math.max(1e-5,la/4);break}la*=6}
              if(!ok||ok<1e-7)break}
            res(y);const wb=WB;Fp=free?y[9]:fl(i);x=y.slice(0,9);out.push([...x,Fp].map(u=>+u.toFixed(2)));rep.push([Math.hypot(r[0],r[1],r[2])/40*1000,Math.hypot(r[3],r[4],r[5])/3*57,wb])}
          return[out,rep]}''',[{k:v.tolist() for k,v in S.items()},D.tolist(),len(ts),PR.tolist()]);b.close()
    out,rep=np.array(R[0]),np.array(R[1]);np.save('/tmp/kachi_out.npy',out[:,:9]);print('手のずれ mm 最大',rep[:,0].max().round(1),'時',ts[rep[:,0].argmax()].round(2),'| 刃のずれ 度 最大',rep[:,1].max().round(1),'時',ts[rep[:,1].argmax()].round(2))
    print('手首の曲がり 度 最大',rep[:,2].max().round(),'時',ts[rep[:,2].argmax()].round(2),'平均',rep[:,2].mean().round());print('ひじ',out[:,3].min(),out[:,3].max(),'前腕ひねり',out[:,4].min(),out[:,4].max())
    bad=[(round(float(t),2),round(float(a)),round(float(c))) for t,a,c in zip(ts,rep[:,0],rep[:,1]) if a>25 or c>12];print('大きい所(時刻,mm,度)',bad)
    print('うでの速さ 最高 度/秒',np.abs(np.diff(out,axis=0)).max(0)*60)
    from scipy.ndimage import gaussian_filter1d as gf
    q=int(1.94/DT);o2=out.copy();o2[:q]=gf(out,1.3,axis=0,mode='nearest')[:q];out=o2;S['F']=out[:,9:10];out=out[:,:9]
    rows=np.c_[S['hips'],S['chest'],S['up'],S['head'],S['armL'],S['foreL'],S['handL'],out,S['F2'],S['M'],S['G'],S['F'],S['R']]
    sc=np.r_[np.full(30,10),[1000,1000,1000,10,1000,1000,10,10,10],[1000,1000],[1000],[1],[1]]
    I=np.rint(rows*sc).astype(int);txt='// 勝ち: 人間らしい動き(kachi.py で作る)。1/60秒ごとの表 [腰 胸 肩 頭 左うで3 右うで3 足 重心 にぎり]\nconst KW=%s;\n{const N=["hips","chest","up","head","armL","foreL","handL","armR","foreR","handR"];A.win={BL:.16,K:KW.map((r,i)=>{const o={R:r[43]};N.forEach((n,k)=>o[n]=[r[k*3]/10,r[k*3+1]/10,r[k*3+2]/10]);const f=r.slice(30,39);o.F2=[f[0]/1000,f[1]/1000,f[2]/1000,f[3]/10,f[4]/1000,f[5]/1000,f[6]/10,f[7]/1000,f[8]/1000];o.M=[r[39]/1000,r[40]/1000];o.G=r[41]/1000;o.F=r[42];const e=i===KW.length-1;return[(i+1)/60,e?{...o,legR:A.winS.legR,shinR:A.winS.shinR,legL:A.winS.legL,shinL:A.winS.shinL}:{...o,legR:A.winS.legR,shinR:A.winS.shinR,legL:A.winS.legL,shinL:A.winS.shinL}]})}}\n// 勝ちここまで\n'%json.dumps(I.tolist(),separators=(',',':'))
    f='game/js/motion.js';s=open(f).read()
    if '// 勝ちここまで' in s:s=re.sub(r'// 勝ち: 人間らしい.*?// 勝ちここまで\n',lambda m:txt,s,flags=re.S)
    else:s=s.replace('// 振りここまで\n','// 振りここまで\n'+txt,1)
    open(f,'w').write(s);print('書いた',len(txt))
