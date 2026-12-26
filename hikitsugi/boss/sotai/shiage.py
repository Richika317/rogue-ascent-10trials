# 素体の仕上げ: 全身の組み立て・見比べの絵・ズレの数字
import numpy as np, cv2, json
import kumi as U, kao_b as H, kao3d as K, karada3d as D
from egaku import *
from cam import proj, rot
F_='/home/claude/film/'
B=np.load('karada.npz'); V=B['V']; T=B['F']; V=np.r_[V,V*[-1,1,1]]; T=np.r_[T,T[:,::-1]+len(B['V'])]
HV=U.toB(U.HX); dz=(31.-18.)/2-(HV[:,2].max()+HV[:,2].min())/2+1.; tb=lambda P:U.toB(P)+[0,0,dz]
G=(.88,.88,.90); P=[(V,T,G)]; 
def two(L,Vv,f,c,*a): L.append((Vv,f,c,*a)); L.append((Vv*[-1,1,1],np.asarray(f)[:,::-1],c,*a))
X,F=K.mesh(H.r); L=[]; two(L,X,F,G); E=H.ear(); two(L,*E,G,False,True)
for n,v,t,c in H.parts(): two(L,v,t,c,n in('lash','lash2','low','lowt','pupil','mouth'),True)
for p in L: P.append((tb(p[0]),np.asarray(p[1])[:,::-1],*p[2:]))
ph=L+[]; two(ph,*H.kubi(),G,False,True)
def bar(w,txt,h=46):
    from PIL import Image,ImageDraw,ImageFont; import glob
    fo=[f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f or 'ipag' in f.lower()]; im=Image.new('RGB',(w,h),(24,24,28)); d=ImageDraw.Draw(im); ft=ImageFont.truetype(fo[0],24); [d.text((x,8),t,font=ft,fill=(255,255,255)) for x,t in txt]; return np.array(im)[...,::-1].copy()
# 体
k=2; a=cv2.resize(cv2.imread('/mnt/user-data/uploads/2689bc9b-image.png')[:472],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); a=np.clip((a.astype(float)-60)*1.7,0,255).astype(np.uint8); o=np.full_like(a,57); ms=np.zeros(a.shape[:2],np.uint8)
for yaw,x0,x1,cx in ((0,0,455,235.55),(90,455,560,512.),(180,560,1024,774.)):
    pf,vd,up=ortho(yaw,k,(cx-x0)*k,0); im,m=render(P,(x1-x0)*k,472*k,pf,vd,up); o[:,x0*k:x1*k]=im; ms[:,x0*k:x1*k]=m
ref=cv2.resize(D.M.astype(np.uint8)*255,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA); ref=cv2.morphologyEx(ref,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
over=np.full_like(a,30); over[...,2]=np.maximum(over[...,2],ref*.9); over[...,0]=np.maximum(over[...,0],ms*.9); over[...,1]=np.maximum(over[...,1],np.minimum(ref,ms)*.9)
cv2.imwrite(F_+'sotai_karada.png',cv2.vconcat([bar(a.shape[1],[(20,'資料')]),a,bar(a.shape[1],[(20,'今回の素体')]),o,bar(a.shape[1],[(20,'重ねた図　白＝ぴったり　赤＝資料だけ　青＝素体だけ')]),over]))
def dev(r,m,y0=0,sc=1.):
    r=(r>127).astype(np.uint8); m=(m>127).astype(np.uint8); r[:y0]=0; m[:y0]=0; iou=(r&m).sum()/(r|m).sum(); c,_=cv2.findContours(r,0,cv2.CHAIN_APPROX_NONE); q,_=cv2.findContours(m,0,cv2.CHAIN_APPROX_NONE); q_=np.ones_like(m); [cv2.drawContours(q_,[x],-1,0,1) for x in q]; d=cv2.distanceTransform(q_,cv2.DIST_L2,5); p=np.concatenate([x[:,0] for x in c if len(x)>200]); p=p[p[:,1]>y0+4]; e=d[p[:,1],p[:,0]]/sc; return round(iou*100,1),round(e.mean(),2),round(np.percentile(e,95),2)
for n,x0,x1 in (('正面',0,455),('横',455,560),('後ろ',560,1024)): print('体',n,'重なり% 平均ずれ 95%',dev(ref[:,x0*k:x1*k],ms[:,x0*k:x1*k],int(80*k),k),'(身長446)')
# 頭
rows=[]; f,C,PP=H.f,H.C,H.PP
for v,i,w,n in (('F',0,1332,'atama1'),('S',1,1404,'atama0'),('Q',2,1179,'atama2')):
    rt,up,fw=rot(C[i][0],C[i][1]); pf=lambda W_:(proj(C[i],f[i],PP[i],W_),W_@fw); im,m=render(ph,w,1725,pf,fw,up); q=cv2.imread(n+'.png'); r=cv2.imread(f'mask_{v}.png',0); print('頭',v,dev(r,m,0,3.),'(頭の高さ473)'); rows.append(cv2.vconcat([q,im,cv2.addWeighted(q,.55,im,.45,0)]))
q=cv2.resize(cv2.hconcat(rows),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); h=q.shape[0]//3; w=q.shape[1]; cv2.imwrite(F_+'sotai_kao.png',cv2.vconcat([bar(w,[(20,'資料')]),q[:h],bar(w,[(20,'今回の顔')]),q[h:2*h],bar(w,[(20,'重ねた図')]),q[2*h:]]))
# 8方向 (体 と 顔)
w=[];z=[]
for y in range(0,360,45):
    c=abs(np.cos(np.radians(y))); pf,vd,up=ortho(y,2.05,235,0); w.append(render(P,470,960,pf,vd,up)[0]); pf,vd,up=ortho(y,6.6,235,-75); z.append(render(P,470,560,pf,vd,up)[0])
cv2.imwrite(F_+'sotai_8.png',cv2.vconcat([cv2.hconcat(w[:4]),cv2.hconcat(z[:4]),cv2.hconcat(w[4:]),cv2.hconcat(z[4:])]))
np.savez_compressed('sotai_zen.npz',V=V,F=T)
