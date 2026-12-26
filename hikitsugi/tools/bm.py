import sys,json,urllib.parse,subprocess
m,s,out=sys.argv[1:4]; R=json.loads(sys.argv[4]); r=subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewm.html?m={m}&s={s}&r='+urllib.parse.quote(json.dumps(R)),out,'2400',str(250*len(R))],capture_output=True,text=True); print([l for l in (r.stdout+r.stderr).split('\n') if 'ERR' in l or 'Error' in l][:5])
