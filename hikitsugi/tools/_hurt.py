import sys
s=open('okiashi.py').read()
s=s.replace("out.push([p.rig.name,o])","const Z=p.rig._fu,j=p.rig.j;out.push([p.rig.name,o,[p.rig.gy.toFixed(3),Z?Z.w.toFixed(2):'-',(p.rig._ks.t).toFixed(3),j.footR.f.map(x=>x.toFixed(0)).join(),j.shinR.f.map(x=>x.toFixed(0)).join(),j.legR.f.map(x=>x.toFixed(0)).join(),p.pos.z.toFixed(3),p.sp.toFixed(2),p.rig.k.root.rotation.x.toFixed(3)].join(' ')])")
i=s.index("X=np.array");s=s[:i]+"for i,x in enumerate(r[int(sys.argv[5]):int(sys.argv[6])]): print(i+int(sys.argv[5]),x[0],x[2])\n"
open('_hurt2.py','w').write(s)
