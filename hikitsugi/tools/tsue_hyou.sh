# 杖の表を作り直して rig.js に入れる
cd /home/claude; T="連続攻撃,スキルA,スキルB,大技,空中攻撃,吹き飛び→起きる"
FLAGS="globalThis.TEKUBI=0;globalThis.HITO=0;globalThis.HIDARI0=1;" python3 kata_dump.py /tmp/yy/er.json elfin 8123 $T >/dev/null 2>&1; FLAGS="globalThis.TKD=1;" python3 kata_dump.py /tmp/yy/et.json elfin 8123 $T >/dev/null 2>&1
W="連続攻撃:e1,e2,e3,e4,idle スキルA:circ,raise2,throwd,idle スキルB:circ,raise,idle 空中攻撃:e1h,e2h,idle,e4h 吹き飛び→起きる:lie2,rise,idle"
for s in R L;do SIDE=$s python3 kaeshi_tsue.py /tmp/yy/er.json /tmp/yy/et.json $W | grep ==;done
python3 - <<'P'
import json,re
src={'e1':'連続攻撃','e2':'連続攻撃','e3':'連続攻撃','e4':'連続攻撃','raise':'スキルB','raise2':'スキルA','throwd':'スキルA','rise':'吹き飛び→起きる','e1h':'空中攻撃','e2h':'空中攻撃','e4h':'空中攻撃'}
def simp(P,e=6):
    if len(P)<3:return P
    (a,b),(c,d)=P[0],P[-1];m=0;k=0
    for i in range(1,len(P)-1):
        q=abs(P[i][1]-(b+(d-b)*(P[i][0]-a)/max(c-a,1e-6)))
        if q>m:m=q;k=i
    return simp(P[:k+1])[:-1]+simp(P[k:]) if m>e else [P[0],P[-1]]
p='/home/claude/game/js/rig.js';s=open(p).read()
for S,nm in (('R','TKE'),('L','TLE')):
    O=json.load(open(f'/tmp/yy/tsue{S}.json'));T={}
    for w,k in src.items():
        if S=='L' and w in('rise',):continue
        P=[[max(0,round(t-.02,3)),int(u)] for t,u in O[k][w]]
        if any(abs(u)>5 for t,u in P) or S=='L':T[w]=simp(P)
    t0=.115-.03;T['e3h']=simp([[round(t-t0,3),int(u)] for t,u in [[max(0,round(t-.02,3)),u] for t,u in O['連続攻撃']['e3']] if t>=t0])
    s,n=re.subn(r'(const '+nm+r'=(?:globalThis\.TKE0\?\{\}:)?)\{.*?\};',lambda m:m[1]+'{'+','.join(k+':'+json.dumps(v).replace(' ','') for k,v in T.items())+'};',s,count=1);assert n==1
open(p,'w').write(s)
P
