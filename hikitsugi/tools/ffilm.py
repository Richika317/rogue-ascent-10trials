# Fのアクションの動画: ffilm.py キャラ ボス OUT.mp4 種類,種類,...
import sys,os,shutil,subprocess
src=open('/home/claude/fatet.py').read().split('with P() as p:')[0]; exec(src)
ch,i,out,ks=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4].split(','); D='/tmp/ff_%s%d'%(ch,i); shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A); g=b.new_page(viewport=dict(width=960,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8130/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.evaluate(J,i)
    g.evaluate("()=>{window.an=()=>document.getAnimations().forEach(a=>{a.pause();if(!a._z){a._z=1;a._t=0}a._t+=1000/60;a.currentTime=a._t});window.nx=()=>{for(let q=0;q<3;q++){const b=__t.b;b.wait=99;b.axw=999;b.ax=[];b.gen=null;__t.step(1/60);__t.cam(1/60);an()}__t.draw();return __t.p.sp1==='F'&&__t.p.st==='sp'}}")
    n=0
    for k in ks:
        g.evaluate('k=>go(k)',k); e=0; m=0
        while e<9 and m<100:
            on=g.evaluate('nx()'); g.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=85); n+=1; m+=1; e=0 if on or m<5 else e+1
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','20','-i',D+'/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',out]); print(out,n)
