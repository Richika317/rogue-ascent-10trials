# 2回目のジャンプの回転を 1コマずつ大きく見る: python3 spinv.py キャラ 出力
import sys
src=open('/home/claude/pz.py').read(); i=src.index("    for n,a,h in L:"); j=src.index("W=Image.new")
sys.argv=['pz.py',sys.argv[1],sys.argv[2],'jump,0,0']
src=src[:i]+'''    g.evaluate("()=>{const t=__t,p=t.p;p.st='move';p.rig.pose('idle',30);window.ST=(n)=>{for(let k=0;k<n;k++){t.b.wait=99;t.b.gen=null;t.b.axw=99;t.b.ax=[];t.b.pos.set(0,0,-14);t.step(1/60)}};p.pos.set(0,0,6);p.v.set(0,0,0);p.air=false;p.yaw=0;ST(30);p.yaw=Math.PI/2;t.press('jump');ST(16);p.yaw=Math.PI/2;window.DD=0;CV=20;t.press('jump')}")
    for k in range(16):
        g.evaluate("()=>{ST(2);__t.cam(1);__t.draw()}"); g.screenshot(path='/tmp/_p.png'); I.append(Image.open('/tmp/_p.png').convert('RGB').copy())
W=Image.new('RGB',(8*240,2*280)); [W.paste(q.resize((240,280)),(k%8*240,k//8*280)) for k,q in enumerate(I)]; W.save(out)
'''
exec(compile(src,'spinv','exec'))
