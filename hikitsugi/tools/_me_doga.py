import sys,io,pickle,numpy as np
from playwright.sync_api import sync_playwright as P
from PIL import Image
PORT,CH,OUT,N=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]);s=open('meen.py').read();S=330;AU=0;im=[]
a=s.index("    b=p.chromium");e=s.index("    print('目の数'")
with P() as p:
    exec('\n'.join(l[4:] for l in s[a:e].replace('mood.eye}','mood.eye||{x:0}}').split('\n')))
    for i in range(N): g.evaluate("()=>{G();__t.draw()}");im.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((480,480),Image.LANCZOS))
    b.close()
A=[np.array(x.crop((90,100,390,200)).convert('L')).astype(int) for x in im];d=[np.abs(A[i]-A[i-1]).mean() for i in range(1,len(A))];pickle.dump(([x.tobytes() for x in im],d),open(OUT,'wb'));print(CH,PORT,'大きく変わったコマ',np.argsort(d)[-8:])
