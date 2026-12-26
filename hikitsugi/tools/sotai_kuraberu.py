# 女王の素体の輪郭を同じ高さで測り, 資料とくらべる(腰の幅を100として)。+ 8方向の絵
import json,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=json.load(open('/tmp/sotai.json')); S=217; u='http://localhost:8123/viewg.html?m=b_kara'
subprocess.run(['python3','/home/claude/shot.py',f'{u}&a=0,90&o={1200/S}&y={(1405-820)/S}','/tmp/_s.png','1600','1200'],capture_output=True); m=np.asarray(Image.open('/tmp/_s.png').convert('RGB')).astype(int); import cv2; E=(np.abs(m-m[3,3]).max(2)>1).astype(np.uint8); E=cv2.morphologyEx(E,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); ff=E.copy(); [cv2.floodFill(ff,None,p,2) for p in ((2,2),(797,2),(803,2),(1597,2),(2,1197),(797,1197),(803,1197),(1597,1197),(400,1150),(400,800)) if ff[p[1],p[0]]==0]; M=ff!=2
def runs(r): d=np.diff(np.r_[0,r.astype(int),0]); return [(p,q) for p,q in zip(np.where(d==1)[0],np.where(d==-1)[0]) if q-p>3]
L=[('首',80,425),('胸の上',123,500),('アンダー',145,548),('くびれ',163,608),('おへそ下',186,652),('腰',237,735),('もも上',258,795),('もも中',285,848),('ひざ上',312,903),('ひざ',334,948),('ひざ下',348,980),('ふくらはぎ',366,1040),('すね中',393,1148),('足首',424,1262)]
f0=95; g0=None; rows=[]
def pick(rs,c,leg):   # 体のまん中(または右脚)の区間
    rs=[r for r in rs if r[1]-r[0]>4]; return min(rs,key=lambda r:abs((r[0]+r[1])/2-c))
hip=[r for r in runs(M[735-220,:800]) if r[0]<400<r[1]][0]; H=hip[1]-hip[0]
print('%-8s %6s %6s %5s | %6s %6s %5s'%('場所','幅資料','幅女王','差','厚資料','厚女王','差'))
for nm,yr,yq in L:
    leg=yr>248; a=pick(R['front'][str(yr)],212 if leg else 235,leg); w=runs(M[yq-220,:800]); b=pick(w,358 if leg else 400,leg); c=pick(R['side'][str(yr)],512,0); d=pick(runs(M[yq-220,800:]),400,0)
    A,B,C,D=(a[1]-a[0])/f0*100,(b[1]-b[0])/H*100,(c[1]-c[0])/f0*100,(d[1]-d[0])/H*100; print('%-8s %6.1f %6.1f %+5.1f | %6.1f %6.1f %+5.1f'%(nm,A,B,B-A,C,D,D-C))
subprocess.run(['python3','/home/claude/shot.py',f'{u}&a=0,45,90,135,180,225,270,315&d=17&h=2.9&y=2.6&f=19.5','/tmp/_8.png','2400','900'],capture_output=True)
subprocess.run(['python3','/home/claude/shot.py',f'{u}&a=0,45,90,135,180,225,270,315&d=3.2&h=4.82&y=4.74&f=17','/tmp/_h8.png','2400','420'],capture_output=True)
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',26); C=Image.new('RGB',(2400,1360),'white'); C.paste(Image.open('/tmp/_8.png').convert('RGB'),(0,30)); C.paste(Image.open('/tmp/_h8.png').convert('RGB'),(0,935)); d=ImageDraw.Draw(C)
for i,t in enumerate(('正面','ななめ右','右横','ななめ後ろ','後ろ','ななめ後ろ','左横','ななめ左')): d.text((i*300+100,2),t,fill=(40,50,110),font=ft)
C.save('/home/claude/film/sotai_8.png')
