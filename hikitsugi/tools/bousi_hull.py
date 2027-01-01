# 帽子の山を 240コマの影絵から 計算で ほり出す → bousi_hull.npz (V=中に入っていたコマの割合, 2.5mm)。手本の立体の座標(mm)。カメラの遠近 D(mm) と 1コマごとの よこ・たてのずれも 計算で合わせる
import numpy as np,cv2,sys
HZ=np.load('hull_elfin.npz');F=np.load('mask_elfin.npz')['F']>0;K=np.radians(HZ['K']);dx=HZ['dx'].copy();y1=HZ['y1'].copy();M=1.746;V0=480.;N=240
G=[cv2.GaussianBlur(F[i][:520].astype('f4'),(0,0),.8) for i in range(N)]
def proj(i,X,Y,Z,D):
    c,s=np.cos(K[i]),np.sin(K[i]);d=X*s+Z*c;q=1/(1-d/D) if D else 1.;return 360+dx[i]+(X*c-Z*s)/M*q,V0+(y1[i]-Y/M-V0)*q
def vote(S,D,sel,R=((-80,320),(1440,1665),(-300,140))):
    xs,ys,zs=[np.arange(a,b+S,S) for a,b in R];yy,zz,xx=np.meshgrid(ys,zs,xs,indexing='ij');V=np.zeros(xx.shape,'f4')
    for i in sel:
        u,v=proj(i,xx,yy,zz,D);V+=cv2.remap(G[i],u.reshape(len(ys),-1).astype('f4'),v.reshape(len(ys),-1).astype('f4'),cv2.INTER_LINEAR).reshape(xx.shape)
    return V/len(sel),xs,ys,zs
def sai(V,xs,ys,zs,D,sel,q,naosu=False):      # 影に もどして 重なりを見る(帽子の山の所だけ)。naosu=よこ・たての ずれも直す
    k=np.where(V>q);X,Y,Z=xs[k[2]],ys[k[0]],zs[k[1]];e=[];S=xs[1]-xs[0];ks=max(3,int(S/M*1.6)|1)
    for i in sel:
        u,v=proj(i,X,Y,Z,D);P=np.zeros((520,720),'u1');ok=(u>0)&(u<719)&(v>0)&(v<519);P[v[ok].astype(int),u[ok].astype(int)]=1;P=cv2.morphologyEx(P,cv2.MORPH_CLOSE,np.ones((ks,ks)))
        lo=int(y1[i]-1545/M);f=F[i][:520].astype('u1');best=(-1,0,0)
        for b in(range(-5,6) if naosu else (0,)):
            for c in(range(-5,6) if naosu else (0,)):
                p=np.roll(np.roll(P,b,1),c,0)[:lo];g=f[:lo];lim=cv2.dilate(p,np.ones((25,25)))>0;w=((p&g)>0).sum()/max(1,((p|(g&lim))>0).sum());best=max(best,(w-.0006*(abs(b)+abs(c)),b,c))
        e.append(best[0])
        if naosu:dx[i]+=.7*best[1];y1[i]+=.7*best[2]
    return np.mean(e)
if __name__=='__main__':
    sel=list(range(0,240,4))
    for D in(12000,):V,*g=vote(6.,D,sel);print('D',D,'重なり %.4f'%sai(V,*g,D,sel,.90))
    D=9000;al=list(range(0,240,2));sel=al
    for it in range(6):
        V,*g=vote(5.,D,sel);r=sai(V,*g,D,range(240),(.80,.84,.86,.88,.88,.88)[it],True);print(it,'重なり %.4f'%r,flush=True)
        from scipy.ndimage import gaussian_filter1d as G1
        dx[:]=G1(dx,1.,mode='wrap');y1[:]=G1(y1,1.,mode='wrap')
    V,xs,ys,zs=vote(2.5,D,range(240));np.savez_compressed('bousi_hull.npz',V=V,xs=xs,ys=ys,zs=zs,dx=dx,y1=y1,D=D);print('たてのずれ',(y1-HZ['y1'])[::15].round(1),'よこ',(dx-HZ['dx'])[::15].round(1))
