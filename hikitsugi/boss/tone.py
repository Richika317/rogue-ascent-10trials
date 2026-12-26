import re,subprocess,cv2,numpy as np
f='/home/claude/game/js/cel.js'; base=open(f).read()
i=cv2.imread('/home/claude/richika317/rogue-ascent/images/enemies/boss_golem.png',-1); a=cv2.resize(i,(800,539)); m=(a[...,3]>220)&(a[...,2]*1.>a[...,0]*.75)&~((a[...,1]*1.>a[...,0]*1.3)); ref=np.sort(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY)[m]); q=np.linspace(.03,.97,24); R=np.quantile(ref,q)
best=None
for L in ((-.52,.70,.44),(-.5,.6,.62),(-.42,.6,.68)):
  for c0,c1 in ((.40,.62),(.46,.60),(.40,.72),(.34,.80)):
    s=re.sub(r"float t=\.?[\d.]+\+l\*[\d.]+",f"float t={c0}+l*{c1}",base); s=re.sub(r"normalize\(vec3\(-\.\d+,\.\d+,\.\d+\)\)\);float t","normalize(vec3(%.2f,%.2f,%.2f)));float t"%L,s); open(f,'w').write(s)
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewb.html?m=b_golem&w={800/118}&y={(533-269.5)/118}','/tmp/t.png','800','539'],capture_output=True); r=cv2.imread('/tmp/t.png'); mm=(np.abs(r.astype(int)-225).max(2)>8)&~((r[...,1]*1.>r[...,0]*1.3)); G=np.quantile(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)[mm],q); e=np.abs(G-R).mean(); print(L,c0,c1,round(e,2))
    if best is None or e<best[0]: best=(e,s)
open(f,'w').write(best[1])
