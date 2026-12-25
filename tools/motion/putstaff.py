import json,re
o=json.load(open('staffrun.json')); J=lambda v:json.dumps(v,separators=(',',':'))
f='game/js/rig.js'; s=open(f).read()
s=re.sub(r'const SR=.*?;',lambda m:'const SR='+J({a:sum(o[b]['R'],[])+sum(o[b]['L'],[]) for a,b in (('a','-1'),('b','0'),('c','1'))})+';',s,1); open(f,'w').write(s)
f='game/js/motion.js'; s=open(f).read(); b=o['0']
i=s.index('run:{spr:2'); j=s.index('armR:',i); e=s.index('}',i)
s=s[:j]+','.join(n+':'+J(v) for n,v in zip(('armR','foreR','handR','armL','foreL','handL'),b['R']+b['L']))+s[e:]; open(f,'w').write(s)
