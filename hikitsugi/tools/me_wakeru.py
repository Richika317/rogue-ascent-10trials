# 顔の絵から 目を [白目+開いた所のマスク] と [瞳(まぶたの下の かくれた所も足す)] に分ける。python3 me_wakeru.py → game/models/<キャラ>_me.webp (上=白目 A=開いた所 / 下=瞳 A=瞳の形)。見くらべ /tmp/yy/me_<キャラ>.png
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.optimize import least_squares
V0,V1=.32,.60   # 使う高さ(絵の中の割合)
for n in('astral','elfin'):
    a=np.asarray(Image.open(f'/tmp/yy/{n}_img1.png').convert('RGB')).astype(float);H,W=a.shape[:2];y0,y1=round(V0*H),round(V1*H);A=a[y0:y1];h=y1-y0;r,g,b=A[...,0],A[...,1],A[...,2];Y,X=np.mgrid[0:h,0:W].astype(float);S_=np.zeros_like(A);I_=np.zeros_like(A);M_=np.zeros((h,W));J_=np.zeros((h,W))
    for side in(0,1):
        hf=(X<W/2) if side==0 else (X>=W/2)
        if n=='astral':
            white=hf&(((r>245)&(g>242)&(b>243))|((b>g+6)&(g>150)&(r<242)&(r>195)&(b>185)))
            cx=537 if side==0 else W-1-537;L=[];R=[];oy=y0
            for y in range(557+125-oy,557+245-oy):   # 横の境目: 瞳のこいふちから 外へ 緑が150をこえる所
                row=g[y]
                for d,Q in((-1,L),(1,R)):
                    q=[cx+d*k for k in range(105,165)];x=q[int(np.argmin(row[q]))];e=0
                    while row[x]<150 and e<40: x+=d;e+=1
                    if e<40: x=x-d*(row[x]-150)/max(row[x]-row[x-d],1);Q.append((x,y))
            L,R=np.array(L,float),np.array(R,float);se=lambda p,x,y:np.abs((x-p[0])/p[2])**p[4]+np.abs((y-p[1])/p[3])**p[4]-1
            # 下の端: 瞳のふちの下(白目の色に もどる前)
            bt=[]
            for x in range(cx-75,cx+76,4):   # 下のふち: いちばん下の こい線の まん中
                q=np.arange(557+296-oy,557+345-oy);col=g[q,x];lo=int(np.argmax(col[:34]));k=lo+next((i for i in range(1,len(col)-lo-1) if col[lo+i]<120 and col[lo+i+1]>=col[lo+i]),8);e=next((i for i in range(k,min(k+12,len(col))) if col[i]>150),None);bt.append((x,q[min(e if e is not None else k+5,len(col)-1)]))
            bt=np.array(bt,float);P=np.r_[L,R,bt];wt=np.r_[np.ones(len(L)+len(R)),np.ones(len(bt))*.8]
            p0=[P[:,0].mean(),L[:,1].mean(),(R[:,0].max()-L[:,0].min())/2,160,2.6];f=least_squares(lambda p:se(p,P[:,0],P[:,1])*wt,p0,loss='soft_l1',f_scale=.03).x
            lid=(np.abs(A-np.array([64,20,33.])).max(2)<10);sd=(1-(np.abs((X-f[0])/f[2])**f[4]+np.abs((Y-f[1])/f[3])**f[4])**(1/f[4]))*min(f[2],f[3]);print(n,side,'瞳の形 中心(%.0f,%.0f) 半径 %.0f×%.0f べき%.2f'%tuple(f),'境目のずれ 平均%.1fpx'%np.abs(se(f,L[:,0],L[:,1])*f[2]/f[4]).mean())
            vis=hf&(sd>1.5)&((r-g>50)|(r<76)&(g<12)|(g>150))&~lid;lb,k=nd.label(vis);vis=lb==1+np.argmax(nd.sum(vis,lb,range(1,k+1)));vis=nd.binary_fill_holes(vis)
            near=nd.binary_dilation(sd>0,iterations=26);wh=white&(np.isin(lb:=nd.label(white)[0],[q for q in np.unique(lb[near&white]) if q]));op=vis|wh
        else:
            lid=(r<185)&(r-b>14)&(g<115);blue=hf&(b-r>24);lb,k=nd.label(blue);blue=lb==1+np.argmax(nd.sum(blue,lb,range(1,k+1)));blue=nd.binary_fill_holes(nd.binary_closing(blue,iterations=4));blue=nd.binary_opening(blue,iterations=10)
            white=hf&(r>205)&(g>165)&(r-g<48)&((g-b<3.6)&(r>232)&(g>200)|(b-g>1)&(b-g<16));ys,xs=np.nonzero(blue);yt,yb=ys.min(),ys.max()
            # 形: 行ごとの左右の端を なめらかにし, 上は まっすぐ のばして 丸く とじる
            yy=np.arange(yt+18,yb+1);lx=np.array([np.nonzero(blue[y])[0].min() for y in yy],float);rx=np.array([np.nonzero(blue[y])[0].max()+1 for y in yy],float)
            top=yt-26;ya=np.arange(top,yt+18)
            def fx(v,d):   # まぶたに かくれている行は, 下の見えている行から のばした線に置きかえる
                hid=np.array([lid[y,int(np.clip(q-2 if d<0 else q-1,0,W-1)):int(q)+12].any() if d>0 else lid[y,max(0,int(q)-12):int(q)+2].any() for y,q in zip(yy,v)]);n0=(np.nonzero(hid[:len(hid)//2])[0].max()+5) if hid[:len(hid)//2].any() else 0;c=np.polyfit(yy[n0:n0+46],v[n0:n0+46],2);c1=np.array([2*c[0]*yy[n0]+c[1],0]);c1[1]=np.polyval(c,yy[n0])-c1[0]*yy[n0];v=v.copy();v[:n0]=np.polyval(c1,yy[:n0]);return v,np.polyval(c1,ya)
            lx,la=fx(lx,-1);rx,ra=fx(rx,1)
            sh=np.zeros((h,W),bool)
            for y,l,q in zip(np.r_[ya,yy],nd.gaussian_filter1d(np.r_[la,lx],2),nd.gaussian_filter1d(np.r_[ra,rx],2)):
                w=(q-l)/2;k=max(0,(top+40-y)/40);ins=w*(1-np.sqrt(max(0,1-k*k)))
                if 0<=y<h: sh[int(y),int(round(l+ins)):int(round(q-ins))]=True
            sd=nd.gaussian_filter(nd.distance_transform_edt(sh)-nd.distance_transform_edt(~sh),1.);vis=blue&(sd>.8);near=nd.binary_dilation(sh,iterations=14)
            white=nd.binary_opening(white,iterations=1);lb=nd.label(white)[0];wh=np.isin(lb,[q for q in np.unique(lb[near&white]) if q]);op=vis|wh;print(n,side,'瞳 幅%d 高さ%d'%(rx.max()-lx.min(),yb-yt))
        op=nd.binary_fill_holes(nd.binary_closing(op,iterations=12)&~nd.binary_opening(lid&~(vis&nd.binary_erosion(sd>0,iterations=6)),iterations=2)|op);op=nd.binary_opening(op,iterations=4);lb,k=nd.label(op);op=lb==1+np.argmax(nd.sum(op,lb,range(1,k+1)));m=np.clip(nd.gaussian_filter(op.astype(float),1.2)*1.9-.55,0,1)
        # 白目: 瞳の所を 左右の白目の色で うめる
        good=wh&(sd<-7)&nd.binary_erosion(op,iterations=3);ref=np.zeros((h,3));cnt=good.sum(1)
        for y in range(h):
            if cnt[y]>=6: ref[y]=A[y][good[y]].mean(0)
        q=np.nonzero(cnt>=6)[0];ref=np.stack([np.interp(np.arange(h),q,ref[q,c]) for c in range(3)],1);ref=nd.gaussian_filter1d(ref,2,axis=0);sc=np.where((op&(sd<-6)&wh)[...,None],A,ref[:,None,:])
        # 瞳の色: 見えている所は そのまま, まぶたの下は すぐ下の色を のばす, 外は 近い色を のばす
        inn=vis&(sd>3)&nd.binary_erosion(op,iterations=4);ic=A.copy();idx=nd.distance_transform_edt(~inn,return_distances=False,return_indices=True,sampling=(1,3.5));ic=A[idx[0],idx[1]];blur=np.stack([nd.gaussian_filter(ic[...,c],3) for c in range(3)],-1);ic=np.where(inn[...,None],A,blur);al=np.clip(sd/1.6+.5,0,1)
        # ふちの にじみ: 元の絵の ふちの濃さから 透け具合を決める(白目と接する所)
        d=np.linalg.norm(A-sc,axis=2)/np.maximum(np.linalg.norm(ic-sc,axis=2),1);ed=(np.abs(sd)<9)&op&nd.binary_erosion(op,iterations=3);al=np.where(ed,np.clip(d,0,1),al);al[sd<-9]=0
        cm=sc*(1-al[...,None])+ic*al[...,None];e_=np.abs(cm*m[...,None]+A*(1-m[...,None])-A).max(2);rim=nd.binary_dilation(~op,iterations=5);m=np.where(rim,m*(1-np.clip((nd.maximum_filter(e_,3)-7)/16,0,1)),m);m=np.where(rim,nd.gaussian_filter(m,.6),m)
        w_=hf[...,None];S_=np.where(w_,sc,S_);I_=np.where(w_,ic,I_);M_=np.where(hf,m,M_);J_=np.where(hf,al,J_)
    lay=S_*(1-J_[...,None])+I_*J_[...,None];out=A*(1-M_[...,None])+lay*M_[...,None];er=np.abs(out-A).max(2);print(n,'重ね直した絵と 元の絵の差: 平均%.2f 99%%点%.0f 最大%.0f /255'%(er[M_>.02].mean(),np.percentile(er[M_>.02],99),er.max()),'目の所の画素',int((M_>.5).sum()))
    at=np.r_[np.dstack([S_,M_*255]),np.dstack([I_,J_*255])].clip(0,255).round().astype(np.uint8);at=Image.fromarray(at,'RGBA');at=at.resize((at.width//2*2,at.height//2*2));at.save(f'/home/claude/game/models/{n}_me.webp',quality=94,alpha_quality=100,method=6,exact=True)
    c0,c1=int(W*.07),int(W*.40);ck=((X//12+Y//12)%2*40+150)[...,None]*np.ones(3);v=[A,out,np.repeat(M_[...,None]*255,3,2),S_*M_[...,None]+ck*(1-M_[...,None]),I_*J_[...,None]+ck*(1-J_[...,None]),np.repeat(np.clip(er*6,0,255)[...,None],3,2)]
    o=np.r_[np.hstack([q[:,c0:c1] for q in v[:3]]),np.hstack([q[:,c0:c1] for q in v[3:]])];Image.fromarray(o.clip(0,255).astype(np.uint8)).save(f'/tmp/yy/me_{n}.png')
