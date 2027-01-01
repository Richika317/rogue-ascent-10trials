# 手本の斬りを測る(python3 -I): 剣先の速さの山=斬る瞬間, 腰→胸→手の順番, 腰の移動
import sys,numpy as np
sys.path.insert(0,'/home/claude')
from ual_yomu import yomu
D={5126:'f4',5123:'u2',5125:'u4'};S={'SCALAR':1,'VEC3':3,'VEC4':4}
def run(f,names):
    j,b=yomu(f);N=j['nodes'];par={c:i for i,n in enumerate(N) for c in n.get('children',[])};ix={n.get('name'):i for i,n in enumerate(N)}
    def ac(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];k=S[a['type']];return np.frombuffer(b,D[a['componentType']],a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(a['count'],k).astype(float)
    def qm(q):x,y,z,w=q/np.linalg.norm(q);return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    for a in j['animations']:
        if a['name'] not in names:continue
        ch={}
        for c in a['channels']:s=a['samplers'][c['sampler']];ch[c['target']['node'],c['target']['path']]=(ac(s['input'])[:,0],ac(s['output']))
        T=max(v[0][-1] for v in ch.values());fr=np.arange(0,T,1/60);R=[]
        for t in fr:
            M={}
            def W(i):
                if i in M:return M[i]
                n=N[i];tr=np.array(n.get('translation',[0,0,0.]),float);q=np.array(n.get('rotation',[0,0,0,1.]),float);sc=np.array(n.get('scale',[1,1,1.]),float)
                for p in('translation','rotation'):
                    if (i,p) in ch:
                        k,v=ch[i,p];u=int(np.clip(np.searchsorted(k,t)-1,0,len(k)-2)) if len(k)>1 else 0;e=(t-k[u])/(k[u+1]-k[u]) if len(k)>1 else 0;e=min(max(e,0),1);A=v[u];B=v[min(u+1,len(v)-1)]
                        if p=='rotation' and A@B<0:B=-B
                        if p=='translation':tr=A+(B-A)*e
                        else:q=A+(B-A)*e
                m=np.eye(4);m[:3,:3]=qm(q)*sc;m[:3,3]=tr;M[i]=W(par[i])@m if i in par else m;return M[i]
            P=lambda n:W(ix[n])[:3,3];d=P('index_01_r')-P('pinky_01_r');d/=np.linalg.norm(d)
            yw=lambda a,b:np.degrees(np.arctan2(*(lambda v:(v[2],v[0]))(P(a)-P(b))));R.append((P('middle_01_r')+d*.95,P('pelvis'),yw('thigh_l','thigh_r'),yw('upperarm_l','upperarm_r'),P('hand_r')))
        tip=np.array([r[0] for r in R]);hip=np.array([r[1] for r in R]);hy,sy=(np.unwrap(np.radians([r[k] for r in R]))*57.3 for k in(2,3));v=np.linalg.norm(np.gradient(tip,1/60,axis=0),axis=1);hv,sv=(np.abs(np.gradient(x,1/60)) for x in(hy,sy))
        pk=[i for i in range(2,len(v)-2) if v[i]==v[max(0,i-12):i+13].max() and v[i]>v.max()*.45]
        print('==',a['name'],'%.2f秒'%T,'腰の高さ %.2f〜%.2f'%(hip[:,1].min(),hip[:,1].max()))
        for i in pk:
            s=slice(max(0,i-14),i+6);print('  斬り %.2f秒 剣先 %.1fm/秒 | 腰が一番回る %+.0fコマ 肩 %+.0fコマ(剣先から) | 腰 %.0f度 肩 %.0f度 回る | 腰の進み %.2fm'%(i/60,v[i],np.argmax(hv[s])+s.start-i,np.argmax(sv[s])+s.start-i,np.ptp(hy[s]),np.ptp(sy[s]),np.linalg.norm((hip[min(i+5,len(hip)-1)]-hip[s.start])[[0,2]])))
run('/home/claude/game/out/ual2.glb',['Sword_Regular_Combo','Sword_Heavy_Combo','Sword_Dash']);run('/home/claude/game/out/ual1.glb',['Sword_Attack'])
