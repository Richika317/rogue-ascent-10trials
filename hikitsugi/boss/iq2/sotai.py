# 資料の素体を女王の大きさで置く。頭の大きさ・胴・手足の太さは資料のまま, 高さの割りふりだけ原画に合わせる
import sys; from kisotai import So
YM=[(62,393),(75,421),(84,438),(90,449),(104,470),(118,488),(130,507),(146,541),(163,600),(180,641),(200,684),(225,738),(240,772),(290,868),(345,985),(395,1120),(425,1222),(442,1300),(452,1352),(461.4,1397)]
SO=So(X-1,2.135,YM,[(300,-31),(430,-31),(500,-14),(600,-10),(800,-8),(1400,-8)],SHO,ELB,WRI)
YBN=[(405,'neck'),(452,'neck'),(545,'chest'),(622,'belly'),(690,'hips')]
BD=SO.put(B,SK,YBN,985,1300,11000,lambda p:-.24*(1-sst(424,446,p.y)) if p.y<446 else .03)
SO.putHead(B,SF_ if (SF_:='r_iqSf') else 0,rigid,lambda p:.02)
HD=SO.HT; ez=SO
if F2: IR0,IR1,IR2,LS,BR='#3a46b0','#7486e0','#cdd4fb','#1c1226','#aaa6d0'
else: IR0,IR1,IR2,LS,BR='#235fae','#62aae6','#c8f0fb','#1c1420','#a8a8ce'
iris=lambda u,v:mix(IR0,IR1,v/.5) if v<.5 else mix(IR1,IR2,(v-.5)/.5)
SO.putFace(B,rigid,lin,dict(white=lambda u,v:mix('#c3c4de','#fbfcff',v/.42),irisR=IR0,iris2=iris,pupil='#14264e',lash=LS,lash2='#8c6c84',low='#7a5a72',brow=BR,mouth='#a8626e',slit='#e3cccd'),mw=.25)
for sd in (-1,1):    # 目の光
    from mathutils import Vector as V_
    ic=SO.head(np.array([[12.8*.673,0,0]]))[0]; py=float(np.mean([SO.head(v)[:,1].mean() for n,v,t,_ in __import__('kisotai').D['parts'] if n=='pupil'])); px=float(np.mean([SO.head(v)[:,0].mean() for n,v,t,_ in __import__('kisotai').D['parts'] if n=='pupil']))-SO.cx
    eye3(B,'head',HD,oval(SO.cx+sd*px-2.4,py-2.6,1.9,1.8,10),'#ffffff',1.1,2); eye3(B,'head',HD,oval(SO.cx+sd*px+2.4,py+2.9,1.1,1.,8),'#eafcff',1.1,2)
