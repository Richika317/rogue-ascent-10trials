# glb の部品の一覧: python3 buhin.py 元.glb 部品名 ymin ymax
import sys,numpy as np;from nui import *
n=Nui(sys.argv[1])
for t in n.T:
    if t['mn']!=sys.argv[2]:continue
    for c in np.unique(t['L']):
        q=t['L']==c;P=t['a']['POSITION'][q];C=np.median(t['a']['COLOR_0'][q][:,:3].astype(float),0)
        if P[:,1].min()>float(sys.argv[3]) and P[:,1].max()<float(sys.argv[4]):print(t['mat'],c,q.sum(),P.min(0).round(3),P.max(0).round(3),C)
