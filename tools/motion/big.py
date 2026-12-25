import json,urllib.parse,subprocess
P=[dict(p=[[0,'k3',40]],ts=[.08,.134,.151,.167,.2,.36],a=a) for a in (0,35,90,-140)]
r=subprocess.run(['python3','/home/claude/shot.py','http://localhost:8123/view17.html?c=astral&r='+urllib.parse.quote(json.dumps(P)),'/home/claude/msw.png','2040','1360'],capture_output=True,text=True); print([l for l in r.stdout.split('\n') if 'ERR' in l],r.stderr[-200:])
