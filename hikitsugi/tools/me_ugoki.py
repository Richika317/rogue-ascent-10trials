# 目線とまばたきを 前/あとで 同じ瞬間に撮る。python3 me_ugoki.py 出力.png キャラ [動画.mp4]
import re,sys,subprocess,os
src=open('/home/claude/me_kirikae.py').read();a=src.index("    for a,h in AN:\n        for j")
V=sys.argv[3] if len(sys.argv)>3 else ''
DY={'astral':.083,'elfin':.070}[sys.argv[2]];sys.argv=['x',sys.argv[1],sys.argv[2],'8123',f'window.DY={DY}']
src=src[:a]+'''
    def sh(a,h,j,G): g.evaluate("([a,h,j,G])=>{EY.uEq.value.x=j;if(EY.uE0.value.y<4.19)EY.uE0.value.set(...(j?[.368,4.18,.251]:[.338,3.6,.27]));EY.uBk.value.set(G[2],G[0],G[1]);C(a,h)}",[a,h,j,G]);return Image.open(io.BytesIO(g.screenshot())).convert('RGB')
    for k_,(a,h,G) in enumerate(((0,0,(0,0,0)),(40,0,(0,0,0)),(-35,0,(0,0,0)),(0,22,(0,0,0)),(10,6,(.017,0,0)),(0,0,(0,.01,.6)))):
        for j in(0,1): sh(a,h,j,G).save(O.replace('.png',f'_{k_}{j}.png'))
    L=[]
    for nm,a,h,G in (('gaze +',0,8,(.017,0,0)),('gaze -',0,8,(-.017,0,0)),('gaze up',0,8,(.010,-.008,0)),('gaze 25',25,8,(.015,0,0)),('blink .35',0,0,(0,.006,.35)),('blink .65',0,0,(0,.01,.65)),('blink .85',20,0,(0,.01,.85)),('blink 1',20,0,(0,.01,1))):
        for j in(0,1): im=sh(a,h,j,G);ImageDraw.Draw(im).text((6,4),('NEW ' if j else 'NOW ')+nm,fill='yellow',font_size=20);L.append(im)
    o=Image.new('RGB',(S*4,HH*4));[o.paste(x,(i%4*S,i//4*HH)) for i,x in enumerate(L)];o.save(O)
    if V:
        import math,subprocess
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','24','-i','-','-pix_fmt','yuv420p','-crf','17',V],stdin=subprocess.PIPE)
        st=lambda t,a,b:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/(b-a))))
        for i in range(192):
            t=i/24;an=45*math.sin(t*math.pi/4) if t<8 else 0;h=6+16*st(t,2.,4.)-16*st(t,6,7.5)
            gx=.016*(st(t,1,1.08)-st(t,2.2,2.28))-.016*(st(t,3,3.08)-st(t,4.2,4.28))+.012*(st(t,5.4,5.48)-st(t,6.6,6.68));bk=0
            for b0 in(2.15,5.35): bk=max(bk,st(t,b0,b0+.08)-st(t,b0+.12,b0+.30))
            c=Image.new('RGB',(S,HH*2));
            for j in(0,1): im=sh(an,h,j,(gx,.008*bk,bk));ImageDraw.Draw(im).text((8,4),'NEW' if j else 'NOW',fill='yellow',font_size=24);c.paste(im,(0,j*HH))
            c.save(ff.stdin,'PNG')
        ff.stdin.close();ff.wait()
    b.close()
'''
exec(src)
