# 素体を4面図に重ねる → /tmp/an_all.png (赤=モデルのりんかく) と 顔の大写し /tmp/an_face.png
import subprocess,numpy as np,cv2
from PIL import Image
S={1:262,2:266,3:248}; T={1:1484,2:1506,3:1454}; A=[];F=Image.new('RGB',(3*900,900))
def sh(u,o,w,h): subprocess.run(['python3','/home/claude/shot.py','http://localhost:8123/viewg.html?'+u,o,str(w),str(h)],capture_output=True)
for n in (1,2,3):
    R=Image.open(f'/home/claude/refs/angel{n}.png').convert('RGB'); sh(f'm=b_angel{n}&a=0,90,180,-90&o={1536/S[n]}&y={(T[n]-768)/S[n]}',f'/tmp/an{n}.png',4096,1536); M=np.asarray(Image.open(f'/tmp/an{n}.png').convert('RGB')); r=np.asarray(R).copy(); O=[]
    for i,cx in enumerate((512,{1:475,2:500,3:470}[n],512,{1:555,2:535,3:560}[n])):
        m=np.roll(M[:,i*1024:(i+1)*1024],cx-512,1); a=(np.abs(m.astype(int)-m[4,4]).max(2)>14).astype(np.uint8); c,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q=r[:,i*1024:(i+1)*1024].copy(); cv2.drawContours(q,c,-1,(255,0,0),4); O.append(q)
    A.append(Image.fromarray(np.concatenate(O,1)).resize((1600,600),Image.LANCZOS)); y0={1:80,2:90,3:190}[n]
    F.paste(R.crop((402,y0,622,y0+220)).resize((450,450),3),((n-1)*900,0)); F.paste(Image.fromarray(M[y0:y0+220,402:622]).resize((450,450),3),((n-1)*900+450,0)); F.paste(R.crop((1024+360,y0,1024+580,y0+220)).resize((450,450),3),((n-1)*900,450)); d={1:475,2:500,3:470}[n]; F.paste(Image.fromarray(np.roll(M[:,1024:2048],d-512,1)[y0:y0+220,360:580]).resize((450,450),3),((n-1)*900+450,450))
W=Image.new('RGB',(1600,1800)); [W.paste(a,(0,i*600)) for i,a in enumerate(A)]; W.save('/tmp/an_all.png'); F.save('/tmp/an_face.png')
