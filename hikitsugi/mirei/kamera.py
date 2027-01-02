# 手本のカメラ(遠さ D・高さ h)を しらべる: 輪かくの IoU が いちばん高い所
import numpy as np,cv2,sys;from PIL import Image;from playwright.sync_api import sync_playwright
S=.002;v=sys.argv[1] if len(sys.argv)>1 else 'low';M=np.load(f'mirei/mask_{v}.npz')['F'];FR=[0,30,60,90,120,150,178,210];print(M.shape)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':360,'height':480});g.goto('http://localhost:8123/viewc.html?m=models/_m&a=0&hy=1.56&l=.82&W=.0016');g.wait_for_function("document.title=='ready'",timeout=90000)
    for D,h in eval(sys.argv[2]):
        o=[]
        for f in FR:
            g.evaluate(f"PD={D*S};PH={(940-h)*S};Z({-1.5*f},{-360*S},{-20*S},{360*S},{940*S})");g.screenshot(path='/tmp/yy/_t.png');q=np.asarray(Image.open('/tmp/yy/_t.png').convert('RGB'));qm=(np.abs(q.astype(int)-255).max(2)>3).astype('u1');qm=cv2.morphologyEx(qm,cv2.MORPH_CLOSE,np.ones((7,7)))>0;rm=cv2.resize((M[f]>0).astype('u1'),(360,480),interpolation=0)>0
            if h is None:pass
            bst=max((((np.roll(np.roll(qm,d,1),e,0)&rm).sum()/(np.roll(np.roll(qm,d,1),e,0)|rm).sum()),d,e) for d in range(-4,5) for e in range(-4,5,2));o.append(bst)
        print(D,h,'%.4f'%np.mean([x[0] for x in o]),[(round(x[0],3),x[1]*2,x[2]*2) for x in o],flush=True)
