# 見くらべ 8方向: 手本 / 前の版(12/29) / 今回 / 手本と今回を重ねた図(青=足りない 赤=はみ出し): python3 elfin_kurabe8.py 出力
import subprocess,sys,shutil,os,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
A=[0,45,90,135,180,225,270,315];out=sys.argv[1];os.environ['ASI']='3.2';R=[];shutil.copy('kao_mae/elfin.glb','game/models/_h.glb')
for md in('_h','_v3'):subprocess.run(['python3','tonari.py','elfin','/tmp/_kk.png',','.join(map(str,A)),'-.38,-.02,.38,1.03'],env={**os.environ,'M':md},capture_output=True);R.append(Image.open('/tmp/_kk.png').convert('RGB'))
os.remove('game/models/_h.glb');n=8;w=R[0].width//n;p=(w-10)//2;H=R[0].height;s=430;h=int(H*s/p)
from hakari import *
t=Tehon();m=Model('game/models/_v3.glb',(56,56),(8,12,10));S=kuraberu(m,t,A);S0=kuraberu(Model('kao_mae/elfin.glb',(56,56),(8,12,10)),t,A);e_kasane(m,t,A,'/tmp/_ks.png',440);K=cv2.imread('/tmp/_ks.png')[...,::-1];kh=K.shape[0]//4;K=Image.fromarray(K[3*kh:]);kw=K.width//n
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30);X=190;O=Image.new('RGB',(X+s*n,h*3+kh+60),'white');d=ImageDraw.Draw(O)
for i in range(n):
    d.text((X+i*s+150,6),'%d°'%A[i],font=f,fill='#333')
    for r,(im,o) in enumerate(((R[0],0),(R[0],p),(R[1],p))):
        q=im.crop((i*w+o,0,i*w+o+p,H))
        if o==0:a=np.asarray(q).copy();b=(a.max(2)<14);b[:,130:-130]&=(np.arange(H)[:,None]<20)|(np.arange(H)[:,None]>H-20);a[b]=252;q=Image.fromarray(a)
        O.paste(q.resize((s,h),Image.LANCZOS),(X+i*s,45+r*h))
    O.paste(K.crop((i*kw,0,i*kw+kw,kh)).resize((s,int(kh*s/kw))),(X+i*s,45+3*h));d.text((X+i*s+110,45+3*h),'重なり %d%%→%d%%'%(S0[i]['iou']*100+.5,S[i]['iou']*100+.5),font=f,fill='#c03030')
for r,x in enumerate(('手本','前の版(12/29)','今回','手本と\n今回を\n重ねた図')):d.text((8,45+r*h+30),x,font=f,fill='#c03030')
O.save(out);print(O.size)
