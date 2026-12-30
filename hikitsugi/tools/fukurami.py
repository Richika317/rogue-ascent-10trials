# 顔の下半分: 今 − 手本 (mm, +=ふくらみすぎ)。高さ×向き
import re,numpy as np,sys
sys.path.insert(0,'/home/claude');from ago import glb;from rin import sasae
s=open('/home/claude/ago_rin.py').read();exec(s[s.index('_YT='):s.index('def _rin')])
P,F,_=glb(sys.argv[1] if len(sys.argv)>1 else '/home/claude/game/models/astral.glb',lambda m,n:n=='face');E=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[0,2]]]),1),axis=0);t=np.linspace(0,1,5)[:,None,None];S=sasae((P[E[:,0]]*(1-t)+P[E[:,1]]*t).reshape(-1,3),np.array(_YT)/1e3)
print('高さ   '+' '.join('%5d°'%k for k in(0,15,30,45,60,75,90)))
for i,y in enumerate(_YT):print('%6.1f '%y+' '.join('   -- ' if _HT[k][i] is None or np.isnan(S[k][i]) else '%+6.1f'%(S[k][i]*1000-_HT[k][i]) for k in(0,15,30,45,60,75,90)))
