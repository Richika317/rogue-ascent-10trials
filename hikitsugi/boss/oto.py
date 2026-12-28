# 効果音を全部つくる: 録音の音(boss/oto_moto) + 物の鳴り方の計算(金属・ガラス・雷・炎・岩・風) + 部屋のひびき
# 電子音(一定の高さのピー)は 使わない。 python3 boss/oto.py [名前...]
import subprocess,json,sys,zlib,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
M='/home/claude/boss/oto_moto/'; A='/home/claude/game/audio/'; R=44100; rg=np.random.default_rng(1); np.seterr(all='ignore')
def raw(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def L(n,a=0,b=None,rate=1.,rev=False):
    x=raw(M+n+'.mp3')[int(a*R):None if b is None else int(b*R)]
    if rate!=1: i=np.arange(0,len(x)-1,rate); x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    x=x[::-1].copy() if rev else x.copy(); k=min(160,len(x)//4); x[:k]*=np.linspace(0,1,k)[:,None]; k=min(1300,len(x)//4); x[-k:]*=np.linspace(1,0,k)[:,None]; return x/max(1e-6,np.abs(x).max())
F_=lambda t,f:lambda x:sosfilt(butter(2,np.clip(f,20,20000),t,fs=R,output='sos'),x,axis=0)
hp=lambda x,f:F_('hp',f)(x); lp=lambda x,f:F_('lp',f)(x); bp=lambda x,a,b:hp(lp(x,b),a)
T_=lambda n:np.arange(n)/R
def nz(T,w=1.): n=int(T*R); a,b=rg.normal(size=n),rg.normal(size=n); return np.stack([a,a*(1-w)+b*w],1)
def env(x,*P): t=T_(len(x)); return x*np.interp(t,[p[0] for p in P],[p[1] for p in P])[:,None]
def dec(x,t60,at=.002): t=T_(len(x)); return x*(np.clip(t/at,0,1)*np.exp(-6.9*t/t60))[:,None]
nrm=lambda x:x/max(1e-9,np.abs(x).max())
def mix(T,*P):
    o=np.zeros((int(T*R),2))
    for x,at,g in P: i=int(at*R); m=min(len(x),len(o)-i); o[i:i+max(0,m)]+=x[:max(0,m)]*g
    return o
def pan(x,p): return x*np.array([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)])*1.41
# ---- 物の鳴り方 ----
def modal(T,f0,ratio,t60,bright=1.,hit=.0015,spread=.004):
    """たたいた物: 倍音がそろわない たくさんの響き + 当たった瞬間のざらつき"""
    n=int(T*R); t=T_(n); o=np.zeros((n,2))
    for i,r in enumerate(ratio):
        for d in (-1,1):
            f=f0*r*(1+d*spread*rg.uniform(.3,1)); 
            if f>17000: continue
            a=bright**i*rg.uniform(.5,1)/(1+i*.12); q=t60*rg.uniform(.7,1.2)/(1+(f/3500)**1.1); s=a*np.exp(-6.9*t/max(.02,q))*np.sin(2*np.pi*f*t+rg.uniform(0,6.28)); g=rg.uniform(.3,.7); o[:,0]+=s*g; o[:,1]+=s*(1-g)
    k=dec(nz(max(hit*8,.004)),hit*4,.0002); y=np.stack([fftconvolve(o[:,c],k[:,c])[:n] for c in (0,1)],1); return nrm(y)
BLADE=[1,2.32,2.756,3.41,4.27,5.404,6.13,7.02,8.93,10.4,11.9,13.3,15.1]; PLATE=[1,1.52,1.99,2.43,2.95,3.31,3.98,4.56,5.21,5.93,6.7,7.6,8.4,9.5]; BELL=[.5,1,1.19,1.5,2,2.51,2.66,3.01,4.17,5.43,6.8]; GLASS=[1,1.83,2.61,3.77,4.9,6.2,7.7]
def metal(T,f,t60,b=.9): return nrm(modal(T,f,BLADE,t60,b)+.45*dec(hp(nz(T),3500),.03,.0003)*3/3)
def shards(T,n,f=(2200,8500),t0=0.,skew=2.2,t60=.18):
    """ガラス・氷のかけら: ばらばらの大きさのかけらが 次々に当たる"""
    o=np.zeros((int(T*R),2))
    for _ in range(int(n*2.2)):
        at=t0+(T-t0-.05)*rg.random()**(skew*2.1)*.7; x=modal(.3,rg.uniform(*f),GLASS,t60*rg.uniform(.6,1.8),.75,.002); g=rg.uniform(.35,1.); i=int(at*R); m=min(len(x),len(o)-i); o[i:i+m]+=pan(x[:m],rg.uniform(-.8,.8))*g*np.exp(-at*7)
    return nrm(o)
def debris(T,n,f=(180,1600),skew=1.6):
    """石のかけら・土"""
    o=np.zeros((int(T*R),2))
    for _ in range(n*7):
        at=max(.02,T-.16)*rg.random()**(skew*1.25); c=np.exp(rg.uniform(np.log(f[0]),np.log(f[1]*.8))); x=dec(bp(nz(.15),c*.5,c*1.8),rg.uniform(.06,.15),.009); i=int(at*R); m=min(len(x),len(o)-i); o[i:i+m]+=pan(nrm(x)[:m],rg.uniform(-.8,.8))*rg.uniform(.3,1.)*np.exp(-at*4.2/T)
    return nrm(o)
def thud(T,f=62,t60=.35,drop=1.9):
    """重い物が当たる低い音(高さは落ちて すぐ消える) + 土けむり"""
    n=int(T*R); t=T_(n); ph=2*np.pi*np.cumsum(f*(1+(drop-1)*np.exp(-t*38)))/R; b=np.sin(ph)*np.exp(-6.9*t/t60)*np.clip(t/.002,0,1); b=np.tanh(b*1.8); y=np.stack([b,b],1); return nrm(y*.8+nrm(dec(lp(nz(T),420),t60*.7))*.55+nrm(dec(bp(nz(T),500,2600),.045,.0004))*.35)
def whoosh(T,f0,f1,f2,pk=.45,q=.7,w=.8):
    """刃や体が 風を切る: 近づいて→遠ざかる"""
    n=int(T*R); u=np.linspace(0,1,n); fc=np.where(u<pk,f0+(f1-f0)*(u/pk)**1.6,f1+(f2-f1)*((u-pk)/(1-pk))**.7); x=nz(T,w); B=512; o=np.zeros((n+B*2,2)); W=np.hanning(B*2)
    for i in range(0,n,B):
        s=np.zeros((B*2,2)); g=x[i:i+B*2]; s[:len(g)]=g; S=np.fft.rfft(s*W[:,None],axis=0); fr=np.fft.rfftfreq(B*2,1/R); c=fc[min(i,n-1)]; H=1/(1+((np.log2(np.maximum(fr,1)/c))/q)**4); S*=H[:,None]; o[i:i+B*2]+=np.fft.irfft(S,axis=0)
    e=np.where(u<pk,(u/pk)**2.2,np.maximum(0,1-(u-pk)/(1-pk))**1.7); tb=1+.35*np.interp(u,np.linspace(0,1,14),rg.normal(size=14)); return nrm(o[:n]*(e*tb)[:,None])
def bolt(T,near=60.,seg=420,H=900.,rough=1.):
    """雷: 折れまがった長い道の あちこちから 衝撃波が ずれて届く"""
    n=int(T*R); o=np.zeros((n,2)); p=np.array([near,0.,0.]); d0=None
    N=int(.006*R)
    st=np.array([0,0,H/seg]); 
    for i in range(seg):      # 長さの ばらばらな衝撃波(同じ長さだと ブーという機械音になる)
        z=int(np.exp(rg.uniform(np.log(.00025),np.log(.0055)))*R)+4; w=np.zeros(N); w[:z]=np.linspace(1,-1,z)[:N]*np.hanning(z+2)[1:-1]**.35; w*=(z/60)**.35
        p=p+st+rg.normal(size=3)*np.array([1,1,.4])*H/seg*rough*1.5
        for c,ex in ((0,-6.),(1,6.)):
            d=np.hypot(np.hypot(p[0],p[1]-ex),p[2]); d0=d if d0 is None else min(d0,d); k=int((d-near*.9)/340*R)
            if 0<=k<n-N: o[k:k+N,c]+=w*near/d*rg.uniform(.3,1)*(1 if rg.random()<.5 else -1)
    t=T_(n); a=np.exp(-t*2.6)[:,None]; return nrm(o*a+lp(o,900)*(1-a)*1.3)      # 遠い音ほど こもる
def crack(T,n,f=(1500,9000),len_=.006,skew=1.):
    """ぱちぱち: 火の粉・放電"""
    o=np.zeros((int(T*R),2))
    for _ in range(n*6):
        at=(T-.05)*rg.random()**skew; c=rg.uniform(*f)*.8; x=nrm(dec(bp(nz(.04),c*.45,min(c*1.7,16000)),len_*rg.uniform(2,6),.0015)); i=int(at*R); o[i:i+len(x)][:]+=(pan(x,rg.uniform(-.9,.9))*rg.uniform(.25,1.))[:len(o)-i]
    return nrm(o)
def flame(T,lo=60,hi=1400,flick=11):
    """炎のうなり: ゆらぐ低いごうごう"""
    x=nz(T); n=len(x); k=int(T*flick)+3; g=np.interp(np.arange(n),np.linspace(0,n,k),np.abs(rg.normal(1,.45,k))); y=nrm(bp(x,lo,hi))+.35*nrm(bp(nz(T),hi,hi*3.5)); return nrm(y*g[:,None])
# ---- ひびき ----
def room(x,T=.9,wet=.3,dark=1.,pre=.009,tail=None):
    n=int(T*R); t=T_(n); ir=np.zeros((n,2))
    for a,b,k in ((90,400,1.),(400,1600,.85),(1600,5000,.55*dark),(5000,12000,.3*dark)): ir+=bp(rg.normal(size=(n,2)),a,b)*np.exp(-6.9*t/(T*k))[:,None]*(1.2 if a<500 else 1.)
    for _ in range(9): i=int(rg.uniform(.004,.05)*R); ir[i,rg.integers(2)]+=rg.uniform(.5,1.6)*3
    ir/=np.sqrt((ir**2).sum(0).mean()); m=int((T if tail is None else tail)*R); d=np.pad(x,((0,m),(0,0))); y=np.pad(x,((int(pre*R),0),(0,0))); w=np.stack([fftconvolve(y[:,c],ir[:,c])[:len(d)] for c in (0,1)],1); w=np.pad(w,((0,len(d)-len(w)),(0,0))); return d+w*wet
def loud(x):
    y=hp(x,90)+.6*hp(x,1800); k=int(.08*R); p=np.convolve((y**2).mean(1),np.ones(k)/k,'same'); return p.max()**.5
def out(n,x,ref=None,g=1.):
    """音の大きさは 前の音に合わせる(ゲームの中の つり合いを くずさない)"""
    e=np.abs(x).max(1); last=np.where(e>e.max()*.0025)[0][-1]; x=x[:last+1]; k=min(int(.12*R),len(x)//3); x=x.copy(); x[-k:]*=(np.linspace(1,0,k)**2)[:,None]; x=hp(x,28); q=(loud(raw(M+ref+'.mp3')) if isinstance(ref,str) else ref)*g; 
    for _ in range(4): x=x*q/loud(x); x=np.where(np.abs(x)>.6,np.sign(x)*(.6+.37*np.tanh((np.abs(x)-.6)/.37)),x)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','44100','-ac','2','-i','-','-c:a','libmp3lame','-b:a','112k',A+n+'.mp3'],input=x.astype(np.float32).tobytes()); m=x.mean(1); S=np.abs(np.fft.rfft(m))**2; f=np.fft.rfftfreq(len(m),1/R); F=S[(f>150)&(f<8000)]; k=max(1,len(F)//120); G=F[:len(F)//k*k].reshape(-1,k).sum(1); print(f'{n:9s}{len(x)/R:5.2f}s 最大{np.abs(x).max():.2f} 大きさ{loud(x):.3f} 重心{int((S*f).sum()/S.sum()):5d} 一音集中{np.sort(G)[::-1][:4].sum()/G.sum():.2f}'); D.append(n)
D=[]; W={}
def oto(*N):
    def w(f): 
        for n in N: W[n]=f
        return f
    return w
# ==== 剣・杖 ====
@oto('sw1','sw2','sw3','sw4','sw5')
def _(n):
    i=int(n[2]); T=[.30,.33,.46,.52,.31][i-1]; f=[3000,2600,2100,1500,3300][i-1]; o='sw%d'%min(i,4) if i<5 else 'sw1'
    x=mix(T+.12,(whoosh(T,500,f,420,.38,.75),0,.9),(whoosh(T*.8,1800,f*2.4,1500,.40,.5),.01,.38),(L(o,rate=.94 if i==5 else 1.),0,.6),(dec(modal(T,2350+130*i,BLADE,.28,.92),.25,.03),T*.25,.055))
    if i==3: x=mix(T+.2,(x,0,1),(whoosh(.26,500,2400,500,.4),.17,.7))
    if i==4: x=mix(T+.2,(x,0,1),(whoosh(.5,120,520,90,.42,.9),0,.8))
    out(n,room(x,.5,.16),o,1.05)
@oto('st1','st2')
def _(n): i=int(n[2]); out(n,room(mix(.4,(whoosh(.3,400,1900+250*i,350,.36),0,.8),(L(n),0,.8),(shards(.35,9,(2600,7000),.05,1.4,.12),.03,.16)),.6,.2),n)
@oto('sth1','sth2')
def _(n): i=int(n[3]); out(n,room(mix(.7,(L(n),0,.75),(thud(.35,95,.16),0,.45),(crack(.5,46,(1500,8000),.005,1.8),0,.4),(dec(bolt(.5,26,150,220),.35),0,.45)),.7,.24),n)
@oto('stb')
def _(n): out(n,room(mix(1.5,(L(n),0,.7),(thud(.9,52,.5),0,.75),(dec(bolt(1.2,40,300,500),.9),0,.6),(flame(1.,70,900),.02,.0),(debris(1.1,40),.05,.3)),1.3,.3),n)
# ==== 当たった音 ====
@oto('hit1','hit2','hit3','hit4')
def _(n):
    i=int(n[3]); o='hit%d'%min(i,3); x=mix(.6,(L(o,rate=.93 if i==4 else 1.),0,.62),(thud(.3,[88,78,96,84][i-1],.13),0,.6),(metal(.5,[1150,1480,980,1310][i-1],.32,.9),.001,.26),(dec(bp(nz(.12),700,5200),.05,.0004)*.25,0,1.),(crack(.3,14,(2500,9000),.004,2.),.005,.16)); out(n,room(x,.55,.2),o)
@oto('crit')
def _(n): out(n,room(mix(1.1,(L(n),0,.7),(thud(.7,56,.34),0,.8),(metal(1.,820,.75,.93),.002,.34),(dec(bolt(.6,22,160,200),.4),0,.42),(debris(.8,26),.03,.22),(shards(.7,14,(3000,8500),.02),.02,.13)),1.1,.28),n)
@oto('triple')
def _(n): out(n,room(mix(.7,(whoosh(.24,900,4200,700,.35),0,.6),(L(n),0,.6),(metal(.6,1700,.4),.03,.3),(thud(.3,90,.14),.03,.5)),.7,.24),n)
@oto('hurt')
def _(n): out(n,room(mix(.7,(L(n,0,.26),0,.6),(thud(.45,70,.22),0,.85),(dec(bp(nz(.3),250,1800),.11,.001)*.3,0,1.),(debris(.45,18,(300,2200)),.03,.25)),.6,.2),n)
@oto('fatehit')
def _(n): out(n,room(mix(1.8,(L('crit'),0,.55),(thud(1.,46,.55),0,1.),(bolt(1.4,30,320,420),0,.6),(metal(1.2,640,.9,.94),0,.32),(L('impact',.12,1.6),.02,.45),(debris(1.4,60),.06,.32)),1.6,.33),'crit',1.15)
# ==== 防ぐ ====
@oto('guard','guard2')
def _(n): i=len(n)>5; out(n,room(mix(.8,(metal(.8,760 if i else 690,.42,.92),0,.75),(L('guard',rate=1.06 if i else 1.),0,.5),(thud(.25,120,.1),0,.5),(crack(.25,16,(3000,10000),.004,2.),0,.2)),.7,.22),'guard')
@oto('jguard')
def _(n): out(n,room(mix(1.7,(metal(1.6,1320,1.5,.96),0,.7),(metal(1.4,1985,1.2,.95),.004,.4),(L(n,0,.32),0,.4),(thud(.5,58,.28),0,.8),(crack(.5,42,(3000,11000),.004,2.4),.004,.33),(whoosh(.7,3000,900,160,.05),.01,.3)),1.6,.36),n,1.05)
@oto('shield')
def _(n): out(n,room(mix(.9,(metal(.9,430,.6,.93),.05,.55),(whoosh(.24,250,1100,300,.6),0,.5),(L(n),.02,.35),(thud(.3,85,.15),.05,.5)),.8,.25),n)
@oto('bash')
def _(n): out(n,room(mix(1.4,(L(n),0,.6),(metal(1.,350,.7,.93),0,.55),(thud(.8,50,.42),0,.9),(debris(1.,30),.04,.28)),1.3,.3),n)
# ==== 動き ====
@oto('jdodge')
def _(n): out(n,room(mix(1.5,(whoosh(.4,500,3000,200,.3),0,.6),(whoosh(1.1,1400,320,90,.1,.8),.12,.7),(L(n),0,.35),(thud(.6,42,.4),.14,.45)),1.6,.36),n)
@oto('dodge','dodge2')
def _(n): i=len(n)>5; out(n,room(mix(.42,(whoosh(.3,260,1300 if i else 1100,200,.33,.9),0,.8),(dec(bp(nz(.2),900,4500),.09,.012)*.16,0,1.),(debris(.2,14,(400,2600)),.11,.22),(L('dodge'),0,.25)),.4,.13),'dodge')
@oto('dash')
def _(n): out(n,room(mix(.6,(whoosh(.45,160,1500,180,.28,1.),0,.9),(thud(.2,85,.09),0,.35),(debris(.3,16,(300,2400)),.02,.22),(L(n),0,.3)),.5,.16),n)
@oto('jump')
def _(n): out(n,room(mix(.4,(whoosh(.33,220,900,300,.35,.9),.02,.8),(debris(.16,14,(300,2400)),0,.5),(L(n),0,.35)),.4,.12),n)
@oto('land')
def _(n): out(n,room(mix(.45,(thud(.25,78,.11),0,.8),(debris(.3,26,(250,2600)),.005,.5),(L(n),0,.4)),.45,.15),n)
@oto('step1','step2','step3','step4')
def _(n): i=int(n[4]); out(n,room(mix(.2,(thud(.12,[105,96,112,100][i-1],.05),0,.6),(debris(.13,13,(500,3800)),.003,.5),(dec(bp(nz(.08),1200,5200),.03,.001)*.14,.012,1.),(L('step%d'%((i-1)%2+1)),0,.5)),.3,.1),'step1')
@oto('heal')
def _(n): out(n,room(mix(1.9,(hp(L(n),1300),0,.7),(shards(1.5,30,(2400,6200),.02,1.1,.5),.03,.30),(whoosh(1.4,300,900,2200,.55,1.),0,.38),(modal(1.6,392,BELL,1.6,.8),.05,.12)),2.,.45),n)
@oto('warp')
def _(n): out(n,room(mix(.9,(whoosh(.34,200,3400,2600,.92,.9),0,.8),(thud(.4,60,.22),.31,.75),(L(n),0,.3),(crack(.4,24,(2000,9000),.004,1.8),.31,.28),(whoosh(.45,2200,500,120,.05),.31,.4)),1.,.32),n)
# ==== ボス ====
@oto('bswing','bswing2')
def _(n): i=len(n)>6; out(n,room(mix(.95,(whoosh(.72,70,620 if i else 520,60,.42,1.1),0,1.),(whoosh(.6,300,1900,260,.44,.8),.04,.45),(L('bswing'),0,.45)),.9,.24),'bswing')
def slam_(n,o,f,T,d): out(n,room(mix(T,(thud(1.1,f,.6,2.4),0,1.),(L(o),0,.5),(dec(bolt(.9,24,260,300),.6),0,.4),(debris(T-.1,d),.03,.5),(debris(T-.2,d//3,(60,300)),.05,.45)),1.4,.3),o)
@oto('slam','slam2')
def _(n): slam_(n,'slam',50 if len(n)<5 else 44,1.6,80)
@oto('quake','quake2')
def _(n): slam_(n,'quake',40 if len(n)<6 else 36,1.9,130)
@oto('judge')
def _(n): out(n,room(mix(3.4,(bolt(3.2,45,700,1500),0,.9),(thud(1.6,38,1.),0,.9),(L(n),0,.45),(debris(2.4,90),.08,.3),(flame(2.4,45,400)*1.,.05,.0)),2.4,.34),n)
@oto('roar')
def _(n): x=L(n); out(n,room(mix(2.6,(x,0,.8),(L(n,rate=.72),.01,.6),(env(lp(flame(1.7,60,700,19),900),(0,0),(.12,1),(1.1,.8),(1.7,0)),0,.4)),2.2,.32),n)
@oto('charge')
def _(n): out(n,room(mix(2.3,(env(whoosh(2.2,120,900,260,.72,1.2),(0,.4),(2.2,1)),0,.8),(env(flame(2.2,45,260,7),(0,0),(1.5,1),(2.2,0)),0,.6),(env(crack(2.1,90,(1200,7000),.005,.6),(0,.1),(1.8,1),(2.1,.1)),0,.24),(L(n),0,.35)),1.6,.3),n)
@oto('break')
def _(n): out(n,room(mix(2.4,(L(n),0,.5),(thud(1.2,44,.7,2.4),0,.9),(metal(1.6,310,1.2,.95),0,.35),(shards(1.7,60,(1500,7500),0,2.2,.25),.01,.55),(debris(2.,110),.03,.5)),1.8,.33),n)
@oto('impact')
def _(n): out(n,room(mix(2.8,(L(n),0,.5),(thud(1.4,42,.8,2.6),.13,1.),(bolt(2.,26,460,700),.13,.6),(env(flame(1.8,50,1100),(0,1),(1.8,0)),.15,.45),(debris(2.4,120),.18,.45)),2.,.33),n)
# ==== 属性 ====
def fire_(n,k): out(n,room(mix(1.7,(env(flame(1.5,55,1200,13),(0,0),(.05,1),(.3,.7),(1.5,0)),0,.9),(thud(.7,54+6*k,.38),0,.75),(whoosh(.7,160,900,120,.18,1.2),0,.5),(crack(1.5,120,(900,7000),.006,1.3),.03,.42),(L('fire'),0,.4)),1.1,.24),'fire')
@oto('fire','fire2')
def _(n): fire_(n,len(n)>4)
def ice_(n,k): out(n,room(mix(1.5,(shards(1.3,70,(1700,8200) if k else (2000,9000),0,2.4,.2),0,.6),(L('ice',.28),0,.55),(crack(.3,30,(1200,6000),.005,2.),0,.4),(thud(.3,130,.12),0,.4),(debris(1.1,30,(900,5000)),.05,.25)),1.3,.3),'ice')
@oto('ice','ice2')
def _(n): ice_(n,len(n)>3)
def thn(n,k): out(n,room(mix(2.2,(bolt(2.,14 if k else 18,520,650,1.2),0,1.),(crack(.35,60,(2000,11000),.004,1.6),0,.55),(dec(hp(nz(.2),1500),.05,.0004)*.25,0,1.),(L('thunder'),0,.28),(thud(1.,46,.5),.006,.5)),1.8,.28),'thunder')
@oto('thunder','thunder2')
def _(n): thn(n,len(n)>7)
@oto('lightning')
def _(n): out(n,room(mix(2.7,(bolt(2.5,12,800,900,1.4),0,1.),(bolt(2.,70,400,1200),.07,.4),(crack(.7,130,(2000,12000),.004,1.8),0,.6),(L(n,0,1.5),0,.22),(thud(1.2,42,.7),.004,.6)),2.2,.3),n)
@oto('laser')
def _(n): out(n,room(mix(1.7,(env(flame(1.4,70,2600,31),(0,0),(.03,1),(1.,.85),(1.4,0)),0,.8),(env(crack(1.3,260,(1500,10000),.004),(0,1),(1.3,.2)),0,.55),(dec(bolt(1.,18,260,350),.7),0,.7),(env(whoosh(1.4,1600,2600,900,.2,.5),(0,1),(1.4,.4)),0,.35),(thud(.8,48,.5),0,.6)),1.2,.27),n)
@oto('shot')
def _(n): out(n,room(mix(.45,(whoosh(.3,1400,2300,350,.12,.7),0,.75),(thud(.18,140,.08),0,.5),(crack(.25,20,(1800,8000),.004,1.6),0,.35),(L(n),0,.4)),.5,.2),n)
@oto('meteor')
def _(n): out(n,room(mix(4.2,(env(whoosh(.75,300,1400,200,.8,1.2),(0,.3),(.75,1)),0,.7),(L(n),0,.5),(thud(1.8,36,1.2,2.8),.55,1.),(bolt(2.8,22,700,1100),.55,.6),(env(flame(3.,45,1000),(0,1),(3.,0)),.55,.55),(debris(3.2,170),.62,.45)),2.6,.33),n)
@oto('frost')
def _(n): out(n,room(mix(3.,(L(n),0,.5),(shards(2.4,120,(1800,9000),0,1.1,.3),.05,.55),(crack(1.6,120,(900,5000),.006,.8),0,.45),(env(whoosh(2.2,500,1600,500,.4,1.),(0,1),(2.2,1)),0,.4),(thud(.8,60,.4),.0,.35)),2.2,.36),n)
@oto('shatter')
def _(n): out(n,room(mix(1.6,(shards(1.5,110,(1600,8800),0,2.4,.22),0,.75),(L(n),0,.45),(crack(.2,26,(1500,8000),.005,2.),0,.5),(thud(.35,110,.15),0,.45)),1.5,.32),n)
@oto('burst')
def _(n): out(n,room(mix(2.2,(thud(1.2,48,.65,2.6),0,.95),(bolt(1.6,20,380,520),0,.6),(whoosh(1.2,250,2200,160,.12,1.2),0,.65),(env(flame(1.5,60,1500),(0,1),(1.5,0)),0,.4),(crack(1.3,90,(1500,9000),.005,1.8),.02,.35),(L(n,0,.12),0,.3)),1.7,.32),n)
@oto('cast')
def _(n): out(n,room(mix(2.2,(whoosh(1.9,220,1500,400,.5,1.),0,.7),(shards(1.7,34,(2300,6800),.05,.9,.45),.05,.32),(lp(L(n),1500),0,.4),(env(flame(1.8,50,300,8),(0,0),(.8,1),(1.8,0)),0,.4)),2.,.42),n)
@oto('cutin')
def _(n): out(n,room(mix(1.9,(L(n),0,.6),(whoosh(.75,200,3600,2600,.93,1.),0,.55),(thud(1.,44,.6,2.4),.70,.9),(metal(1.2,900,1.,.95),.70,.30),(dec(bolt(.9,24,260,300),.7),.70,.4)),1.8,.33),n)
@oto('jj')
def _(n): out(n,room(mix(.9,(metal(.8,2150,.75,.95),.05,.5),(whoosh(.35,900,5200,1500,.35,.7),0,.6),(thud(.3,75,.16),.05,.6),(L(n),0,.2)),1.,.33),n)
# ==== あぶない合図(4つとも ちがう物の音) ====
@oto('warn')
def _(n): out(n,room(mix(.6,(metal(.55,2480,.42,.95),0,.8),(metal(.4,3650,.3,.93),.005,.35),(whoosh(.16,2500,6000,2500,.4,.5),0,.3)),.8,.28),n)      # 刃の光: キン
@oto('warnred')
def _(n): d=lambda f:nrm(modal(.4,f,[1,1.59,2.14,2.3,2.65,2.92],.3,.7,.004))*.7+thud(.4,f*.9,.2)*.7; out(n,room(mix(.7,(d(98),0,.8),(d(88),.13,1.),(env(bp(flame(.6,70,500,24),70,700),(0,1),(.6,0)),0,.4)),.9,.28),n)      # 太鼓 ドドン
@oto('warnlow')
def _(n): out(n,room(mix(.65,(env(debris(.55,70,(250,2600),.7),(0,.3),(.45,1),(.55,.3)),0,.8),(env(whoosh(.5,160,900,1500,.85,.9),(0,1),(.5,1)),0,.6),(thud(.3,66,.16),0,.55)),.6,.2),n)      # 地面を走る ザザッ
@oto('warnwide')
def _(n): out(n,room(mix(1.4,(modal(1.3,138,BELL,2.2,.9,.004),0,.7),(modal(1.2,205,PLATE,1.4,.9,.004),.0,.3),(thud(.7,50,.4),0,.55),(whoosh(.7,120,700,200,.8,1.1),0,.35)),1.8,.36),n)      # 大きな鐘 ゴーン
# ==== ボタン・勝ち負け ====
@oto('ok')
def _(n): out(n,room(mix(.3,(metal(.28,1650,.16,.88),.016,.45),(thud(.09,210,.035),0,.5),(dec(bp(nz(.05),1500,6500),.018,.0005)*.3,0,1.),(dec(bp(nz(.05),2200,8000),.02,.0005)*.22,.034,1.)),.5,.2),n)      # 金具が はまる カチッ
@oto('can')
def _(n): out(n,room(mix(.25,(thud(.1,150,.045),0,.7),(dec(bp(nz(.06),500,2600),.03,.0008)*.35,0,1.),(debris(.12,8,(500,2400)),.02,.3)),.4,.16),n)      # 木の ことっ
@oto('win')
def _(n): d=lambda f:nrm(modal(.9,f,[1,1.5,1.99,2.44,2.89],.8,.7,.005))*.8+thud(.9,f*.6,.35)*.5; out(n,room(mix(3.2,(d(98),0,.6),(d(98),.17,.5),(d(131),.34,.9),(np.pad(nrm(dec(modal(2.2,2900,PLATE,1.6,.98,.02)+.5*nrm(hp(nz(2.2),4200)),1.5,.004)),((int(.34*R),0),(0,0))),0,.22),(modal(2.4,392,BELL,2.6,.85),.34,.35),(modal(2.2,587,BELL,2.2,.85),.36,.25),(L(n),0,.32),(shards(1.8,30,(2600,7000),0,1.2,.5),.36,.18)),2.4,.4),n)
@oto('lose')
def _(n): out(n,room(mix(3.4,(modal(3.2,73,PLATE,3.4,.88,.006),0,.8),(modal(3.,110,BELL,3.,.85,.006),.02,.35),(thud(1.2,40,.8),0,.6),(whoosh(2.8,700,300,80,.15,1.1),.1,.4)),2.8,.42),n)
# ==== たまった時・ゲージ ====
@oto('ready')
def _(n): out(n,room(mix(.9,(metal(.8,1870,.7,.95),.05,.45),(whoosh(.3,900,4600,1500,.4,.6),0,.5),(hp(L('heal',0,.5),1300),.04,.6),(shards(.8,16,(3000,8000),0,1.3,.35),.05,.25)),1.1,.4),.17)
@oto('ult')
def _(n): out(n,room(mix(2.6,(whoosh(.56,150,3400,2600,.94,1.),0,.7),(thud(1.3,44,.8,2.6),.52,1.),(bolt(1.7,26,420,600),.52,.55),(metal(1.6,560,1.4,.95),.52,.35),(env(flame(1.8,55,1300),(0,1),(1.8,0)),.52,.5),(crack(1.6,90,(1800,9000),.005,1.5),.54,.3),(hp(L('heal',0,1.2),1300),.62,.6)),2.,.36),.30)
@oto('gshat')
def _(n): out(n,room(mix(1.4,(shards(1.3,95,(1700,9000),0,2.6,.22),0,.8),(L('ice',.30),0,.4),(crack(.18,24,(1500,8000),.005,2.),0,.5),(thud(.3,120,.12),0,.45)),1.1,.3),.20)
@oto('gcrack')
def _(n): out(n,room(mix(.55,(shards(.5,28,(2600,9500),0,2.4,.12),0,.8),(crack(.12,14,(2000,9000),.004,2.),0,.5),(thud(.15,150,.06),0,.3)),.5,.22),.13)
# ==== 元のローグアセント(Richika317/rogue-ascent)の音: 同じ場面には この音を そのまま使う。(元の名前, 速さ) は 元のゲームの SE と同じ ====
GEN=dict(sw1=('slash',1.),sw2=('slash',1.05),sw5=('slash',.96),sw3=('slash',.92),sw4=('slash',.85),triple=('slash',1.),hit1=('patk',1.),hit2=('patk',1.06),hit3=('pierce',1.),hit4=('patk',.95),crit=('crit',2.),
 hurt=('hurt',1.),guard=('def2',2.),guard2=('def2',1.9),dodge=('dodge2',2.),dodge2=('dodge2',1.9),jdodge=('evup',2.),heal=('heal2',1.5),fire=('fire',1.5),fire2=('fire',1.42),ice=('ice',1.),ice2=('ice',1.07),frost=('icem',1.),
 thunder=('bolt',2.),thunder2=('bolt',1.88),lightning=('bolt',2.),cast=('cast',1.),cutin=('cutin2',2.),roar=('roar',1.),ok=('dec',1.),can=('can',1.),lose=('lose2',.8),bossdie=('brk',.5),appear=('app',2.))
REF=dict(sw5='sw1',hit4='hit3',guard2='guard',dodge2='dodge',fire2='fire',ice2='ice',thunder2='thunder',bossdie=.34,appear=.20)
def gen_(k,rate):
    x=raw('/home/claude/boss/oto_genon/'+k+'.mp3'); e=np.abs(x).max(1); i=np.where(e>e.max()*.02)[0][0]; x=x[max(0,i-300):]
    if rate!=1: j=np.arange(0,len(x)-1,rate); x=(lp(x,20000/rate) if rate>1 else x); x=np.stack([np.interp(j,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    return x
def g_w(n): out(n,gen_(*GEN[n]),REF.get(n,n))
for n in GEN: W[n]=g_w
_im=W['impact']
@oto('impact')
def _(n):      # 元のアストインパクト: 斬る音を2回 重ねる
    s=gen_('slash',1.); out(n,room(mix(2.8,(nrm(s),.03,.45),(nrm(s),.14,.45),(L(n),0,.5),(thud(1.4,42,.8,2.6),.13,1.),(env(flame(1.8,50,1100),(0,1),(1.8,0)),.15,.45),(debris(2.4,120),.18,.35)),2.,.33),n)
# ---- 計算で作った金属音(metal)は 使わない: 12/28 「最悪すぎる」 → 録音の音だけを重ねる ----
gn=lambda k,r=1.,t=None:(lambda x:nrm(x if t is None else fo(x,t)))(gen_(k,r))
def fo(x,t): u=T_(len(x)); return x*(np.clip(1-u/t,0,1)**1.4)[:,None]
W['shield']=lambda n:out(n,room(mix(.6,(gn('rustle',1.5,.34),0,.8),(gn('def2',1.35,.22),.09,.42)),.35,.10),'shield',.5)      # 布と革がこすれて 盾が コッと止まる
W['bash']=lambda n:out(n,room(mix(1.5,(L('bash'),0,.8),(gn('patk'),0,.4),(gn('hurt'),0,.6)),.9,.18),'bash')
W['jguard']=lambda n:out(n,room(mix(1.3,(L('jguard',0,.35),0,.6),(gn('def2',1.5),0,.8),(gn('crit',1.5),.0,.5)),1.,.26),'jguard')
W['break']=lambda n:out(n,room(mix(2.4,(L('break'),0,.8),(gn('hurt',.7),0,.6),(debris(1.6,60),.05,.22)),1.2,.2),'break')
W['jj']=lambda n:out(n,room(mix(.7,(L('jj'),0,.8),(gn('evup',2.),0,.35)),.6,.18),'jj')
W['warn']=lambda n:out(n,L('warn'),'warn')
W['fatehit']=lambda n:out(n,room(mix(1.8,(L('crit'),0,.7),(gn('patk'),0,.5),(L('impact',.12,1.6),.02,.7)),1.1,.2),'crit',1.15)
W['ready']=lambda n:out(n,gn('bup',2.),.07)
W['ult']=lambda n:out(n,room(mix(2.4,(gn('bup',1.3),0,.7),(L('impact',.12,1.8),.42,.8),(gn('fire',1.3),.42,.45)),1.2,.2),.27)
# ==== 足音: 録音の足音(oto_moto/step1,2)を 重さに合わせて ゆっくり・低くして 重ねる ====
def sp_(i,r): return L('step%d'%(i%2+1),rate=r*[1,1.05,.95,1.1][i%4])
for i_ in range(4):
    W['step%d'%(i_+1)]=lambda n,i=i_:out(n,room(mix(.3,(sp_(i,1.),0,.9),(lp(sp_(i+1,.8),700),0,.5)),.3,.08),'step1',1.)      # 自分: 石の床
for i_ in range(3):
    W['fth%d'%(i_+1)]=lambda n,i=i_:out(n,room(mix(1.1,(sp_(i,.55),0,1.),(hp(lp(sp_(i+1,.36),900),70),0,.7),(hp(lp(L('slam',0,.6,.9),900),70),0,.45),(debris(.7,16,(200,1500)),.04,.22)),.9,.2),.22)      # 岩・竜・オーク: ズシン
    W['fta%d'%(i_+1)]=lambda n,i=i_:out(n,room(mix(.7,(sp_(i,.68),0,.8),(lp(sp_(i+1,.45),600),0,.8),(gn('rustle',1.2+.12*i,.24),.02,.28)),.6,.16),.17)      # 鎧の人: ザッ(布と革)
    W['ftp%d'%(i_+1)]=lambda n,i=i_:out(n,room(mix(.45,(lp(sp_(i,.72),1500),0,.9),(lp(sp_(i+1,.5),400),0,.7)),.4,.1),.13)      # 獣の足: やわらかい
# ==== 振り・ジャンプ: 「聞こえない」と言われたので 大きくして 振り始めに鳴らす(12/28)。元のゲームの slash / whiff2 / rustle ====
for n_,(r_,g_) in dict(sw1=(1.,.24),sw2=(1.05,.24),sw5=(.96,.24),sw3=(.92,.26),sw4=(.85,.30)).items():
    W[n_]=lambda n,r=r_,g=g_:out(n,mix(.75,(gn('whiff2',1.45*r),0,.55),(gn('slash',r),.0,.8)),g)
for i_ in (0,1): W['st%d'%(i_+1)]=lambda n,i=i_:out(n,mix(.6,(gn('whiff2',1.25+.12*i),0,.8),(L('st%d'%(i+1)),.02,.5)),.23)
for i_ in (0,1): W['bswing'+('2' if i_ else '')]=lambda n,i=i_:out(n,room(mix(1.2,(gn('whiff2',.62+.06*i),0,.9),(L('bswing'),0,.7),(lp(gn('slash',.6),2500),.05,.35)),.8,.18),.30)
W['jump']=lambda n:out(n,mix(.45,(gn('rustle',1.35,.3),0,.6),(L('jump'),0,.8),(gn('whiff2',1.7),.02,.45)),.20)
W['land']=lambda n:out(n,room(mix(.5,(L('land'),0,.9),(sp_(0,.7),0,.7),(gn('rustle',1.2,.22),.01,.35)),.4,.1),.19)
for i_ in range(4): W['step%d'%(i_+1)]=lambda n,i=i_:out(n,room(mix(.3,(sp_(i,1.),0,.9),(hp(sp_(i+1,1.5),500),0,.4)),.3,.08),.10)
# ==== エルフィンの魔法: 元のゲームの魔法の録音だけ(12/28 「直接杖で攻撃しないので魔法の音がいい」)。mr=杖から出る mh=当たる  0炎 1氷 2雷 3風 ====
def sg(k,a,b,r=1.,at=.008,dc=None):      # 録音の a〜b秒を 切り出し、速さ r、出だし at、消え方 dc
    x=raw('/home/claude/boss/oto_genon/'+k+'.mp3')[int(a*R):int(b*R)]
    if r!=1: x=lp(x,20000/r) if r>1 else x; j=np.arange(0,len(x)-1,r); x=np.stack([np.interp(j,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    u=T_(len(x)); x=x*np.clip(u/at,0,1)[:,None]; return nrm(fo(x,dc or len(x)/R))
MR={0:lambda:mix(.6,(sg('fire',.15,1.2,1.7,.012,.42),0,1.),(sg('evup',.05,.5,1.5,.004,.25),0,.45)),
    1:lambda:mix(.6,(sg('icem',.15,.75,1.35,.03,.42),0,1.),(hp(sg('ice',.0,.3,1.2,.004,.22),1500),.02,.35)),
    2:lambda:mix(.45,(sg('bolt',.0,.8,2.2,.002,.28),0,1.),(sg('evup',.05,.4,2.,.004,.16),0,.3)),
    3:lambda:mix(.8,(sg('cast',.35,1.4,1.5,.07,.65),0,1.),(sg('whiff2',0,.19,.6,.02),.05,.6))}
MH={0:lambda:mix(1.1,(sg('fire',.2,1.7,1.35,.004,.95),0,1.),(sg('evup',.06,.7,1.05,.002,.45),0,.8),(lp(sg('crit',0,.4,.8,.001,.35),1200),0,.7)),
    1:lambda:mix(1.1,(sg('ice',.31,1.5,1.,.001,1.),0,1.),(sg('icem',.78,1.6,1.15,.004,.6),0,.55)),
    2:lambda:mix(.9,(sg('bolt',.0,1.6,1.8,.001,.7),0,1.),(sg('evup',.06,.6,1.2,.002,.35),0,.55),(hp(sg('crit',0,.3,1.6,.001,.12),2500),0,.4)),
    3:lambda:mix(1.,(sg('cast',.3,1.7,1.3,.02,.95),0,1.),(sg('whiff2',0,.19,.45,.01),0,.8),(sg('drn',0,.5,.9,.01,.45),0,.35)),
    4:lambda:mix(1.5,(sg('cast',.4,2.0,1.1,.004,1.3),0,.8),(sg('evup',.06,.75,.8,.002,.6),0,1.),(sg('fire',.2,1.8,1.2,.004,1.),0,.5),(lp(sg('crit',0,.45,.6,.001,.6),1000),0,.8))}
for k_ in MR: W['mr%d'%k_]=lambda n,k=k_:out(n,room(MR[k](),.5,.14),.18)
for k_ in MH: W['mh%d'%k_]=lambda n,k=k_:out(n,room(MH[k](),.8,.18),[.27,.27,.27,.24,.33][k])
for i_ in (0,1): W['st%d'%(i_+1)]=lambda n,i=i_:out(n,room(MR[3](),.5,.14),.18); W['sth%d'%(i_+1)]=lambda n,i=i_:out(n,room(mix(.7,(sg('evup',.06,.6,1.2+.1*i,.002,.4),0,1.),(sg('icem',.8,1.4,1.3,.004,.4),0,.4)),.6,.16),.26)
W['stb']=lambda n:out(n,room(MH[4](),.9,.2),.33)
W['para']=lambda n:out(n,mix(.42,(sg('bolt',.2,.9,1.7,.004,.4),0,1.)),.12)
W['shatter']=lambda n:out(n,room(mix(1.5,(sg('ice',.31,1.55,.92,.001,1.3),0,1.),(sg('ice',.31,1.4,1.25,.001,.9),.05,.5),(sg('icem',.78,2.2,1.,.004,1.2),0,.6),(lp(sg('crit',0,.45,.7,.001,.4),1100),0,.6)),1.1,.22),.30)
# ==== 風(竜巻)の変化: 録音を 速さを変えながら再生して 音の高さが うねる(12/28 「風の音ちょっと変化も」) ====
def vs(k,a,b,rs,at=.02,dc=None,trem=0,tf=9):      # rs=[速さの変化], trem=ゆれ
    x=raw('/home/claude/boss/oto_genon/'+k+'.mp3')[int(a*R):int(b*R)]; q=np.interp(np.linspace(0,1,400),np.linspace(0,1,len(rs)),rs); pos=np.cumsum(np.interp(np.arange(int(len(x)/min(rs))),np.linspace(0,len(x)/np.mean(rs),400),q)); pos=pos[pos<len(x)-1]; y=np.stack([np.interp(pos,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    u=T_(len(y)); y=y*np.clip(u/at,0,1)[:,None]
    if trem: ph=2*np.pi*tf*u; y=np.stack([y[:,0]*(1-trem*.5*(1+np.sin(ph))),y[:,1]*(1-trem*.5*(1+np.sin(ph+2)))],1)      # 左右に 回る
    return nrm(fo(y,dc or len(y)/R))
WD=dict(mr3=lambda:mix(.8,(vs('cast',.3,1.5,[1.1,1.9],.06,.65),0,1.),(sg('whiff2',0,.19,.6,.02),.05,.5)),
 mr3b=lambda:mix(.8,(vs('cast',.6,1.9,[1.9,1.2],.03,.6),0,1.),(vs('grv2',.1,1.0,[1.8,2.4],.05,.4),.0,.35)),
 mr3c=lambda:mix(.8,(vs('cast',.4,1.7,[1.3,2.1,1.5],.05,.65,.5,13),0,1.),(sg('whiff2',0,.19,.45,.02),.08,.55)),
 mh3=lambda:mix(1.,(vs('cast',.3,1.8,[.9,1.7],.01,.9,.35,8),0,1.),(sg('whiff2',0,.19,.45,.01),0,.8)),      # 巻き上がる
 mh3b=lambda:mix(1.,(vs('cast',.5,2.0,[1.5,1.1,1.8],.01,.85,.75,11),0,1.),(vs('grv2',.2,1.3,[1.4,1.9],.01,.7),0,.4)),      # うずまく
 mh3c=lambda:mix(1.1,(vs('cast',.4,2.0,[2.0,1.0],.004,1.,.3,7),0,1.),(sg('whiff2',0,.19,.35,.005),0,.9),(sg('evup',.06,.6,1.1,.002,.4),0,.4)))      # 吹き抜ける
for k_ in WD: W[k_]=lambda n,k=k_:out(n,room(WD[k](),.7,.2),.18 if k[1]=='r' else .24)
for k_,r_ in (('0',.93),('1',1.08),('2',.9)): W['mr%sb'%k_]=lambda n,k=int(k_),r=r_:out(n,room(resp(MR[k](),r),.5,.14),.18); W['mh%sb'%k_]=lambda n,k=int(k_),r=r_:out(n,room(resp(MH[k](),r),.8,.18),.27)
def resp(x,r): j=np.arange(0,len(x)-1,r); return np.stack([np.interp(j,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
# ==== 風: 元のゲームの 本物の風(hv_wind, hv_blizz)を ふくらませて「ゴオッ」と吹かせる。cast で作った風は「変」と言われた(12/28) ====
def gust(k,a,T,r0,r1,pk,lo,hi,fall=1.6):
    x=raw('/home/claude/boss/oto_genon/hv_'+k+'.mp3')[int(a*R):]; n=int(T*R); u=np.linspace(0,1,n); rt=np.where(u<pk,r0+(r1-r0)*(u/pk)**.8,r1+(r0-r1)*((u-pk)/(1-pk))**.8); pos=np.cumsum(rt); pos=pos[pos<len(x)-1]; u=u[:len(pos)]; y=np.stack([np.interp(pos,np.arange(len(x)),x[:,c]) for c in (0,1)],1); e=np.where(u<pk,(u/pk)**1.5,np.maximum(0,1-(u-pk)/(1-pk))**fall)
    B=.5+.5*np.clip(e,0,1); return nrm((lp(hp(y,lo),hi)*B[:,None]+hp(y,hi)*(e**2)[:,None]*1.6)*e[:,None])
_ai=lambda T,pk:gust('blizz',1.,T,2.6,4.2,pk,250,5000,1.8)      # 風の「シュー」という高い所
WD=dict(mr3=lambda:mix(.62,(gust('wind',.3,.55,2.2,3.4,.35,120,2500),0,.9),(_ai(.5,.35),0,.6)),
 mr3b=lambda:mix(.62,(gust('wind',2.8,.55,2.6,3.0,.45,120,2800),0,.9),(_ai(.5,.45),0,.55)),
 mr3c=lambda:mix(.62,(gust('wind',6.3,.58,2.0,3.8,.3,120,2500),0,.9),(_ai(.52,.3),0,.6)),
 mh3=lambda:mix(1.,(gust('wind',.2,.9,1.5,2.6,.22,70,1800),0,1.),(gust('blizz',.5,.85,2.,3.4,.2,200,4500),0,.6),(lp(sg('hurt',0,.3,.7,.002,.25),300),0,.35)),
 mh3b=lambda:mix(1.,(gust('wind',4.,.9,1.8,2.3,.3,70,1900),0,1.),(gust('blizz',3.,.85,2.6,3.0,.3,200,5000),0,.6),(lp(sg('hurt',0,.3,.75,.002,.25),300),0,.3)),
 mh3c=lambda:mix(1.2,(gust('wind',6.3,1.1,1.3,2.9,.16,60,1800),0,1.),(gust('blizz',6.,1.0,1.8,3.8,.15,200,4500),0,.65),(lp(sg('hurt',0,.3,.6,.002,.28),300),0,.45)))
for i_ in (0,1): W['st%d'%(i_+1)]=lambda n,i=i_:out(n,room(WD[['mr3','mr3b'][i]](),.6,.14),.18)
W['parend']=lambda n:out(n,room(mix(1.1,(sg('bolt',.0,1.6,2.1,.001,.55),0,1.),(sg('bolt',.3,1.4,1.4,.002,.8),.03,.5),(sg('evup',.06,.7,1.3,.002,.4),0,.6),(lp(sg('crit',0,.45,.8,.001,.35),1000),0,.6)),.9,.2),.30)
# ==== 竜巻(12/28「もう少し気持ちよく」): 本物の風の 音の中心を 低→高→低と動かして「ゴォッ」と巻き上げ、左右に回す。当たりは重く、消え方はやわらかく ====
def uzu(k,a,T,f0,f1,pk,w,pan,fall=1.9,rt=1.7):
    x=raw('/home/claude/boss/oto_genon/hv_'+k+'.mp3')[int(a*R):]; n=int(T*R); x=np.interp(np.arange(n)*rt,np.arange(len(x)),x.mean(1)); N=2048; H=512; win=np.hanning(N); fr=np.fft.rfftfreq(N,1/R); y=np.zeros(n+N); g=np.zeros(n+N); p=np.concatenate([x,np.zeros(N)])
    for i in range(0,n,H):
        u=i/n; e=(u/pk)**.7 if u<pk else 1-((u-pk)/(1-pk))**.8; c=f0*(f1/f0)**e; S=np.fft.rfft(p[i:i+N]*win); m=np.exp(-(np.log2(np.maximum(fr,20)/c)/w)**2)+.12*np.exp(-(np.log2(np.maximum(fr,20)/(c*4))/1.3)**2); y[i:i+N]+=np.fft.irfft(S*m)*win; g[i:i+N]+=win**2
    y=y[:n]/np.maximum(g[:n],.3); u=np.linspace(0,1,n); e=np.where(u<pk,np.sin(u/pk*np.pi/2)**2,np.maximum(0,1-(u-pk)/(1-pk))**fall); q=np.sin(u*T*2*np.pi*1.9+pan)*.55*np.pi/4+np.pi/4; y=y*e; return nrm(np.stack([y*np.cos(q),y*np.sin(q)],1))
def tatsu(a,f1,pk,pan,T=1.35): return mix(T+.1,(uzu('wind',a,T,130,f1,pk,1.1,pan),0,1.),(uzu('blizz',a+.4,T*.9,500,f1*4.2,pk*.9,.9,pan+2.4,2.3,2.2),0,.42),(lp(sg('hurt',0,.4,.62,.002,.3),260),.03,.55),(lp(sg('crit',0,.6,.6,.003,.4),420),.05,.3))
for k_,v_ in dict(mh3=(.2,620,.24,0.),mh3b=(4.,760,.2,2.),mh3c=(6.3,540,.28,4.,1.6)).items(): W[k_]=lambda n,v=v_:out(n,room(tatsu(*v),1.2,.2),.25)
# ==== 竜巻を多段に(12/28「ザザザザって」): 風の「ザッ」を .09秒ごとに 左右交互に 吹かせ、下で うずの「ゴォ」を鳴らし続ける。粒が「カカカ」にならないよう 立ち上がりは丸く ====
def zaza(a,N=10,st=.09,f1=620,pan=0.):
    P=[(uzu('wind',a,N*st+.45,140,f1,.45,1.1,pan,1.6),0,.62)]
    for i in range(N):
        x=raw('/home/claude/boss/oto_genon/hv_blizz.mp3')[int((a*.3+.5+i*.61)*R):]; n=int(.17*R); rt=2.1+.9*i/N; x=np.interp(np.arange(n)*rt,np.arange(len(x)),x.mean(1)); t=np.arange(n)/R; e=np.minimum(1,t/.014)**1.2*np.exp(-np.maximum(0,t-.02)/.042); x=lp(hp(np.stack([x,x],1),420),5200)[:,0]*e; x=x/(np.abs(x).max()+1e-9); q=np.pi/4+(.42 if i%2 else -.42); P.append((np.stack([x*np.cos(q),x*np.sin(q)],1),i*st,.62+.28*i/N))
    P.append((lp(sg('crit',0,.6,.6,.003,.35),380),0,.4)); return mix(N*st+.6,*P)
for k_,v_ in dict(mh3=(.2,10,.09,620,0.),mh3b=(4.,10,.09,740,2.),mh3c=(6.3,10,.09,540,4.)).items(): W[k_]=lambda n,v=v_:out(n,room(zaza(*v),1.,.16),.25)
W['mh4']=lambda n:out(n,room(mix(1.5,(uzu('wind',1.,1.3,120,820,.16,1.1,1.),0,1.),(uzu('blizz',2.,1.1,500,3400,.12,.9,3.,2.4,2.2),0,.45),(lp(sg('crit',0,.9,.62,.002,.5),700),.02,.75),(lp(sg('hurt',0,.4,.6,.002,.3),260),.02,.6)),1.2,.2),.31)
# 技のカード: 原作の「カードをめくる音」に 小さな光の音
W['card']=lambda n:out(n,mix(.6,(raw('/home/claude/boss/oto_genon/se_flp.mp3'),0,1.),(sg('evup',.05,.5,1.5,.01,.3),.05,.22)),.13)
# 灯の光(札): 爆発ではなく 原作の回復の音を低くゆっくり + やわらかい風(12/28「爆発音になってない？」)
W['tomoshi']=lambda n:out(n,room(mix(1.7,(gn('heal2',.8),0,.8),(gn('hpup2',1.),.04,.35),(uzu('blizz',2.,1.1,700,2600,.25,1.,0.,2.,2.),0,.3)),1.2,.25),.17)
if __name__=='__main__':
    for n in sys.argv[1:] or W: rg=np.random.default_rng(zlib.crc32(n.encode())); W[n](n)
    j=json.load(open(A+'manifest.json'))
    for n in W: j['sfx'][n]=n+'.mp3'
    json.dump(j,open(A+'manifest.json','w'))
    if not sys.argv[1:]: print('全部で',len(W),'まだの音:',[k for k in j['sfx'] if k not in W])
