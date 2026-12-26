# モデルを資料と同じカメラで描いて, 重ねる
import numpy as np, cv2, json
from cam import proj, rot
D=json.load(open('cam.json')); f=D['f']; C=D['C']; PP=D['PP']; SZ={'F':(1332,1725),'S':(1404,1725),'Q':(1179,1725)}; IM={'F':'atama1.png','S':'atama0.png','Q':'atama2.png'}; ID=None
ID={'F':(0,PP[0][0]),'S':(1,PP[1][0]),'Q':(2,PP[2][0])}
def full(X,F,sym=True):
    if not sym: return X,F
    n=len(X); return np.r_[X,X*[-1,1,1]],np.r_[F,F[:,::-1]+n]
def draw(v,X,F,col=None,wire=False,size=None):
    i,px=ID[v]; w,h=SZ[v]; p=proj(C[i],f[i],(px,PP[i][1]),X); r,u,fw=rot(C[i][0],C[i][1]); dep=X@fw; im=np.full((h,w,3),57,np.uint8)
    a,b,c,d=(X[F[:,k]] for k in range(4)); N=np.cross(c-a,d-b); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; T=np.array(C[i][3:6]); cam=T-fw*C[i][2]; ctr=(a+b+c+d)/4; face=np.einsum('ij,ij->i',N,cam-ctr); 
    sh=np.clip(120+ (N@(r*-.25+u*.55-fw*.8))*105,70,240); od=np.argsort(-dep[F].mean(1)); q=np.round(p*8).astype(np.int32)
    for k in od:
        if face[k]<=0: continue
        g=int(sh[k]); cc=(g,g,g) if col is None or col[k] is None else tuple(int(z*g/200) for z in col[k]); cv2.fillConvexPoly(im,q[F[k]],cc,cv2.LINE_8,3)
        if wire: cv2.polylines(im,[q[F[k]]],True,(20,20,20),1,cv2.LINE_AA,3)
    return im
def sheet(X,F,out,col=None,wire=False,s=.5):
    rows=[]
    for v in 'SFQ':
        a=cv2.imread(IM[v]); m=draw(v,X,F,col,wire); c=cv2.addWeighted(a,.5,m,.5,0); R=np.load(f'rin_{v}.npy'); cv2.polylines(m,[R],True,(0,220,0),2); rows.append(cv2.vconcat([a,m,c]))
    cv2.imwrite(out,cv2.resize(cv2.hconcat(rows),None,fx=s,fy=s,interpolation=cv2.INTER_AREA))
