# 録音の音(game/audio)を 重ねて 新しい効果音を作る。機械の「ピー」という音は使わない
import subprocess,json,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
A='/home/claude/game/audio/'; R=44100
def L(n,a=0,b=None,rate=1.):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A+n+'.mp3','-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float); x=x[int(a*R):None if b is None else int(b*R)]
    if rate!=1: i=np.arange(0,len(x)-1,rate); x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    k=min(200,len(x)//4); x[:k]*=np.linspace(0,1,k)[:,None]; return x
def hp(x,f): return sosfilt(butter(3,f,'hp',fs=R,output='sos'),x,axis=0)
def lp(x,f): return sosfilt(butter(3,f,'lp',fs=R,output='sos'),x,axis=0)
def fo(x,t0,t1):     # t0秒から t1秒で 消えていく
    t=np.arange(len(x))/R; return x*(np.clip((t1-t)/(t1-t0),0,1)**2)[:,None]
def fi(x,t): return x*(np.clip(np.arange(len(x))/R/t,0,1)**1.5)[:,None]
def mix(T,*P):
    o=np.zeros((int(T*R),2))
    for x,at,g in P: i=int(at*R); m=min(len(x),len(o)-i); o[i:i+m]+=x[:m]*g
    return o
rg=np.random.default_rng(5)
def room(x,T,wet,dark=6500,pre=.012):   # 石の広間の ひびき
    n=int(T*R); t=np.arange(n)/R; ir=lp(rg.normal(size=(n,2))*np.exp(-6.9*t/T)[:,None],dark); ir=hp(ir,250); ir/=np.sqrt((ir**2).sum()); y=np.pad(x,((int(pre*R),n),(0,0))); w=np.stack([fftconvolve(y[:,c],ir[:,c])[:len(x)+n] for c in (0,1)],1); d=np.pad(x,((0,n),(0,0))); return d+w[:len(d)]*wet
def out(n,x,pk,T):
    x=fo(x[:int(T*R)],T*.6,T); x=x/np.abs(x).max()*1.5; x=np.tanh(x)/np.tanh(1.5)*pk; f=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','44100','-ac','2','-i','-','-c:a','libmp3lame','-b:a','128k',A+n+'.mp3'],input=x.astype(np.float32).tobytes()); m=x.mean(1); S=np.abs(np.fft.rfft(m))**2; q=np.fft.rfftfreq(len(m),1/R); print(n,round(len(x)/R,2),'秒 rms',round(float((m**2).mean()**.5),3),'重心',int((S*q).sum()/S.sum()))
# スキル: 金属が ひかる すれ音 + 本物のきらめき
out('ready',room(mix(.7,(hp(L('heal',0,.5),1300),.03,2.4),(fo(hp(L('shield',0,.6,1.25),500),.05,.4),0,.55),(fo(hp(L('sw2'),900),.02,.2),0,.35)),.9,.55),.62,1.25)
# 必殺: 吸いこむ風 → 重い一発 → 火花と きらめき
out('ult',room(mix(2.1,(fi(L('cutin',.18,.70),.4),0,.7),(fo(L('impact',.12,1.9),.5,1.6),.46,.85),(fo(lp(L('crit'),5000),.2,.7),.47,.5),(fo(hp(L('lightning',0,.9),700),.1,.8),.48,.22),(fo(L('fire',0),.2,1.1),.5,.35),(hp(L('heal',0,1.2),1300),.62,1.7)),1.6,.5,5200),.92,2.7)
# ゲージの1本が 割れる
out('gshat',room(mix(1.1,(hp(L('ice',.30),700),0,.8),(hp(L('shatter',.05),1100),.01,1.3),(fo(lp(L('guard'),900),.02,.15),0,.45)),.8,.35,8000),.75,1.3)
# 自分のゲージが 割れる(短く 小さく)
out('gcrack',room(mix(.5,(fo(hp(L('ice',.32,.8,1.12),1500),.08,.42),0,.8),(fo(hp(L('shatter',.24,.7,1.1),1500),.05,.35),.015,.9)),.45,.25,8500),.6,.7)
# 追撃が 当たる音
out('fatehit',room(mix(1.2,(L('crit'),0,.9),(fo(L('impact',.12,1.2),.15,.8),.01,.6),(fo(hp(L('st2'),1500),.03,.3),0,.6)),.8,.3),.92,1.4)
f=A+'manifest.json'; j=json.load(open(f))
for n in ('ready','ult','gshat','gcrack','fatehit'): j['sfx'][n]=n+'.mp3'
json.dump(j,open(f,'w'))
