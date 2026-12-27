# 堕天使長 第1〜第3形態 (AN=1|2|3)。まず毛も服もない素体を 絵の寸法に合わせる。px=正面図の画素
import os; AN=int(os.environ.get('AN','1')); STEP=int(os.environ.get('STEP','1'))
from iqc import *
import iqc,dkc,plate
from kisotai import So,D as SD
CX=X=512; iqc.CX=dkc.CX=512; n_=f'angel{AN}'+('_n' if STEP==2 else '')
# あご 肩 ひじ 手首 腰のくびれ また ひざ 足首 つま先 / 目の横・目の高さ
G=[dict(ch=256,eyx=27,eyy=196,sho=(92,352,-14),elb=(168,520,-20),wri=(244,668,4),wa=505,cr=690,kn=985,an=1330,to=1478,bw=.93),
   dict(ch=276,eyx=28,eyy=216,sho=(92,362,-14),elb=(152,548,-20),wri=(200,712,2),wa=500,cr=690,kn=1030,an=1365,to=1500,bw=.93),
   dict(ch=364,eyx=24.6,eyy=309,sho=(86,446,-14),elb=(146,600,-20),wri=(202,768,2),wa=575,cr=752,kn=1010,an=1318,to=1448,bw=.96)][AN-1]
pu=[v for n,v,t,_ in SD['parts'] if n=='pupil'][0]; hd=SD['head'][0]; eu,ev=float(pu[:,0].mean()),float(pu[:,1].mean()); K0=G['eyx']/eu; k=K0*{1:.862,2:.862,3:.89}[AN]; G['eyx']=eu*k; chin=float(hd[:,1].max()); print('倍率',round(k,3),'目→あご 絵',G['ch']-G['eyy'],'素体',round((chin-ev)*k,1))
# 高さの割りふり: 素体の y → 絵の y
c0=G['ch']-(chin-75)*k; ax=lambda a,b,t:a+(b-a)*t; sh,wa,cr,kn,an_,to=G['sho'][1],G['wa'],G['cr'],G['kn'],G['an'],G['to']
YM=[(62,c0-13*k),(75,c0),(chin,G['ch']),(104,sh),(130,ax(sh,wa,.30)),(163,ax(sh,wa,.76)),(180,wa),(200,ax(wa,cr,.36)),(240,cr),(290,ax(cr,kn,.42)),(345,kn),(395,ax(kn,an_,.42)),(442,an_),(461.4,to)]
YM=sorted({a:b for a,b in YM}.items()); B=Boss3({1:262,2:266,3:248}[AN],CX,G['to']+6)
BN=[('hips',None,(X,cr-40,8)),('belly','hips',(X,ax(wa,cr,.15),14)),('chest','belly',(X,ax(sh,wa,.5),8)),('neck','chest',(X,sh-14,-14)),('head','neck',(X,G['ch']-8,-18))]
Q=lambda p,g:(X+p[0]*g,p[1],p[2]); d_=np.array(G['wri'],float)-np.array(G['elb']); d_/=np.linalg.norm(d_); hk=K0/2.135
hp=lambda o,u,z:(G['wri'][0]+d_[0]*u*hk-d_[1]*o*hk*-1,G['wri'][1]+d_[1]*u*hk-d_[0]*o*hk,G['wri'][2]+z*hk)
for s,g in (('R',-1),('L',1)):
    BN+=[('clav'+s,'chest',Q((26,sh-6,-6),g)),('arm'+s,'clav'+s,Q(G['sho'],g)),('fore'+s,'arm'+s,Q(G['elb'],g)),('hand'+s,'fore'+s,Q(G['wri'],g)),
      *[(f'f{i}a{s}','hand'+s,Q(hp((1.5-abs(i-2.4))*0,38+(1.5-abs(i-2.4))*3,z),g)) for i,z in ((1,11),(2,3.5),(3,-4),(4,-11.5))],*[(f'f{i}b{s}',f'f{i}a{s}',Q(hp(0,59+(1.5-abs(i-2.4))*6,z),g)) for i,z in ((1,13),(2,4),(3,-5),(4,-14))],('tha'+s,'hand'+s,Q(hp(-3,14,9),g)),('thb'+s,'tha'+s,Q(hp(-4,33,20),g)),
      ('leg'+s,'hips',Q((44,cr-6,8),g)),('shin'+s,'leg'+s,Q((40,kn,-4),g)),('foot'+s,'shin'+s,Q((36,an_,-10),g)),('toe'+s,'foot'+s,Q((36,ax(an_,to,.86),46),g))]
kk=K0/3.109; CY=G['ch']; HLF={1:0.,2:.42,3:.10}[AN]; HY=lambda y:CY+(y-256+max(0,y-380)*HLF)*kk      # 骨2: 髪とスカート(第1形態の画素で書き, 頭の大きさに合わせる)
for s,g in (('R',-1),('L',1)): BN+=[('wA'+s,'chest',(X+g*46,G['sho'][1]+30,-90)),('wB'+s,'wA'+s,(X+g*{1:236,2:170,3:210}[AN],{1:236,2:90,3:300}[AN],-190)),('wC'+s,'wB'+s,(X+g*{1:430,2:390,3:410}[AN],{1:96,2:-100,3:150}[AN],-280))]
BN+=[('halo','head',(X,HY(170),-90*kk))]
BN+=[(f'hb{i}','head' if i==1 else f'hb{i-1}',(X,HY(y),z*kk)) for i,y,z in ((1,240,-110),(2,390,-190),(3,540,-250),(4,690,-280))]
for s,g in (('R',-1),('L',1)):
    BN+=[(f'hs{i}{s}','head' if i==1 else f'hs{i-1}{s}',(X+g*o*kk,HY(y),z*kk)) for i,o,y,z in ((1,56,196,20),(2,44,246,40),(3,34,292,60))]
    BN+=[(f'hr{i}{s}','head' if i==1 else f'hr{i-1}{s}',(X+g*o*kk,HY(y),z*kk)) for i,o,y,z in ((1,78,230,-90),(2,160,360,-130),(3,235,480,-160),(4,290,600,-175))]
    for c,o0,o1,z0,z1 in (('sF',62,210,46,-20),('sS',84,430,-10,-110),('sB',46,210,-70,-400)): BN+=[(f'{c}{i}{s}','hips' if i==1 else f'{c}{i-1}{s}',(X+g*ax(o0,o1,t),ax(cr-90,to-110,t),ax(z0,z1,t))) for i,t in ((1,0.),(2,.27),(3,.54),(4,.8))]
for c,z0,z1 in (('tF',62,34),('tB',-66,-330)): BN+=[(f'{c}{i}','hips' if i==1 else f'{c}{i-1}',(X,ax(cr-110,cr+480,t),ax(z0,z1,t))) for i,t in ((1,0.),(2,.33),(3,.7))]
if AN==3: _w=[c for b,p,c in BN if b=='handR'][0]; BN.append(('weapon','handR',(_w[0]-.5,_w[1]+51,_w[2]+3)))
for b,p,c in BN: B.bone(b,p,c)
SK_=iqc.SK='r_iqSk'
SO=So(X,K0,YM,[(G['ch']-60,-31),(G['ch']+8,-31),(sh+30,-14),(wa,-8),(1500,-8)],G['sho'],G['elb'],G['wri'],G['bw'])
# 絵に合わせた体つき: 頭のてっぺんを低く / 胸と腰の前後を薄く / 足をそろえ, かかとを上げる
_hd=SO.head; ey_=float(_hd(np.array([[0,ev,0.]]))[0][1])
def head_(P):
    q=_hd(P); y=q[:,1]; up=np.clip(ey_-10-y,0,None); q[:,1]=y+up*.28; jw=np.exp(-((y-(G['ch']-22*k/3.1))/(17*k/3.1))**2); q[:,0]=X+(q[:,0]-X)*(1+.055*jw); w=np.clip(up/60,0,1); q[:,0]=X+(q[:,0]-X)*(1-.03*w); bz=np.clip(-31-q[:,2],0,None); q[:,2]+=bz*.10; return q
_to=SO.torso
def torso_(P):
    q=_to(P); y=q[:,1]; z0=SO.z0(y); f=np.interp(y,[sh+20,sh+70,wa,cr-40,cr+60,kn],[1,.80 if AN==1 else .88,.90,.84,.90,.97]); df=(q[:,2]-z0)*f; df=np.where((df>0)&(AN!=2),df*(1-(.21 if AN==1 else .15)*np.exp(-((y-(sh+62))/62)**2)),df); q[:,2]=z0+df; hx=np.interp(y,[sh+55,wa-55,wa,wa+50,cr-50,cr+60,kn,an_],[1,.87,.82,.86,.93,.91,.90,.92]); q[:,0]*=hx; return q
# 胸: 絵の正面と横から測った まるい形(まん中からのよこ, 高さ, はばの半分, 下半分の高さ, いちばん前)
MN={1:(48,384,40,31,109,41),2:(50,410,44,32,111,46),3:(47,470,43,32,111,39)}[AN]; _zl=[None]
def mune_(q):
    cx,cy,rx,ry,zf,rz=MN; x,y,z=q[:,0].copy(),q[:,1],q[:,2]; off=X if np.median(x)>200 else 0; x=x-off; z0=SO.z0(y); ax_=np.abs(x)
    # 絵の横の輪かく(3形態とも ほぼ同じ形): いちばん前からの下がり方。上は 4分の1の円→なだらかに首へ, 下は まるく おなかへ
    ys_=[cy-rz*2.3,cy-rz*1.8,cy-rz*1.3,cy-rz*.8,cy-rz*.3,cy+ry*.5,cy+ry*1.1,cy+ry*1.7]
    if _zl[0] is None and len(z)>400:
        g=lambda yy:float(np.nanmedian(np.append(z[(np.abs(y-yy)<9)&(ax_<9)&(z>z0-4)],[]))) if ((np.abs(y-yy)<9)&(ax_<9)&(z>z0-4)).any() else -5.; Z=[g(v) for v in ys_]; ab=Z[-1]; Z[3]=min(Z[3],52.); Z[4]=min(max(Z[4],66.),76.); Z[5]=min(max(Z[5],80.),88.); Z[6]=ab-3; _zl[0]=(Z,ab); print('胸の土台',[round(v) for v in Z])
    if _zl[0] is None: return q
    Z,ab=_zl[0]; zl=np.interp(y,ys_,Z); ba=z0+(zl-z0)*np.sqrt(np.clip(1-(ax_/112.)**2,0,1)); w=np.clip((y-ys_[0])/20,0,1)*np.clip((ys_[-1]-y)/12,0,1)*np.clip((106-ax_)/18,0,1)*np.clip((z-z0)/14,0,1)
    u=(cy-y)/rz; lo=np.clip((y-cy)/ry,0,1); T_=np.where(y<cy,zf-np.interp(u,[0,.12,.36,.60,.83,1.07,1.31,1.55,1.8,2.3],[0,.6,5,11,20.5,33,49,67,87,120]),(ab-4)+(zf-ab+4)*np.sqrt(np.clip(1-lo*lo,0,1))); bc=z0+(zl-z0)*np.sqrt(1-(cx/112.)**2); up=np.clip(u/2.1,0,1)
    rw=rx*np.where(y>cy,np.sqrt(np.clip(1-lo*lo*.96,0,1)),1.+.10*np.sin(np.clip(u,0,2)*np.pi/2)); d=np.clip(np.abs(np.sqrt(x*x+90.)-cx)/np.maximum(rw,1.),0,1); A=np.clip(1-d**2.3,0,1)**(.52+.75*up)
    m=np.where(z>ba,ba+(z-ba)*.12,z)+np.maximum(0,T_-bc)*A; q[:,2]=z*(1-w)+m*w; return q
_pz=[None]; DZ=lambda x,y,z=99.:0.
# 正しい第2形態の 横すがたの前の線 (高さ, まん中の前)
_L2=([311,337,364,390,421,447,481,511,541,570,600,630],[0,9,42,85,94,99,100,99,96,91,84,74]); _K2=(362,399,630); _K1={1:(352,367,630),3:(446,463,692)}.get(AN,_K2)
def atumi_(q):      # 体の前の厚みを 第2形態に そろえる
    global DZ
    x,y,z=q[:,0],q[:,1],q[:,2]; off=X if np.median(x)>200 else 0; ax_=np.abs(x-off); z0=SO.z0(y)
    if _pz[0] is None and len(z)>400:
        g=lambda yy:float(np.median(z[(np.abs(y-yy)<8)&(ax_<8)&(z>z0-4)])); ys=[_K1[1]+(v-_K2[1])*((_K1[1]-_K1[0]+30)/(_K2[1]-_K2[0]+30) if v<_K2[1] else (_K1[2]-_K1[1])/(_K2[2]-_K2[1])) for v in _L2[0]]; ys[-1]=_K1[2]; c=[g(v) for v in ys]; c=[t if v!=v else v for v,t in zip(c,_L2[1])]; dz=[max(0,a-b) for a,b in zip(_L2[1],c)]; dz[0]=0; dz[-1]=0; _pz[0]=(ys,c,dz); print('前の線',[(round(a),round(b),round(d)) for a,b,d in zip(ys,c,dz)])
        DZ=lambda x_,y_,z_=99.:float(np.interp(y_,ys,dz))*sqrt(max(0,1-(x_/108.)**2))*min(1,max(0,(z_+6)/48.))
    if _pz[0] is None: return q
    ys,c,dz=_pz[0]; q[:,2]=z+np.interp(y,ys,dz)*np.sqrt(np.clip(1-(ax_/108.)**2,0,1))*np.clip((z-z0)/np.maximum(20.,(np.interp(y,ys,c)-z0)*.75),0,1); return q
_t2=torso_
def torso_(P): return mune_(atumi_(_t2(P)))
SO.torso=torso_
_eq=G['ch']-{1:60,2:60,3:55}[AN]; _ts={1:.874,2:1.08,3:.96}[AN]
SO.head=lambda P,_k=k:(lambda P:np.c_[X+P[:,0]*_k,(lambda y:np.where(y>=_eq,y,_eq-(_eq-y)*_ts))(c0+(P[:,1]-75.)*_k),P[:,2]*_k-31])(np.asarray(P,float))
BD=SO.put(B,SK_,[(G['ch']-16,'neck'),(sh-16,'neck'),(ax(sh,wa,.5),'chest'),(ax(wa,cr,.1),'belly'),(cr-50,'hips')],kn,an_,12000,lambda p:.03)
def foot_(vs):
    '''足首から下を つま先立ちに。ひざから下は まん中へ寄せる'''
    a=radians({1:52,2:30,3:40}[AN]); out=[]
    for p in vs:
        g=1 if p.x>=X else -1; o=abs(p.x-X); y,z=p.y,p.z
        if p.y>cr+20 and o<130: o-=I(p.y,[cr+20,kn,an_,to],[0,5,12,15] if AN!=2 else [0,2,5,6]); o=max(o,.6)
        w=sst(an_-22,an_+34,p.y)*(1 if o<130 else 0)
        if w>0:
            cy,cz=an_-4,-14; dy,dz=(p.y-cy),(p.z-cz); o=o if w<.01 else o-(o-30)*w*.16; q=a*w; y=cy+dy*cos(q)*(.82)+dz*sin(q)*.86; z=cz+dz*cos(q)*.96-dy*sin(q)*.50
        out.append(V((X+g*o,y,z)))
    return out
q_=B.P[BD]; nv_=foot_(q_[2]); lo_=max(p.y for p in nv_); nv_=[V((p.x,p.y+(to-lo_)*sst(an_-140,an_+20,p.y),p.z)) for p in nv_]; B.P[BD]=(q_[0],q_[1],nv_,q_[3],q_[4],q_[5]); SO.vs=nv_; SO.T=BVHTree.FromPolygons(nv_,q_[3]); print('足先',round(lo_),to)
# 目を絵の大きさに(目のまん中を動かさず 広げる)
EC=(X+G['eyx'],float(SO.head(np.array([[0,ev,0.]]))[0][1])); ES=(1.07,1.06)
def eyes_(k1):
    for i in range(k1,len(B.P)):
        q=B.P[i]; c=sum((p.y for p in q[2]),0)/len(q[2])
        if abs(c-EC[1])>26: continue
        out=[]
        xs_=[abs(p.x-X) for p in q[2]]; ir=max(xs_)-min(xs_)<9.*k and max(p.y for p in q[2])-min(p.y for p in q[2])>2.2*k and max(xs_)-min(xs_)<1.45*(max(p.y for p in q[2])-min(p.y for p in q[2])); e_=(1.10,1.12) if ir else ES
        for p in q[2]: g=1 if p.x>=X else -1; o=abs(p.x-X)-G['eyx']; nx,ny=X+g*(G['eyx']+o*e_[0]),EC[1]+(p.y-EC[1])*e_[1]-(0 if ir else o*.03); h=SO.HT.ray_cast(V((nx,ny,400)),V((0,0,-1))); h0=SO.HT.ray_cast(V((p.x,p.y,400)),V((0,0,-1))); out.append(V((nx,ny,p.z+((h[0].z-h0[0].z) if h[0] is not None and h0[0] is not None else 0))))
        B.P[i]=(q[0],q[1],out,q[3],q[4],q[5])
_ey=G['ch']-{1:60,2:60,3:55}[AN]
def skt(p):      # 上まぶたと(第2だけ)ほおに うすい赤み
    u,v=abs(p.x-X),p.y-_ey; f=1 if p.z>-20 else 0; return .06-f*({1:.10,2:.08,3:.13}[AN]*exp(-(((u-{1:23,2:27,3:22}[AN])/12)**2+((v+6.)/3.4)**2))+{1:.07,2:.26,3:.12}[AN]*exp(-(((u-{1:32,2:30,3:28}[AN])/13)**2+((v-13)/7)**2))+.05*exp(-((u/16)**2+((v-58)/6)**2)))
EX=lambda f:exec(compile(open('/home/claude/boss/an/'+f+'.py').read(),f,'exec'),globals())
EX('kao')
SO.putHead(B,'r_anSf',rigid,skt)
EY=[('#8a0c22','#e0304a','#ffb4b4'),('#5a1a9a','#9a4ae0','#ecccff'),('#7a1a26','#c44450','#f4c0b8')][AN-1]; iris=lambda u,v:mix(EY[0],EY[1],v/.5) if v<.5 else mix(EY[1],EY[2],(v-.5)/.5)
# 手
for sd,s in ((-1,'R'),(1,'L')):
    P=lambda o,u,z:Q(hp(o,u,z),sd); L=G['wri']; A=V(P(0,-6,0)); M=V(P(0,38,0))
    vs=[];fs=[];cs=[]; dv=(M-A).normalized(); zv=V((0,0,1)); nv=dv.cross(zv).normalized()
    for t,w,h in ((0,9,7.6),(.25,9.6,7.2),(.5,14,7.6),(.8,16,7.2),(1.,15,6.)):
        c=A.lerp(M,t); vs+=[c+zv*w*hk*cos(q)+nv*h*hk*sin(q) for q in [i*2*pi/12 for i in range(12)]]; cs+=[(1.,.53,.5)]*12
    for i in range(4): fs+=[(i*12+j,i*12+(j+1)%12,(i+1)*12+(j+1)%12,(i+1)*12+j) for j in range(12)]
    fs+=[tuple(range(12))[::-1],tuple(48+j for j in range(12))]; B.put('hand'+s,SK_,vs,fs,cs,True,rigid(B,'hand'+s,len(vs)))
    for i in (1,2,3,4):
        a,b=V(B.N[f'f{i}a{s}'][1]),V(B.N[f'f{i}b{s}'][1]); e=b+(b-a)*(.95 if i in (2,3) else .82); r=hk
        B.rod(f'f{i}a{s}',SK_,[tuple(a-(b-a)*.3),tuple(a.lerp(b,.4)),tuple(b)],[(4.6*r,)*2,(4.6*r,)*2,(4.1*r,)*2],.02,8,2); B.rod(f'f{i}b{s}',SK_,[tuple(b),tuple(b.lerp(e,.55)),tuple(e),tuple(e+(e-b)*.16)],[(4.1*r,)*2,(3.6*r,)*2,(2.8*r,)*2,(.6,.6)],.02,8,2)
    a,b=V(B.N['tha'+s][1]),V(B.N['thb'+s][1]); B.rod('tha'+s,SK_,[tuple(a-(b-a)*.2),tuple(b)],[(5.6*hk,)*2,(4.6*hk,)*2],.02,8,2); B.rod('thb'+s,SK_,[tuple(b),tuple(b+(b-a)*.7),tuple(b+(b-a)*1.1)],[(4.6*hk,)*2,(3.8*hk,)*2,(.8,.8)],.02,8,2)
GD,KU,SI,AK,HA_,GR,VI={1:'r_anG',2:'r_anS',3:'r_anGd'}[AN],'r_anK','r_anW' if AN<3 else 'r_anWg',{1:'r_anR',2:'r_anV',3:'r_anD'}[AN],{1:'r_anH',2:'r_anHv',3:'r_anHd'}[AN],{1:'r_gemR',2:'r_gemV',3:'r_gemR'}[AN],'r_gemV'; IC=GR; HN_={1:'r_anN',2:'r_anNv',3:'r_anNd'}[AN]
if STEP>1: EX('kin'); EX('dogu'); EX('me'); EX('kami'); EX(f'f{AN}')
# 動画の真横に合わせて 頭と首を前へ(首から なめらかに)
HF={1:25,2:24,3:23}[AN]; hs=lambda y:1-sst(G['ch']-6,G['ch']+104,y)
if STEP>1:
    for i,q in enumerate(B.P): B.P[i]=(q[0],q[1],[V((p.x,p.y,p.z+HF*hs(p.y))) for p in q[2]],q[3],q[4],q[5]) if min(p.y for p in q[2])<G['ch']+104 else q
    for n,(pr,p) in list(B.N.items()): B.N[n]=(pr,V((p.x,p.y,p.z+HF*hs(p.y))))
if STEP>2: EX('tsubasa')
if STEP>2 and AN==3: EX('ken')
if 0: exec(compile(open('/home/claude/boss/an/fuku.py').read(),'fuku','exec'))
if os.environ.get('SPY'):
    T_=[(i,q[0],q[1],BVHTree.FromPolygons(q[2],q[3])) for i,q in enumerate(B.P)]
    for z,y in ((-87,398),(-100,372),(-70,395),(-120,400),(-140,385),(-95,398),(-155,375)):
        for sd in (1,-1):
            H=[]
            for i,b,m,tr in T_:
                h=tr.ray_cast(V((X+sd*500,y,z)),V((-sd,0,0)))
                if h[0] is not None: H.append((round(h[3],1),i,b,m,round(h[1].x*sd,2)))
            print('SPY',(z,y,sd),sorted(H)[:3],'髪の始まり',KB0)
B.finish_ao(44); B.save3(f'/home/claude/game/out/b_{n_}.glb')
