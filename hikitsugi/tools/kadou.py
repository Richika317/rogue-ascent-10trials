# 関節の動く範囲のチェック: motion.js の全部のポーズの角度を 人の体の限界とくらべる: python3 kadou.py
# 決まり(motion.js の先頭): 腕と脚は - で前へ上がる, fore は - で曲がる, shin は + で曲がる
import re
s=open('/home/claude/game/js/motion.js').read()
LIM={'fore':(0,(-150,5),'ひじ: 曲げ150度まで, 逆には曲がらない'),'shin':(0,(-3,140),'ひざ: 曲げ140度まで, 逆には曲がらない'),'leg':(0,(-125,35),'もも: 前へ125度, 後ろへ35度まで'),
     'hand':(0,(-80,110),'手首(武器を持つ向きもふくむ)'),'head':(0,(-50,50),'頭: 上下50度まで'),'chest':(0,(-35,60),'胸: そり35度, 前まげ60度まで')}
LY={'head':80,'chest':50,'hips':None}
bad={}
for ln,line in enumerate(s.split('\n'),1):
    for m in re.finditer(r'(\w+):\{',line): pass
    names=[(m.start(),m.group(1)) for m in re.finditer(r'(\w+):\{',line)]
    for m in re.finditer(r'\b(fore|shin|leg|hand|head|chest)([RL]?):\[(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)\]',line):
        j=m.group(1); v=[float(m.group(i)) for i in(3,4,5)]; ax,(lo,hi),_=LIM[j]; pose=[n for p,n in names if p<m.start()]; pose=pose[-1] if pose else '?'
        if not lo<=v[ax]<=hi: bad.setdefault(j,[]).append((ln,pose,m.group(2),v[ax]))
        if j in LY and LY[j] and abs(v[1])>LY[j]: bad.setdefault(j+'のねじり',[]).append((ln,pose,m.group(2),v[1]))
n=len(re.findall(r'\b(fore|shin|leg|hand|head|chest)[RL]?:\[',s)); print('調べた角度の数',n)
for j,l in bad.items():
    print(j,LIM.get(j,(0,0,'左右%s度まで'%LY.get(j.replace('のねじり',''),'')))[2],'→ はみ出し',len(l)); 
    for x in sorted(l,key=lambda e:-abs(e[3]))[:6]: print('   行%d %s %s %s'%x)
