# コマと 角度の ずれを しらべる
import numpy as np,cv2;from PIL import Image;from playwright.sync_api import sync_playwright
S=.002;M=np.load('mirei/mask_low.npz')['F']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':360,'height':480});g.goto('http://localhost:8123/viewc.html?m=models/_m&a=0&hy=1.56&l=.82&W=.0016&pd=4.8&ph=.14');g.wait_for_function("document.title=='ready'",timeout=90000)
    for f in(0,30,61,90,120,150,178,210):
        rm=cv2.resize((M[f]>0).astype('u1'),(360,480),interpolation=0)>0;o=[]
        for da in range(-10,11,2):
            g.evaluate(f"Z({-1.5*f+da},{-360*S},{-20*S},{360*S},{940*S})");g.screenshot(path='/tmp/yy/_t.png');q=np.asarray(Image.open('/tmp/yy/_t.png').convert('RGB'));qm=(np.abs(q.astype(int)-255).max(2)>3).astype('u1');qm=cv2.morphologyEx(qm,cv2.MORPH_CLOSE,np.ones((7,7)))>0
            o.append((max((np.roll(qm,d,1)&rm).sum()/(np.roll(qm,d,1)|rm).sum() for d in range(-3,4)),da))
        print(f,[f'{d}:{x:.3f}' for x,d in o],'→',max(o)[1],flush=True)
