# 逆手さがし: 手のひらの 小指→人さし指 の向きと 刃の向きの角度(0〜60=ふつう, 90をこえたら 逆手)。手首の曲がりも。python3 sakate.py キャラ [PORT] [名前,…] / 全コマ
import re
k=open('/home/claude/ugoki_strip.py').read();i=k.index("    RW=[]")
b='''
    BAD=0
    for nm,run,ev,N,show in SC:
        g.keyboard.up('KeyW');g.evaluate('()=>{const p=__t.p;for(let i=0;i<90;i++)F();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)F()}')
        if run: g.keyboard.down('KeyW');g.evaluate('()=>{for(let i=0;i<50;i++)F()}')
        R_=[]
        for f in range(N):
            for at,a in ev:
                if at==f:
                    if a=='stop':g.keyboard.up('KeyW')
                    elif a=='hurt':g.evaluate('()=>{__t.p.inv=0;__t.hurt(20)}')
                    elif a[0]=='+':g.keyboard.down(K)
                    elif a[0]=='-':g.keyboard.up(K)
                    else:g.evaluate('(a)=>__t.press(a)',a)
            R_.append(g.evaluate("""()=>{const d=F();const R=__t.p.rig,n=R.n,S=R.k.roll||n.weaponR,V=__t.p.pos.constructor,q=x=>n[x].getWorldPosition(new V()).toArray();const a=S.localToWorld(new V(0,0,0)).toArray(),b=S.localToWorld(new V(0,0,1)).toArray();return [R.name,a,b,q('fgR11'),q('fgR41'),q('foreR'),q('handR'),q('fgR01'),q('fgR21')]}"""))
        nz=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True);X=[np.array([r[c] for r in R_]) for c in range(1,9)];d=nz(X[1]-X[0]);t=nz(X[2]-X[3]);an=np.degrees(np.arccos((d*t).sum(1).clip(-1,1)));wr=np.degrees(np.arccos((nz(X[5]-X[4])*nz((X[2]+X[3])/2-X[5])).sum(1).clip(-1,1)));fa=np.degrees(np.arccos((nz(X[5]-X[4])*d).sum(1).clip(-1,1)))
        print(nm,'刃と親指側の角度 最小%.0f 最大%.0f | 手首の曲がり 最大%.0f'%(an.min(),an.max(),wr.max()))
        for f in range(N):
            if os.environ.get('ALL') or an[f]>75 or fa[f]>125:print('   ',f,R_[f][0],'親指側と%.0f度 手首%.0f度 前腕と刃%.0f度'%(an[f],wr[f],fa[f]))
    b.close()
'''
open('/home/claude/_sk.py','w').write(k[:i]+b);import runpy;runpy.run_path('/home/claude/_sk.py',run_name='__main__')
