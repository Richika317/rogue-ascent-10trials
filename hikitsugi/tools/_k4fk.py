import json,re,numpy as np
from scipy.spatial.transform import Rotation as R
src=open('ken_tsukuru.py').read();exec(src[:src.index("M={}")].replace('import numpy','import numpy'))
E_=lambda v:R.from_euler('XYZ',v,degrees=True)
for t,o in json.load(open('ken_mae.json'))['k4'][1:]:
    Lh=E_(o['hips']);Lc=Lh*E_(o['chest']);Lu=Lc*E_(o['up']);pu=Lh.apply(REST['chest'])+Lc.apply(REST['up']);S=pu+Lu.apply(REST['armR']);SL=pu+Lu.apply(REST['armL'])
    La=Lu*E_(o['armR']);el=S+La.apply([0,-LU,0]);Lf=La*E_(o['foreR']);h=el+Lf.apply([0,-LF,0]);Lw=Lf*E_(o['handR']);g=h+Lw.apply(OFF);b=Lw.apply([0,0,1])
    print(t,'右肩',S.round(2),'左肩',SL.round(2),'にぎり',g.round(2),'刃',b.round(2),'右腕%.2f 左手まで%.2f'%(np.linalg.norm(h-S),np.linalg.norm(g-b*.105-SL)),'顔の前',Lu.apply([0,.2,.1]).round(2)+pu.round(2))
