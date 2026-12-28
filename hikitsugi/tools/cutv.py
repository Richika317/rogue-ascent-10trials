# 撮った技をつなぎ, 効果音とBGMを重ねる: python3 cutv.py 番号 曲 出力
import re,sys,json,glob,subprocess,os,numpy as np
bi,bgm,out=sys.argv[1:4]; SR=44100; A='/home/claude/game/audio/'; man=json.load(open(A+'manifest.json')); VAR={k:re.findall(r"'(\w+)'",v) for k,v in re.findall(r"(\w+):\[([^\]]*)\]",re.search(r'const VAR=\{(.*?)\},vi',open('/home/claude/game/js/audio.js').read()).group(1))}; C={}
def dec(f):
    if f not in C: C[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    return C[f]
D=sorted(d for d in glob.glob(f'/home/claude/film/{bi}/*') if os.path.isdir(d)); fr=[];ev=[];t=0
for d in D:
    j=json.load(open(d+'/a.json')); F=sorted(glob.glob(d+'/*.jpg'))[:j['n']]; ev+=[(t+e[0],*e[1:]) for e in j['sl']]; fr+=F; t+=len(F)/30
N=int(t*SR)+SR; mix=np.zeros((N,2),np.float32); b=dec(A+man['bgm'].get(bgm,'bgm_'+bgm+'.mp3')); k=0
while k<N: n=min(len(b),N-k); mix[k:k+n]+=b[:n]*float(os.environ.get('BG','.34')); k+=n
last={};run={};GAP={k:float(v) for k,v in re.findall(r'(\w+):([.\d]+)',re.search(r'const GAP=\{(.*?)\};',open('/home/claude/game/js/audio.js').read()).group(1))}
from scipy.signal import butter,sosfilt
for i,(s,n,v,r) in enumerate(ev):
    mn=GAP.get(n,.035); gp=s-last.get(n,-9)
    if gp<mn-1e-6: continue
    last[n]=s; rep=run[n]=run.get(n,0)+1 if gp<mn*3.2 and mn>.05 and not re.match('st$|step|ft|bswing',n) else 0; n=VAR[n][i%len(VAR[n])] if n in VAR else n
    if n not in man['sfx']: continue
    w=dec(A+man['sfx'][n]); 
    if abs(r-1)>.02: x=np.arange(0,len(w)-1,r); i0=x.astype(int); w=w[i0]+(w[i0+1]-w[i0])*(x-i0)[:,None]
    if rep and mn>=.1:
        w=sosfilt(butter(2,2600-min(rep,5)*260,fs=SR,output='sos'),w,axis=0)*np.clip(np.arange(len(w))/SR/.035,0,1)[:,None]; v=v*max(.34,.62-rep*.05)
    a=int(s*SR); m=min(len(w),N-a); m>0 and mix.__setitem__(slice(a,a+m),mix[a:a+m]+w[:m]*v*.75)
L=int(t*SR); mix=mix[:L]; f=int(1.2*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]; mix=np.tanh(mix*1.05)
open('/tmp/fr.txt','w').write(''.join(f"file '{x}'\nduration {1/30:.6f}\n" for x in fr)); mix.astype(np.float32).tofile('/tmp/mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-r','30','-f','concat','-safe','0','-i','/tmp/fr.txt','-f','f32le','-ar',str(SR),'-ac','2','-i','/tmp/mix.f32','-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','20','-preset','medium','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out]); print(out,round(t,1),'s',os.path.getsize(out)//1024,'KB')
