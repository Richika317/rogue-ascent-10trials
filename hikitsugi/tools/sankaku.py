# 何枚ものコマで読んだ 同じ点 → 立体の点(最小二乗)。返すのは モデルの座標(m)と 画素のずれ
import numpy as np
HZ=np.load('hull_elfin.npz');KK,DX,YY=HZ['K'],HZ['dx'],HZ['y1'];MM=.001746;OF=np.array((8.,12.,10.))/1000
def san(obs):
    A,b=[],[]
    for a,(u,v) in obs.items():i=int(np.load('oku/%03d.npz'%a)['i']);r=np.radians(KK[i]);A+= [[np.cos(r),0,-np.sin(r)],[0,1,0]];b+=[(u-360-DX[i])*MM,(YY[i]-v)*MM]
    A,b=np.array(A),np.array(b);P=np.linalg.lstsq(A,b,rcond=None)[0];return P-OF,((A@P-b)/MM).round(1)
if __name__=='__main__':
    for nm,o in dict(hana={0:(434,94),45:(402,94),90:(332,92),135:(284,98),315:(434,99)},wa_saki={0:(490,122),45:(474,118),90:(396,120),135:(270,122),180:(234,126)},musubi={0:(448,113),45:(410,112),90:(340,112)},tare1={0:(420,136),45:(362,136),90:(287,134)},tare2={0:(478,160),45:(432,162),90:(328,160),135:(258,158)}).items():
        P,e=san(o);print(nm,P.round(4).tolist(),e.tolist())
