s=open('/home/claude/ugoki_strip.py').read();i=s.index("    RW=[]")
b='''
    r=g.evaluate("""async()=>{const T=await import('three'),R=__t.p.rig,n=R.n,V=T.Vector3,W=n.weaponR;for(let i=0;i<30;i++)F();R.k.root.parent.updateMatrixWorld(true);const L=v=>W.worldToLocal(v),o={};for(const x of ['palmR','fgR11','fgR21','fgR31','fgR41','fgR12','fgR42'])o[x]=L(n[x].getWorldPosition(new V())).toArray().map(v=>+v.toFixed(3));const h={};W.traverse(m=>{if(m.isMesh&&!m.userData.line&&m.name==='astral_sword'){const a=m.geometry.attributes.position,v=new V();for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i);m.localToWorld(v);W.worldToLocal(v);const z=Math.round(v.z*100);const q=h[z]||(h[z]=[0,0]);q[0]=Math.max(q[0],Math.abs(v.x));q[1]=Math.max(q[1],Math.abs(v.y))}}});return {o,h,g0:R.k.g0,gs:R.gs,sc:W.getWorldScale(new V()).toArray()}}""")
    print(r['o'],r['g0'],r['gs'],r['sc'])
    for z in sorted(map(int,r['h'])):
        if z<30:print(z,np.round(np.array(r['h'][str(z)])*1000).astype(int).tolist(),end=' ')
    b.close()
'''
open('/home/claude/_gp2.py','w').write(s[:i]+b)
