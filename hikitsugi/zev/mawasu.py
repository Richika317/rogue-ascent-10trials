# 回る動画: python3 zev/mawasu.py 出力.mp4
import sys,subprocess;from playwright.sync_api import sync_playwright
W,H,N=900,1200,300
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':H});er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('http://localhost:8123/viewzv.html');g.wait_for_function("document.title=='ready'",timeout=90000);g.evaluate("V('kamae',240,0,.80,3.75)")
    for i in range(N):
        t=i/N
        if t<.72:a=-360*(lambda u:u*u*(3-2*u))(min(1,max(0,(t-.06)/.60)));y,d=.80,3.75
        else:u=min(1,(t-.72)/.10);u=u*u*(3-2*u);a=-12*u;y,d=.80+.47*u,3.75-2.5*u
        g.evaluate(f"V('',2,{a},{y},{d})");g.screenshot(path=f'/tmp/vz/{i:04d}.jpg',type='jpeg',quality=93)
    print(er[:3]);b.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i','/tmp/vz/%04d.jpg','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-movflags','+faststart',sys.argv[1]])
