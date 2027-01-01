# 髪の外がわの ずれを 24方向で測って 髪だけを動かす(49章): python3 kami_muki.py 測る [モデル] / 直す 強さ
#  向きφ の ずれ = 角度aの絵の左はし と a+180 の絵の右はし の 2回測る。2回が近い所だけ信じる。顔・目・リボンは 動かさない
import sys,os,subprocess,json,struct,numpy as np,cv2
from scipy.ndimage import gaussian_filter1d as G1,gaussian_filter
T=1575.;B=(-230,1235,230,1600);AN=list(range(0,360,15));YS=np.arange(1290,1572,4.);NP_='/tmp/yy/kami_muki.npz'
def glb(f):
    b=open(f,'rb').read();L=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+L]);return j,bytearray(b[20+L+8:]),b
def pos(j,bn,mat):
    for m in j['meshes']:
        for p in m['primitives']:
            if j['materials'][p['material']]['name']==mat:
                a=j['accessors'][p['attributes']['POSITION']];v=j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride',12);n=a['count'];ix=(o+np.arange(n)[:,None]*s+np.arange(12)[None]).astype(int);return a,ix,np.frombuffer(bytes(np.frombuffer(bn,np.uint8)[ix].tobytes()),'<f4').reshape(n,3).copy()
def hakaru(M):
    src=open('/home/claude/shindan.py').read();g={};sys.argv=['x','/tmp/yy/_km.png',M,','.join(map(str,AN))]
    exec(src[src.index('import sys'):src.index('ft=ImageFont')],g);exec(src[src.index('iou='):src.index('ft=')] if 'iou=' in src else '',g)
    I,w,p,mm,Y,mask,bui,sh,iou=[g[k] for k in('I','w','p','mm','Y','mask','bui','sh','iou')];y1=Y(1300);E=np.full((len(AN),len(YS),2),np.nan);K=E.copy();D=[]
    for i,a in enumerate(AN):
        R=I[:,i*w:i*w+p].copy();N=I[:,i*w+p:i*w+2*p].copy();a0,b0=[(lambda m,u:cv2.morphologyEx((m&(1-u['黒'])&(1-u['赤'])),cv2.MORPH_OPEN,np.ones((9,9))))(mask(x),bui(x))[:y1] for x in(R,N)]
        a8,b8=[cv2.resize(q,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for q in(a0,b0)];best=max(((iou(sh(a8,dx,dy,0),b8),dx,dy) for dx in range(-40,41) for dy in range(-6,7)));_,dx,dy=max((iou(sh(a0,x,y,0),b0),x,y) for x in range(best[1]*4-4,best[1]*4+5,2) for y in range(best[2]*4-4,best[2]*4+5,2));D.append((round(dx*mm,1),round(dy*mm,1)))
        R=sh(R,dx,dy);ed=[]
        for x in(R,N):
            m=mask(x);u=bui(x);h=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((21,21)));e=np.full((len(YS),2),np.nan)       # 細い毛・アホ毛は 外す
            for k,y in enumerate(YS):
                q=np.where(h[Y(y)])[0]
                if len(q)<60:continue
                for s,(c,sg) in enumerate(((q.min(),1),(q.max(),-1))):
                    r=np.clip(c+sg*np.arange(3,16),0,p-1)
                    if (u['黒']|u['赤'])[Y(y),r].mean()<.1 and 8<c<p-8 and not (y<1400 and ((s==0 and 60<=a<=120) or (s==1 and 240<=a<=300))): e[k,s]=(c-p/2)*mm
            ed.append(e)
        E[i]=(ed[0]-ed[1])*np.array([-1,1]);K[i]=ed[1]      # + = 手本の方が 外
    np.savez(NP_,E=E,K=K,D=np.array(D));return E,K,D
def hyou(E):
    """E[角度,高さ,左右] → 向きφ(世界, 0..345)の表。左はし(−X)の向きは a, 右はしは a+180 の左と 同じ場所"""
    L=E[:,:,0];R=np.roll(E[:,:,1],-12,0);S=np.stack([L,R],-1);d=np.abs(L-R);ok=~np.isnan(S);w=ok.astype(float);w[(d>11)&ok.all(-1)]=.25;v=np.where(ok,S,0);sg=np.sign(L)*np.sign(R);W=w.sum(-1)*np.where((sg<0)&ok.all(-1),.5,1);V=(v*w).sum(-1)/np.maximum(1e-6,w.sum(-1));V=np.clip(V,-12,12)
    def bl(A):A=gaussian_filter(np.concatenate([A]*3,0),(0.9,2.6),mode=('wrap','nearest'));return A[24:48]
    return bl(V*W)/np.maximum(.12,bl(W)),d
if __name__=='__main__':
    if sys.argv[1]=='測る':
        E,K,D=hakaru(sys.argv[2] if len(sys.argv)>2 else 'astral')
    else: q=np.load(NP_);E,K,D=q['E'],q['K'],q['D']
    V,d=hyou(E);print('横ずれ',[tuple(x) for x in np.array(D)]);print('ずれの平均 %.2fmm  2回の差の真ん中 %.1fmm'%(np.nanmean(np.abs(E)),np.nanmedian(d)))
    print('向き\\高さ '+' '.join('%5d'%y for y in YS[::8]));[print('%4d     '%a+' '.join('%5.1f'%x for x in V[i,::8])) for i,a in enumerate(AN)]
    print('2回とも測れた所 %.0f%%  1回だけ %.0f%%'%(100*np.mean(~np.isnan(d)),100*np.mean(~np.isnan(E[:,:,0])^~np.isnan(np.roll(E[:,:,1],-12,0)))))
    # 向きの符号を 髪の点で確かめる
    j,bn,_=glb('game/models/astral.glb');_,_,P=pos(j,bn,'hair');print('髪の範囲',P.min(0).round(3),P.max(0).round(3))
    for sg in (1,-1):
        er=[]
        for i,a in enumerate(AN):
            t=np.radians(a)*sg;X=P[:,0]*np.cos(t)-P[:,2]*np.sin(t)
            for k in range(8,60,10):
                m=np.abs(P[:,1]*1000-YS[k])<4
                if m.any() and not np.isnan(K[i,k,0]): er.append(abs(X[m].min()*1000-K[i,k,0]))
                if m.any() and not np.isnan(K[i,k,1]): er.append(abs(X[m].max()*1000-K[i,k,1]))
        print('符号',sg,'合う度(mm) 真ん中',np.median(er).round(1))
    if sys.argv[1]=='直す':
        kt=float(sys.argv[2]);W=V.copy();al=np.array(AN)
        ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));W*=(ss((YS-1296)/40)*(1-ss((YS-1528)/30)))[None]      # 毛先・てっぺん
        da=np.abs((al-90+180)%360-180);fr_=ss((66-da)/26)[:,None];W*=(1-.35*fr_);W*=1-fr_*(1-ss((YS-1412)/36))[None]      # 前髪は ひかえめ。目の高さの 前髪の先は 動かさない(目に かぶる)
        dr=np.abs((al-180+180)%360-180);W*=ss((dr-12)/30)[:,None]                        # リボンの所
        mx=0
        for n in ('astral','astral_mid','astral_lite'):
            src=f'{sys.argv[3] if len(sys.argv)>3 else "/tmp/yy/b49"}/{n}.glb';j,bn,raw=glb(src);a,ix,P=pos(j,bn,'hair');x,y,z=P.T;cz=-.008;ph=np.degrees(np.arctan2(z-cz,-x))%360;r=np.hypot(x,z-cz)
            if n=='astral':      # 外がわの半径の表
                H=np.zeros((24,len(YS)));bi=(np.round(ph/15).astype(int))%24;yi=np.clip(np.round((y*1000-YS[0])/4).astype(int),0,len(YS)-1)
                for p_ in range(24):
                    for k in range(len(YS)): m=(bi==p_)&(np.abs(yi-k)<=2);H[p_,k]=np.percentile(r[m],96) if m.sum()>6 else 0
                H=np.where(H>0,H,.1);H=gaussian_filter(np.concatenate([H]*3),(.8,2),mode=('wrap','nearest'))[24:48]
            def hiku(T_):
                f=ph/15;i0=np.floor(f).astype(int)%24;u=f-np.floor(f);g=np.clip((y*1000-YS[0])/4,0,len(YS)-1.001);k0=g.astype(int);w=g-k0
                return (T_[i0,k0]*(1-u)+T_[(i0+1)%24,k0]*u)*(1-w)+(T_[i0,k0+1]*(1-u)+T_[(i0+1)%24,k0+1]*u)*w
            d=hiku(W)*.001*kt*ss((r/hiku(H)-.50)/.32);P2=P.copy();P2[:,0]+=x/np.maximum(r,1e-4)*d;P2[:,2]+=(z-cz)/np.maximum(r,1e-4)*d;mx=max(mx,np.abs(d).max())
            A=np.frombuffer(bytes(bn),np.uint8).copy();A[ix]=np.frombuffer(P2.astype('<f4').tobytes(),np.uint8).reshape(len(P2),12);a['min']=[float(v) for v in P2.min(0)];a['max']=[float(v) for v in P2.max(0)]
            js=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*(-len(js)%4);b=bytes(A);b+=b'\0'*(-len(b)%4);open(f'game/models/{n}.glb','wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(b))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(b),b'BIN\0')+b)
        print('動かした 最大 %.1fmm'%(mx*1000))
