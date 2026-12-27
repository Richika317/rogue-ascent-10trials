# 4方向の絵と重ねる: rjc.py 1|2 OUT [f=顔だけ] 上=絵+モデルのりんかく(赤) 下=モデル
import sys,subprocess,numpy as np,cv2
from PIL import Image
k=int(sys.argv[1]); out=sys.argv[2]; S=172 if k==2 else 192; X=743 if k==2 else 765; C2,C4=(615,855) if k==2 else (577,898); R=Image.open(f'/home/claude/refs/raiju{k}.png').convert('RGB')
subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_raiju{k}&a=0,62,180,-62&o={1024/S}&y={(1000-512)/S}',f'/tmp/rjc{k}.png','6144','1024'],capture_output=True)
M=np.asarray(Image.open(f'/tmp/rjc{k}.png').convert('RGB')); O=[];O2=[]
for i,cx in enumerate((X,C2,2*768-X if 0 else (765 if k==1 else 770),C4)):
    r=np.asarray(R.crop((i*1536,0,i*1536+1536,1024))).copy(); m=M[:,i*1536:(i+1)*1536]; m=np.roll(m,cx-768,1); a=(np.abs(m.astype(int)-m[4,4]).max(2)>14).astype(np.uint8); b=(np.abs(r.astype(int)-r[4,4]).max(2)>14).astype(np.uint8); print(i,'重なり',round((a&b).sum()/(a|b).sum(),3))
    cs,_=cv2.findContours(a,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); r2=r.copy(); cv2.drawContours(r2,cs,-1,(255,0,0),3); O.append(r2); O2.append(m)
W=np.concatenate([np.concatenate(O,1),np.concatenate(O2,1)],0); im=Image.fromarray(W)
if len(sys.argv)>3:
    B_={'f':[(X-190,190,X+190,480),(1536+C2-430,190,1536+C2-50,480),(4608+C4+80,170,4608+C4+460,460)]}[sys.argv[3]]; T=Image.new('RGB',(3*760,1160))
    for j,(x0,y0,x1,y1) in enumerate(B_): 
        for q in (0,1): src=(R if q==0 else Image.fromarray(np.concatenate(O2,1))); T.paste(src.crop((x0,y0,x1,y1)).resize((760,580),3),(j*760,q*580))
    T.save(out)
else: im.resize((3072,1024),Image.LANCZOS).save(out)
