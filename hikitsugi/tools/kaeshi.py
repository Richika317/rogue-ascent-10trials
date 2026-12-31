# 剣の手の返し(柄のまわりの回し方)を 人の関節の範囲で えらぶ(MANABI 46章)
# 元: TEKUBI=0,HITO=0 の kata_dump。手を 柄のまわりに φ, ひじを σ 回して 前腕・手首・肩の はみ出しを足し, 時間でつないで 一番楽な道(動的計画法)
import sys,json,numpy as np
from scipy.spatial.transform import Rotation as R
D=np.pi/180;N=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9);dot=lambda a,b:(a*b).sum(-1)
def rot(ax,a,v): # ax(…3) a(…) v(…3)
    a=np.asarray(a)[...,None];return v*np.cos(a)+np.cross(ax,v)*np.sin(a)+ax*dot(ax,v)[...,None]*(1-np.cos(a))
def swing(a,b,v): c=np.cross(a,b);k=np.linalg.norm(c,axis=-1);return rot(c/np.maximum(k,1e-9)[...,None],np.arctan2(k,dot(a,b)),v)
IP=lambda t,x:np.interp(x,[a for a,_ in t],[b for _,b in t])
BACK=[[0,-180],[12,-180],[20,-100],[60,-90],[90,-30],[164,-30],[173,-180]];ACR=[[0,180],[12,180],[20,135],[150,135],[172,180]]
PH=np.arange(-180,180,10)*D;SW=np.arange(-180,180,15)*D
def load(f):
    J=json.load(open(f));ix={n:i for i,n in enumerate(J['B'])};RI=[R.from_quat(q).inv() for q in J['rest']];return J,ix,RI
def frame(f,ix,RI,ken=4,side='R'):
    """→ cost[φ,σ], 中身"""
    P=lambda n:np.array(f[3][ix[n]]);Q=lambda n:R.from_quat(f[4][ix[n]]);C=(Q('up')*RI[ix['up']]).inv();S,E,H,G=P('arm'+side),P('fore'+side),P('hand'+side),P('weaponR')
    d=Q('weaponR').apply([0,0,1]);h=Q('hand'+side).apply([0,1,0]);k1,k4,pm=P('fg'+side+'11'),P('fg'+side+'41'),P('palm'+side);uo=P('up')
    if side=='L':   # 左は 鏡にうつして 右として計算(φの符号は 逆になる)
        c0=pm*.4+(k1+k4)*.3;G=G+d*np.dot(c0-G,d);M=np.array([-1.,1,1]);S,E,H,G,d,h,k1,k4,pm,uo=[v*M for v in(S,E,H,G,d,h,k1,k4,pm,uo)];q=C.as_quat();C=R.from_quat([q[0],-q[1],-q[2],q[3]])
    hd=N((k1+k4)/2-pm);th=k1-k4;th=N(th-dot(th,hd)*hd)
    l1=np.linalg.norm(E-S);l2=np.linalg.norm(H-E);p=PH[:,None];T=(len(PH),1,3);b=lambda v:np.broadcast_to(v,T)
    d_=b(d);hh=rot(d_,p,b(h));hd=rot(d_,p,b(hd));th=rot(d_,p,b(th));g=rot(d_,p,b(H-G));H2=G+g;E2=b(E).copy();L0=np.linalg.norm(H-S);hv,hdv,thv=hh,hd,th
    for it in range(4):
        fo=N(H2-E2);m1=np.arccos(np.clip(dot(hh,fo),-1,1));de=np.clip((m1/D-ken-30)*.92,0,47)*D;c=N(np.cross(hh,fo));hv=rot(c,de,hh);hdv=rot(c,de,hd);thv=rot(c,de,th);g2=rot(c,de,g);H2=G+g2;a=H2-S;L=np.linalg.norm(a,axis=-1,keepdims=True)
        q=np.where(L<L0,(L0-L)*.8,0);H2=H2+a*q/L;a=H2-S;L=np.linalg.norm(a,axis=-1,keepdims=True);a=a/L;L=np.minimum(L,(l1+l2)*.996);H2=S+a*L
        x=np.clip((l1*l1+L*L-l2*l2)/(2*L),-l1,l1);u=(E-S)-a*((E-S)*a).sum(-1,keepdims=True);u=N(u);E2=S+a*x+u*np.sqrt(np.maximum(0,l1*l1-x*x))
    sh=(len(PH),len(SW),3);B=lambda v:np.broadcast_to(v,sh);A=lambda v:C.apply(np.broadcast_to(v,sh).reshape(-1,3)).reshape(sh);s=np.broadcast_to(SW[None,:],sh[:2]);ax=B(a)
    e2=S+rot(ax,s,B(E2-S));dd=A(N(e2-S));ee=A(N(H2-e2));hw=A(hdv);tw=A(thv);el=np.arccos(np.clip(dot(dd,ee),-1,1))
    fw=N(np.cross(N(np.cross(dd,ee)),ee));t0=swing(hw,ee,tw);fa=np.arctan2(dot(np.cross(fw,t0),ee),dot(fw,t0))/D*-1
    dv=np.arcsin(np.clip(dot(hw,t0),-1,1))/D;fx=np.arcsin(np.clip(dot(hw,np.cross(t0,ee)*-1),-1,1))/D
    y=np.broadcast_to(np.array([0,-1.,0]),sh);r=swing(dd,y,N(ee-dot(ee,dd)[...,None]*dd));ua=np.arctan2(r[...,0],r[...,2])/D   # 右: -s=1
    up=np.arctan2(np.hypot(dd[...,0],dd[...,2]),-dd[...,1])/D;hg=np.arctan2(dd[...,2],-dd[...,0])/D;lo,hi=IP(BACK,up),IP(ACR,up);o=np.maximum(np.maximum(lo-hg,hg-hi),0);o=np.where(hg<0,np.minimum(o,np.maximum(0,hg+360-hi)),np.minimum(o,np.maximum(0,lo-(hg-360))))*np.sin(up*D)*(up>20)
    X=lambda v:np.maximum(v,0);mw=np.arccos(np.clip(dot(A(hv),ee),-1,1))/D
    cs=(X(abs(fa)-80)/14)**2+(X(np.maximum(dv-22,-43-dv))/14)**2+(X(np.maximum(fx-62,-80-fx))/14)**2+(o/12)**2+(X(abs(ua)-88)/14)**2*np.minimum(1,el/.4)+(SW/(100*D))**2*.4
    e3=C.apply((e2-uo).reshape(-1,3)).reshape(sh);bb=np.hypot(e3[...,0]/.17,e3[...,2]/.14);cs+=np.where((e3[...,1]<.16)&(bb<1),((1-bb)*5)**2,0)
    return cs,dict(fa=fa,dv=dv,fx=fx,ua=ua,el=el/D,mw=mw)
def tip(f,ix): return np.array(f[3][ix['weaponR']])+R.from_quat(f[4][ix['weaponR']]).apply([0,0,1.0])
if __name__=='__main__':
    J,ix,RI=load('/tmp/yy/kr.json');Jt=load('/tmp/yy/kt.json')[0]
    for k,wants in (('連続攻撃',('k1','k2','k3','k4')),('反撃',('ct',)),('スキルA',('k1h','k2h','k3h')),('空中攻撃',('k4h',)),('大技',('imC',)),('走る→止まる',('run','stop'))):
        F=J['D'][k];Ft=Jt['D'][k];T=[tip(f,ix) for f in F]
        for w in wants:
            I=[i for i,f in enumerate(F) if f[0]==w];print('==',k,w,I[0],I[-1])
            for i in I[::max(1,len(I)//14)]:
                c,o=frame(F[i],ix,RI);m=c.min(1);ph=Ft[i][7];j=int(round((ph+180)/10))%36;v=np.linalg.norm(T[i]-T[i-1])*60
                print(f" {i} t{F[i][6]:.2f} 剣先{v:4.0f}m/s 今の返し{ph:5.0f} はみ出し{m[j]:5.1f} | 180度反対{m[(j+18)%36]:5.1f} | 0度{m[18]:5.1f} 一番楽{m.argmin()*10-180:4d}度 {m.min():.1f}  0.5以下:{[int(x*10-180) for x in np.where(m<.5)[0]]}")
