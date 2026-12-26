import json,re,copy
d=json.load(open('staffswing.json')); f='game/js/motion.js'; s=open(f).read()
RET=json.load(open('staffret.json')) if __import__('os').path.exists('staffret.json') else {}
for n in RET:
    for q,t in zip(d[n],RET[n]): q[0]=t
for n,t,B in (('e1',.50,.5),('e2',.56,.5),('e3',.52,.5),('e4',.94,.7),('throwd',.62,.5)):
    o=copy.deepcopy(d[n][-1][1]); o['B']=B; d[n].append([t,o])
F=lambda x:json.dumps(x,separators=(',',':'))
K=lambda L:'['+','.join(f"[{t},{{"+','.join(k+':'+F([round(v,1 if k!='M' else 2) for v in w] if isinstance(w,list) else w) for k,w in o.items())+"}]" for t,o in L)+']'
s=re.sub(r"// 杖の振り: .*?// 杖ここまで\n","",s,flags=re.S)
b="// 杖の振り: 両手と杖の通り道を決め, 関節を逆算 (ikstaffswing.py)\nconst ST={"+",\n".join(n+':'+K(d[n]) for n in d)+"};\nfor(const n in ST){S[n]={K:ST[n]};if(n==='raise')S.raise2=S.raise;if(n[0]==='e'){const L=ST[n].slice(1),t0=L[0][0]-.03;S[n+'h']={K:L.map(([t,o])=>[t-t0,o])}}}\n// 杖ここまで\n"
i=s.index("export const SETS="); s=s[:i]+b+s[i:]; open(f,'w').write(s)
