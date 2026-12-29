# 動きの自動チェック(走り): python3 ugoki_check.py PORT キャラ(astral/elfin/iya) [出力.json]
# 測る物: 歩数(ケイデンス)・歩はば・前傾 / 足のすべり / 関節のカクつき / ループのつながり / 頭のゆれ / 骨盤と胸の逆回転
import json,sys,math,os
import numpy as np
from playwright.sync_api import sync_playwright as P
PORT=sys.argv[1]; CH=sys.argv[2]; OUT=sys.argv[3] if len(sys.argv)>3 else f'/tmp/ugoki_{CH}.json'
JS='''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
const THREE=await import('three'),p=t.p,R=p.rig,k=R.k,V=()=>new THREE.Vector3(),Q=()=>new THREE.Quaternion();
window.__N=['hips','chest','head','footR','footL','toeR','toeL','shinR','shinL','legR','legL','handR','handL','armR','armL','foreR','foreL'].filter(n=>k.nodes[n]);
window.__J=Object.keys(R.j).filter(n=>/^(hips|chest|up$|arm|fore|hand|head|leg|shin|foot|neck)/.test(n)&&k.nodes[n]);
window.__snap=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);t.step(1/60);k.root.parent.updateMatrixWorld(true);const o={p:p.pos.toArray(),st:p.st,nm:R.name,W:{},L:{},Y:{}};
 for(const n of __N){const v=V();k.nodes[n].getWorldPosition(v);o.W[n]=v.toArray()}
 for(const n of __J)o.L[n]=k.nodes[n].quaternion.toArray();
 for(const n of ['hips','chest','head']){const q=Q();k.nodes[n].getWorldQuaternion(q);o.Y[n]=q.toArray()}
 const q=Q();k.root.getWorldQuaternion(q);o.rq=q.toArray();return o};return [__N,__J]}'''
with P() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=400,height=225)); g.on('console',lambda m:print('LOG',m.text[:300]) if m.text.startswith('[[') else None); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script('globalThis.ASHI=%s'%os.environ.get('ASHI','1'))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate(JS); g.evaluate('()=>{__t.p.pos.set(0,0,0);for(let i=0;i<40;i++)__snap()}')
    idle=g.evaluate('()=>__snap()')
    g.keyboard.down('KeyW'); F=g.evaluate('()=>{const p=__t.p,log=[];for(let r=0;r<4;r++){for(let i=0;i<12;i++)__snap();const l=Math.hypot(p.v.x,p.v.z);log.push([p.pos.x,p.pos.z,p.v.x,p.v.z]);if(p.pos.x*p.v.x+p.pos.z*p.v.z<0&&Math.hypot(p.pos.x,p.pos.z)>15)break;p.pos.set(-p.v.x/l*20,0,-p.v.z/l*20)}console.log(JSON.stringify(log));const a=[];for(let i=0;i<185;i++)a.push(__snap());return a}'); g.keyboard.up('KeyW')
    b.close()
json.dump(dict(idle=idle,F=F),open(OUT,'w'))
dt=1/60; F=F[50:]          # 走り出しの1.5秒はすてる
n=len(F); A=lambda f:np.array([f(x) for x in F])
pos=A(lambda x:x['p']); W={k:A(lambda x:x['W'][k]) for k in F[0]['W']}
H=idle['W']['head'][1]-min(idle['W']['footR'][1],idle['W']['footL'][1])      # 頭の骨から足の骨までの高さ
vel=np.diff(pos,axis=0)/dt; sp=np.linalg.norm(vel[:,[0,2]],axis=1); fw=vel[:,[0,2]].mean(0); fw/=np.linalg.norm(fw); side=np.array([-fw[1],fw[0]])
rel=lambda k:(W[k][:,[0,2]]-pos[:,[0,2]])
fr=rel('footR')@fw; x=fr-fr.mean(); ac=np.correlate(x,x,'full')[n-1:]; lo=8; T=lo+int(np.argmax(ac[lo:80]))
# 周期を小数まで: 山のまわりを放物線で
if 1<T<len(ac)-1: a_,b_,c_=ac[T-1],ac[T],ac[T+1]; Tf=T+.5*(a_-c_)/(a_-2*b_+c_)
else: Tf=T
QL={j:np.array([x['L'][j] for x in F]) for j in F[0]['L'] if j!='head' and not j.startswith('neck')}
def qat(q,t):
    i=np.floor(t).astype(int); f=(t-i)[:,None]; a=q[i]; b=q[np.minimum(i+1,len(q)-1)]; b=np.where((a*b).sum(1,keepdims=True)<0,-b,b); r=a*(1-f)+b*f; return r/np.linalg.norm(r,axis=1,keepdims=True)
def mis(T,mx=False):
    m=int(n-T-2); t0=np.arange(m,dtype=float); out={}
    for j,q in QL.items():
        d=np.abs((q[:m]*qat(q,t0+T)).sum(1)).clip(0,1); out[j]=np.degrees(2*np.arccos(d))
    return out
cand=np.arange(Tf-1.5,Tf+1.5,.01); sc=[np.mean([v.mean() for v in mis(T).values()]) for T in cand]; Tf=float(cand[int(np.argmin(sc))])
res={'キャラ':CH,'動きの名前':sorted(set(x['nm'] for x in F)),'状態':sorted(set(x['st'] for x in F))}
res['高さ(頭の骨-足の骨)']=round(H,3); res['速さ(1秒に進む長さ)']=round(float(sp.mean()),2); res['速さのむら(最大-最小)']=round(float(sp.max()-sp.min()),3)
res['1周期(コマ)']=round(float(Tf),2); res['歩数(1分)']=round(120/(Tf*dt),1); res['歩はば']=round(float(sp.mean()*Tf*dt/2),3); res['歩はば÷高さ']=round(float(sp.mean()*Tf*dt/2/H),2)
# 前傾: 胸の向き(世界)の たおれ
def tilt(q):
    x,y,z,w=q; up=np.array([2*(x*y-w*z),1-2*(x*x+z*z),2*(y*z+w*x)]); return math.degrees(math.acos(max(-1,min(1,up[1]))))
def yaw(q):
    x,y,z,w=q; return math.degrees(math.atan2(2*(w*y+x*z),1-2*(y*y+x*x)))
for k,j in(('腰','hips'),('胸','chest'),('頭','head')):
    res[k+'のたおれ(度) 平均']=round(float(np.mean([tilt(x['Y'][j]) for x in F])-tilt(idle['Y'][j])),1)
yw={j:np.unwrap(np.radians([yaw(x['Y'][j])-yaw(x['rq']) for x in F]))*180/math.pi for j in('hips','chest','head')}
for k,j in(('腰','hips'),('胸','chest'),('頭','head')): res[k+'のねじり幅(度)']=round(float(np.ptp(yw[j])),1)
c=np.corrcoef(yw['hips']-yw['hips'].mean(),yw['chest']-yw['chest'].mean())[0,1]; res['腰と胸のねじりの相関(-1=逆向き)']=round(float(c),2)
hs=rel('head')@side; res['頭の左右のゆれ幅(cm)']=round(float(np.ptp(hs))*100,1); res['頭の上下のゆれ幅(cm)']=round(float(np.ptp(W['head'][:,1]))*100,1); res['腰の上下のゆれ幅(cm)']=round(float(np.ptp(W['hips'][:,1]))*100,1)
# 足のすべり: 足が床に近い(一番低い所から2.5cm以内)間に 足が床の上を動いた長さ
slip={}; stance={}
for s in'RL':
    k='toe'+s if 'toe'+s in W else 'foot'+s; y=np.minimum(W['foot'+s][:,1],W[k][:,1]); on=y<y.min()+.025; stance[s]=float(on.mean())
    d=np.linalg.norm(np.diff(W['foot'+s][:,[0,2]],axis=0),axis=1); m=on[1:]&on[:-1]; runs=[];cur=0
    for i in range(len(d)):
        if m[i]: cur+=d[i]
        elif cur: runs.append(cur);cur=0
    slip[s]=(float(np.mean(runs)) if runs else 0,float(np.max(runs)) if runs else 0,float((d[m]/dt).max()) if m.any() else 0)
res['足が床にある割合(%) 右/左']=[round(stance['R']*100),round(stance['L']*100)]
res['1回の接地で足がすべる長さ(cm) 右/左 平均']=[round(slip['R'][0]*100,1),round(slip['L'][0]*100,1)]; res['同 最大']=[round(slip['R'][1]*100,1),round(slip['L'][1]*100,1)]
# 関節のカクつき: 1コマごとの回る角度の変化(度/コマ²)の最大
def ang(a,b):
    d=abs(float(np.dot(a,b))); return math.degrees(2*math.acos(min(1,d)))
L={j:A(lambda x:x['L'][j]) for j in F[0]['L']}; jerk={}
for j,q in L.items():
    w=np.array([ang(q[i],q[i+1]) for i in range(n-1)]); a=np.abs(np.diff(w)); jerk[j]=(round(float(a.max()),2),round(float(w.max()),2))
bad=sorted(jerk.items(),key=lambda e:-e[1][0])[:6]; res['カクつき 大きい順 [関節,(角加速 度/コマ²,最大の速さ 度/コマ)]']=bad
# ループのつながり: 1周期あとの同じ時点とのポーズの差(度)。周期が小数なので前後を補間せず 近いコマで見る → 2周期ぶんで小さいほう
lp={j:round(float(v.max()),2) for j,v in mis(Tf).items()}
res['ループのずれ(頭をのぞく) 大きい順 [関節,度]']=sorted(lp.items(),key=lambda e:-(e[1] or 0))[:5]
for k,v in res.items(): print(k,':',v)
json.dump(res,open(OUT.replace('.json','_kekka.json'),'w'),ensure_ascii=False,indent=1)
