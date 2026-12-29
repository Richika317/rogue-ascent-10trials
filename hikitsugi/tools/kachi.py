# アストラルの勝ちの動き(人間らしく): 体の部分ごとに ちがう時刻で動かす表 → うでと剣は 手の場所と刃の向きから逆算 → motion.js に入れる
import os,json,re,numpy as np,sys
from scipy.interpolate import PchipInterpolator as PC
from playwright.sync_api import sync_playwright as P
from kachi_h import open_
PRI='/home/claude/kachi_tegakari.npy';END=2.85;DT=1/60
W=json.load(open('/tmp/_w.json')) if 0 else None
# 腰→胸→肩→頭 と 少しずつおくれる。x+ 前へかがむ, y+ 左を向く, z+ 右へかたむく
# ===== 前の動き(kachi_moto.json)を そのまま使う。TH まで 腰・胸・右うで・剣は 前と まったく同じ角度。足すのは 足・腰の沈み・頭・左うで だけ =====
END=2.5;TH=1.02
AD={'hips':[(0,0,0,0),(TH,0,0,0),(1.50,-2,0,1),(1.72,-1,0,1),(1.80,2,0,2),(1.88,4,0,2),(2.02,2,0,2),(2.28,0,0,2),(2.5,0,0,2)],
'chest':[(0,0,0,0),(TH,0,0,0),(1.52,-3,0,-1),(1.74,-2,0,-2),(1.83,2,0,-4),(1.92,4,0,-5),(2.06,1,0,-5),(2.32,-2,0,-5),(2.5,-2,0,-5)],
'up':[(0,0,0,0),(TH,0,0,0),(1.55,-2,0,0),(1.77,0,0,0),(1.87,1.5,0,0),(1.96,2.5,0,0),(2.10,1,0,0),(2.36,-2,0,0),(2.5,-2,0,0)],
'head':[(0,0,0,0),(.20,3,-3,0),(.40,3,-12,0),(.52,0,0,0),(.66,-3,10,0),(TH,-2,10,0),(1.5,-1,3,0),(1.78,2,0,-2),(1.90,8,0,-4),(2.04,8,0,-5),(2.30,0,0,-5),(2.5,-1,0,-5)],
'armL':[(0,0,0,0),(.40,-6,0,0),(.54,4,0,3),(.70,12,0,5),(TH,8,0,2),(1.5,0,0,0),(1.86,6,0,2),(2.05,2,0,-3),(2.5,0,0,-6)],
'foreL':[(0,0,0,0),(.42,-10,0,0),(.62,-8,0,0),(.80,0,0,0),(1.5,-6,0,0),(1.9,-12,0,0),(2.12,-6,0,0),(2.5,-10,0,0)]}
# 足: 右足を 外へ ふみこみ, 振り終わり(.56)に着く。そのまま 肩はばより広く どっしり(もう ふみかえない)
FT=[(0,.776,.086,.199,0,-.076,.131,0,0,0),(.14,.764,.086,.199,0,-.076,.131,0,0,0),(.27,.746,.086,.199,0,-.076,.131,6,0,0),(.40,.740,.086,.199,0,-.076,.131,14,0,0),(.48,.744,.086,.199,0,-.045,.180,4,0,.040),(.545,.734,.086,.199,3,-.020,.222,-4,0,.010),(.57,.726,.086,.199,5,-.018,.226,0,0,0),(.67,.704,.086,.199,10,-.018,.226,0,0,0),(.82,.712,.086,.199,8,-.018,.226,0,0,0),(TH,.724,.086,.199,5,-.018,.226,0,0,0),(1.40,.754,.086,.199,0,-.018,.226,0,0,0),(1.68,.760,.086,.199,0,-.018,.226,0,0,0),(1.80,.742,.086,.199,0,-.018,.226,0,0,0),(1.89,.727,.086,.199,0,-.018,.226,0,0,0),(2.02,.740,.086,.199,0,-.018,.226,0,0,0),(2.25,.752,.086,.199,0,-.018,.226,0,0,0),(2.5,.758,.086,.199,0,-.018,.226,0,0,0)]
MT=[(0,0,0),(.27,.016,0),(.40,.020,0),(.50,.0,.010),(.64,-.042,.020),(.82,-.038,.020),(TH,-.032,.018),(1.5,-.015,.012),(1.80,-.012,.025),(1.90,-.014,.030),(2.2,-.012,.012),(2.5,-.010,.010)]
ss_=lambda t:np.clip(t/.1,0,1)
def smp(a,t):a=np.array(a,float);return PC(a[:,0],a[:,1:],axis=0)(np.clip(t,a[0,0],a[-1,0]))
if __name__=='__main__':
    ts=np.arange(0,END+1e-6,DT);M0=json.load(open('kachi_moto.json'));tO=np.array([q['t'] for q in M0])
    og=lambda n,t:np.stack([np.interp(t,tO,np.array([q[n][c] for q in M0])) for c in range(3)],-1);pg=lambda n,t:np.stack([np.interp(t,tO,np.array([q['p'][n][c] for q in M0])) for c in range(3)],-1)
    lead={'hips':0,'chest':0,'up':0,'head':0,'armL':-.02,'foreL':-.035,'handL':-.05}      # 腰が先, 左うでは おくれる
    S={n:og(n,np.maximum(0,ts+lead[n]*ss_(ts))) for n in lead}
    for n in AD:S[n]=S[n]+smp(AD[n],ts)
    S['F2']=smp(FT,ts);S['M']=smp(MT,ts);Z0=np.zeros((len(ts),1));S['F']=Z0.copy();S['G']=Z0.copy()
    O=np.load('kachi_mae.npy');IP=lambda c:np.stack([np.interp(ts,O[:,0],O[:,q]) for q in c],-1);S['hand']=IP([1,2,3]);D=IP([4,5,6]);sh=IP([25,26,27]);PR=np.c_[og('armR',ts),og('foreR',ts),og('handR',ts)];PR0=PR.copy();S['P0']=PR0;S['TH']=np.array([TH]);R0=np.interp(ts,tO,[q['R'] for q in M0]);S['R0']=R0
    # 止まったあと: うでを伸ばしたまま 肩から 前へ持ち上げ → 振りおろして 剣先を地面につく(手首だけで回さない, 持ちかえない)
    H2=[(TH,0,0,0),(1.22,-.475,1.00,.09),(1.42,-.465,1.10,.180),(1.56,-.460,1.115,.195),(1.68,-.440,1.07,.215),(1.75,-.395,.98,.215),(1.80,-.320,.885,.180),(END,-.320,.885,.180)]
    B2=[(TH,0,0),(1.22,-20,74),(1.42,2,60),(1.56,4,56),(1.68,-26,48),(1.75,-58,36),(1.80,-80,20),(END,-80,20)]
    w2=ts>=TH;S['hand'][w2]=smp([(1.22,)+H2[1][1:]]+H2[2:],ts)[w2];q2=smp([(1.22,)+B2[1][1:]]+B2[2:],ts);S['mix']=np.clip((ts-TH)/.24,0,1)[:,None];S['mix']=S['mix']**2*(3-2*S['mix']);e2,h2=np.radians(q2[:,0]),np.radians(q2[:,1]);D[w2]=np.stack([-np.cos(e2)*np.sin(h2),np.sin(e2),np.cos(e2)*np.cos(h2)],-1)[w2]
    f2=np.clip((ts-TH)/.45,0,1)[:,None];f2=f2*f2*(3-2*f2);PR=PR*(1-f2)+np.array([-10,8,-14,-22,20,-5,78,4,-4])*f2;fw=np.clip((ts-1.86)/.10,0,1)[:,None]
    tp_=S['hand']+.75*D;ve=np.gradient(tp_,DT,axis=0);ve-=(ve*D).sum(1,keepdims=True)*D;spd=np.linalg.norm(ve,axis=1);S['vu']=ve/np.maximum(spd,1e-6)[:,None];from scipy.ndimage import maximum_filter1d as mx,gaussian_filter1d as g1;S['vw']=g1(np.clip((mx(spd,5)-2.5)/4,0,1),2)[:,None];S['R']=np.zeros((len(ts),1));_i0,_i1=int(1.64/DT),int(1.77/DT);S['vu'][(ts>1.12)&(np.arange(len(ts))<_i0)]=S['vu'][_i0];S['vu'][_i1:]=S['vu'][_i1];_w=np.clip((ts-1.12)/.25,0,1)[:,None];S['vu']/=np.maximum(np.linalg.norm(S['vu'],axis=1,keepdims=True),1e-6);S['vw']=np.maximum(S['vw'],_w)
    S['sh']=sh;fw=np.clip((ts-1.67)/.12,0,1)[:,None];S['fo']=np.zeros((len(ts),1));S['hiji']=np.full((len(ts),1),-.05)
    with P() as p:
        b,g=open_(p)
        R=g.evaluate('''async([S,D,n,PR])=>{globalThis.KANSEI=0;const T=TH,R=RG,V=T.Vector3,Dg=Math.PI/180,G=R.k.root.parent,N=['armR','foreR','handR'],e=new T.Euler(),q=new T.Quaternion(),inv=new T.Matrix4(),v=new V(),out=[],rep=[];
          let x=[-18.3,10,2.9,-3.8,8.6,-.8,61.6,-11.3,-16.8];const LO=[-190,-90,-95,-150,-75,-22,-75,-55,-50],HI=[70,90,60,-4,75,22,88,55,50];let Rp=0,Fp=0,WB=0;
          for(let i=0;i<n;i++){const o={hips:S.hips[i],chest:S.chest[i],up:S.up[i],head:S.head[i],armL:S.armL[i],foreL:S.foreL[i],handL:S.handL[i],armR:x.slice(0,3),foreR:x.slice(3,6),handR:x.slice(6,9),F2:S.F2[i],M:S.M[i],F:S.F[i][0],G:S.G[i][0],R:0,legR:[2,0,-3],shinR:[20,0,0],legL:[-4,0,12],shinL:[20,0,0]};PO(o);inv.copy(G.matrixWorld).invert();const H=S.hand[i].slice(),d=D[i].slice(),x0=x.slice();if(i/60>S.TH[0]&&window.HT){const m=S.mix[i][0];for(let k=0;k<3;k++)H[k]=HT[0][k]*(1-m)+H[k]*m;const v0=new V(...HT[1]),v1=new V(...d),an=v0.angleTo(v1),ax=v0.clone().cross(v1).normalize();v0.applyAxisAngle(ax,an*m);d[0]=v0.x;d[1]=v0.y;d[2]=v0.z}{const s=GP('armR');for(let k=0;k<3;k++)H[k]+=(s[k]-S.sh[i][k])*S.fo[i][0]}
            const fl=i=>S.F[i][0],free=true;const RN=R.k.roll;let H0=null;const res=y=>{if(y.length>10&&RN)RN.rotation.z=y[10]*Dg;if(y.length>9)R.n.weaponR.quaternion.copy(R.wb).multiply(q.setFromEuler(e.set(y[9]*Dg,0,0)));for(let k=0;k<3;k++){const Q=R.k.q[N[k]];e.set(y[k*3]*Dg,y[k*3+1]*Dg,y[k*3+2]*Dg);R.n[N[k]].quaternion.copy(Q.p).multiply(q.setFromEuler(e)).multiply(Q.q)}R.n.armR.updateMatrixWorld(true);const r=[];R.n.handR.getWorldPosition(v).applyMatrix4(inv);r.push((v.x-H[0])*40,(v.y-H[1])*40,(v.z-H[2])*40);const a=R.n.weaponR.localToWorld(new V()).applyMatrix4(inv),b=R.n.weaponR.localToWorld(new V(0,0,1)).applyMatrix4(inv).sub(a).normalize();{const xa=RN.localToWorld(new V(1,0,0)).applyMatrix4(inv).sub(RN.localToWorld(new V()).applyMatrix4(inv)).normalize(),u=S.vu[i];r.push((xa.x*u[0]+xa.y*u[1]+xa.z*u[2])*1.6*S.vw[i][0]*(i/60<=S.TH[0]?1:Math.min(1,Math.max(0,(i/60-1.10)*2.5))));r.push(y[10]*.002,Math.max(0,Math.abs(y[10])-(i/60>1.1?55:22))*.1,(y[10]-Rp)*.03)}r.push((b.x-d[0])*3,(b.y-d[1])*3,(b.z-d[2])*3);R.n.foreR.getWorldPosition(v).applyMatrix4(inv);r.push(Math.max(0,v.x-S.hiji[i][0])*9);if(y.length>9){const mv=fl(i)>.5&&fl(i)<179.5;r.push((y[9]-fl(i))*.003);r.push(Math.max(0,Math.abs(y[9]-fl(i))-32)*.1);r.push((y[9]-Fp)*.03)}const E=R.n.foreR.getWorldPosition(new V()),K=R.n.handR.getWorldPosition(new V()),Y=R.n.fgR21.getWorldPosition(new V()),bd=Y.sub(K).normalize().angleTo(K.clone().sub(E).normalize())*57.3;WB=bd;r.push(Math.max(0,bd-55)*.03*Math.min(1,Math.max(0,(i/60-S.TH[0]))/.40));{const fd=new V(0,-1,0).applyEuler(new T.Euler(y[3]*Dg,y[4]*Dg,y[5]*Dg));r.push(Math.max(0,(i/60>1.72?.20:.07)-fd.z)*14);r.push(Math.max(0,Math.abs(fd.x)-.10)*10)}for(let k=0;k<9;k++){r.push((y[k]-x0[k])*.012);if(PR)r.push((k===3?Math.max(0,-38-y[3])*.05*Math.min(1,Math.max(0,(1.76-i/60)/.15)):0));r.push((Math.max(0,y[k]-HI[k])+Math.max(0,LO[k]-y[k]))*.12)}return r};
            if(i/60<=S.TH[0]){x=S.P0[i].slice();Fp=0;Rp=S.R0[i]}let y=x.slice();if(free){y.push(i?Fp:0);y.push(i?Rp:0)};const NV=y.length;let r=res(y),c=r.reduce((a,b)=>a+b*b,0),la=.01;
            for(let it=0;it<(i/60<=S.TH[0]?0:60);it++){const J=[];for(let k=0;k<NV;k++){const z=y.slice();z[k]+=.5;const q=res(z);J.push(q.map((u,m)=>(u-r[m])/.5))}
              const A=[...Array(NV)].map((_,a)=>[...Array(NV)].map((_,b)=>J[a].reduce((s,u,m)=>s+u*J[b][m],0))),gr=J.map(j=>-j.reduce((s,u,m)=>s+u*r[m],0));let ok=0;
              for(let tr=0;tr<6;tr++){const M=A.map((w,a)=>[...w.map((u,b)=>a===b?u*(1+la)+1e-6:u),gr[a]]);for(let a=0;a<NV;a++){let pv=a;for(let b=a+1;b<NV;b++)if(Math.abs(M[b][a])>Math.abs(M[pv][a]))pv=b;[M[a],M[pv]]=[M[pv],M[a]];for(let b=0;b<NV;b++)if(b!==a){const f=M[b][a]/M[a][a];for(let m=a;m<=NV;m++)M[b][m]-=f*M[a][m]}}const z=y.map((u,a)=>u+Math.max(-15,Math.min(15,M[a][NV]/M[a][a]))),q=res(z),c2=q.reduce((a,b)=>a+b*b,0);if(c2<c){ok=c-c2;y=z;r=q;c=c2;la=Math.max(1e-5,la/4);break}la*=6}
              if(!ok||ok<1e-7)break}
            res(y);if(i/60<=S.TH[0]){const a=R.n.weaponR.localToWorld(new V()).applyMatrix4(inv),b=R.n.weaponR.localToWorld(new V(0,0,1)).applyMatrix4(inv).sub(a).normalize();window.HT=[R.n.handR.getWorldPosition(new V()).applyMatrix4(inv).toArray(),b.toArray()]}const wb=WB;Fp=free?y[9]:fl(i);Rp=y[10];x=y.slice(0,9);out.push([...x,Fp,Rp].map(u=>+u.toFixed(2)));rep.push([Math.hypot(r[0],r[1],r[2])/40*1000,Math.hypot(r[3],r[4],r[5])/3*57,wb])}
          return[out,rep]}''',[{k:v.tolist() for k,v in S.items()},D.tolist(),len(ts),PR.tolist()]);b.close()
    out,rep=np.array(R[0]),np.array(R[1]);np.save('/tmp/kachi_out.npy',out[:,:9]);print('手のずれ mm 最大',rep[:,0].max().round(1),'時',ts[rep[:,0].argmax()].round(2),'| 刃のずれ 度 最大',rep[:,1].max().round(1),'時',ts[rep[:,1].argmax()].round(2))
    print('手首の曲がり 度 最大',rep[:,2].max().round(),'時',ts[rep[:,2].argmax()].round(2),'平均',rep[:,2].mean().round());print('手のずれは TH から後だけ見る');print('ひじ',out[:,3].min(),out[:,3].max(),'前腕ひねり',out[:,4].min(),out[:,4].max())
    rep[ts<=1.30,:2]=0
    bad=[(round(float(t),2),round(float(a)),round(float(c))) for t,a,c in zip(ts,rep[:,0],rep[:,1]) if a>25 or c>12];print('大きい所(時刻,mm,度)',bad)
    print('うでの速さ 最高 度/秒',np.abs(np.diff(out,axis=0)).max(0)*60)
    from scipy.ndimage import gaussian_filter1d as gf
    o2=gf(out,1.5,axis=0,mode='nearest');w=np.clip((ts-TH-.02)/.05,0,1)[:,None];out=out*(1-w)+o2*w;S['F']=out[:,9:10];S['R']=out[:,10:11];out=out[:,:9]
    rows=np.c_[S['hips'],S['chest'],S['up'],S['head'],S['armL'],S['foreL'],S['handL'],out,S['F2'],S['M'],S['G'],S['F'],S['R']]
    sc=np.r_[np.full(30,10),[1000,1000,1000,10,1000,1000,10,10,10],[1000,1000],[1000],[1],[1]]
    I=np.rint(rows*sc).astype(int);txt='// 勝ち: 人間らしい動き(kachi.py で作る)。1/60秒ごとの表 [腰 胸 肩 頭 左うで3 右うで3 足 重心 にぎり]\nconst KW=%s;\n{const N=["hips","chest","up","head","armL","foreL","handL","armR","foreR","handR"];A.win={BL:.16,K:KW.map((r,i)=>{const o={R:r[43]};N.forEach((n,k)=>o[n]=[r[k*3]/10,r[k*3+1]/10,r[k*3+2]/10]);const f=r.slice(30,39);o.F2=[f[0]/1000,f[1]/1000,f[2]/1000,f[3]/10,f[4]/1000,f[5]/1000,f[6]/10,f[7]/1000,f[8]/1000];o.M=[r[39]/1000,r[40]/1000];o.G=r[41]/1000;o.F=r[42];const e=i===KW.length-1;return[Math.max(i,.5)/60,e?{...o,legR:A.winS.legR,shinR:A.winS.shinR,legL:A.winS.legL,shinL:A.winS.shinL}:{...o,legR:A.winS.legR,shinR:A.winS.shinR,legL:A.winS.legL,shinL:A.winS.shinL}]})}}\n// 勝ちここまで\n'%json.dumps(I.tolist(),separators=(',',':'))
    f='game/js/motion.js';s=open(f).read()
    if '// 勝ちここまで' in s:s=re.sub(r'// 勝ち: 人間らしい.*?// 勝ちここまで\n',lambda m:txt,s,flags=re.S)
    else:s=s.replace('// 振りここまで\n','// 振りここまで\n'+txt,1)
    open(f,'w').write(s);print('書いた',len(txt))
