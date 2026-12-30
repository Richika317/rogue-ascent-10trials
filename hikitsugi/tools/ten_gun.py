# 24方向の奥行きの地図を 1つの点の集まりに: tengun.npz (P mm, L 部品, C 色, V 見ていた向き)
from hakari import *
h=np.load('hull_elfin.npz');K,dx,y1=h['K'],h['dx'],h['y1'];Ps=[];Ls=[];Cs=[];Vs=[]
for a in range(0,360,15):
    z=np.load('oku/%03d.npz'%a);i=int(z['i']);d,w=z['d']*float(z['s']),z['w'];x=cv2.imread('/tmp/kf_elfin/%03d.png'%(i+1))[...,::-1];m=np.load('mask_elfin.npz')['F'][i]>0;l=iro(x);d2=cv2.medianBlur(d,5);g=np.hypot(cv2.Sobel(d2,cv2.CV_32F,1,0),cv2.Sobel(d2,cv2.CV_32F,0,1))/8/M;ok=m&(w>.35)&(np.abs(d-d2)<8)&(g<2.5)&(d<z['H']+25);v,u=np.where(ok);X=(u-360-dx[i])*M;D=d2[v,u];r=np.radians(K[i]);Ps.append(np.stack([X*np.cos(r)+D*np.sin(r),(y1[i]-v)*M,-X*np.sin(r)+D*np.cos(r)],1));Ls.append(l[v,u]);Cs.append(x[v,u]);Vs.append(np.full(len(v),a))
P=np.concatenate(Ps);L=np.concatenate(Ls);C=np.concatenate(Cs);V=np.concatenate(Vs)
from scipy.spatial import cKDTree      # ほかの向きからも見えている点だけ残す
s=np.random.default_rng(0).permutation(len(P))[:900000];P,L,C,V=P[s],L[s],C[s],V[s];n=np.zeros(len(P),int)
T={a:cKDTree(P[V==a]) for a in np.unique(V)}
for a,t in T.items():q=V!=a;dd,_=t.query(P[q],distance_upper_bound=9);n[np.where(q)[0]]+=dd<9
k=n>=2;print(len(P),k.mean());np.savez_compressed('tengun.npz',P=P[k].astype('f4'),L=L[k],C=C[k],V=V[k])
P,L=P[k],L[k];O=[]
for y in(1480,1350,1130,1000,900,800,700,600,500,400):
    I=np.full((360,360,3),255,'u1');q=np.abs(P[:,1]-y)<5;u=((P[q][:,0]+450)/900*359).astype(int);w=((P[q][:,2]+450)/900*359).astype(int);e=(u>=0)&(u<360)&(w>=0)&(w<360);I[w[e],u[e]]=CO[L[q]][e]*.8;I[180,::6]=0;I[::6,180]=0;cv2.putText(I,str(y),(5,18),0,.5,(0,0,0));H=h['O'][int(np.argmin(np.abs(h['ys']-y)))].astype('u1');xs=h['xs'];c,_=cv2.findContours(H,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    for q_ in c:
        for p in q_[:,0]:uu=int((xs[p[0]]+450)/900*359);ww=int((xs[p[1]]+450)/900*359);(0<=uu<360 and 0<=ww<360) and I.__setitem__((ww,uu),(180,180,180))
    O.append(I)
cv2.imwrite('/tmp/yy/sl.png',np.concatenate([np.concatenate(O[:5],1),np.concatenate(O[5:],1)],0))
