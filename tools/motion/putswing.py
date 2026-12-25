import json,re
d=json.load(open('swing.json'))
# メリハリ: 溜め(ゆっくり) → 斬り(一瞬) → 振り抜いて止まる
RET=dict(k1=[.034,.122,.150,.168,.184,.206,.255,.40],k2=[.034,.096,.114,.128,.144,.182,.29],k3=[.034,.108,.134,.151,.169,.196,.255,.38],k4=[.032,.10,.240,.268,.292,.314,.345,.47,.62])
for n in RET:
    assert len(RET[n])==len(d[n]),n
    for q,t in zip(d[n],RET[n]): q[0]=t
import copy
# 構えは最初の1〜2フレームで決め, 斬る直前まで溜める。振り抜いた後は止まりきらず立ち姿へ戻していく
for n,t in (('k4',.215),): d[n].insert(2,[t,copy.deepcopy(d[n][1][1])])
for n,t,B in (('k1',.56,.55),('k2',.52,.5),('k3',.60,.55),('k4',.98,.7)):
    o=copy.deepcopy(d[n][-1][1]); o['B']=B; d[n].append([t,o])
f='game/js/motion.js'; s=open(f).read(); s=re.sub(r"// 剣の振り: 手と刃.*?// 振りここまで\n","",s,flags=re.S)
F=lambda x:json.dumps(x,separators=(',',':'))
win=[*d['win'],[1.72,'A.win'],]
def K(L): return '['+','.join(f"[{t},{'A.win' if o=='A.win' else '{'+','.join(k+':'+F([round(v,1) for v in w] if isinstance(w,list) else w) for k,w in o.items())+'}'}]" for t,o in L)+']'
b="// 剣の振り: 手と刃の通り道を決め, 関節を逆算して曲線でつなぐ [時刻,姿勢]\nconst CUT={k1:"+K(d['k1'])+",\nk2:"+K(d['k2'])+",\nk3:"+K(d['k3'])+",\nk4:"+K(d['k4'])+"};\nfor(const n in CUT){A[n]={K:CUT[n]};const L=CUT[n].slice(n==='k4'?2:n==='k1'?1:0),t0=L[0][0]-.03;A[n+'h']={K:L.map(([t,o])=>[t-t0,o])}}\nA.winS={...A.win};A.win={K:"+K(d['win'])[:-1]+",[1.72,A.winS],[2.1,{...A.winS,chest:[-1,4,8]}]],...{}};\n// 振りここまで\n"
i=s.index("export const SETS="); s=s[:i]+b+s[i:]
s=re.sub(r"export const SWORD=\{g:\[.*?\],\n air:\[.*?\]\};","""export const SWORD={g:[{w:'k1',clip:1,a:.184,T:.42,m:1.15,po:1,tilt:-.72,flip:true},{w:'k2',clip:1,a:.130,T:.40,m:1.15,po:1,f:1,tilt:.62,flip:false},{w:'k3',clip:1,a:.162,T:.45,m:1.5,po:1.5,tilt:.03,flip:true,r:2.8},{w:'k4',clip:1,a:.312,T:.80,m:3,po:3.8,big:1,hop:1}],
 air:[{w:'k1',clip:1,a:.184,T:.40,m:1.05,po:.9,tilt:-.72,flip:true},{w:'k2',clip:1,a:.130,T:.37,m:1.05,po:.9,f:1,tilt:.62,flip:false},{w:'k4h',clip:1,a:.115,T:.5,m:2.4,po:3,big:1,slam:1}]};""",s,flags=re.S)
open(f,'w').write(s)
