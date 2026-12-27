# 毛皮のえり: 肩から落ちて腕をくるむ, 太い毛の輪。肩ははだかで見える
def kw_(d):
    A=abs((d+180)%360-180); a=radians(d)
    Rx=I(A,[38,70,100,180],[104,126,132,96]); Rz=I(A,[38,70,110,150,180],[74,60,58,56,54]); y=I(A,[38,70,110,150,180],[510,500,488,474,470]); r=I(A,[38,46,64,100,140,180],[8,30,50,58,34,24]); return V((X-1+sin(a)*Rx,y,-22+cos(a)*Rz)),V((sin(a),0,cos(a))).normalized(),r,A
def kp_(d,f,k=1.):
    c,o,r,A=kw_(d); q=radians(f); n=(o*cos(q)+V((0,-1,0))*sin(q)); return c+V((n.x*r*k,n.y*r*.92*k,n.z*r*k)),n
def fw(P):
    w=np.zeros((len(P),len(B.order)))
    for i,p in enumerate(P):
        t=sst(56,120,abs(p.x-X)); s='R' if p.x<X else 'L'; w[i,B.order.index('chest')]=1-t*.85; w[i,B.order.index('clav'+s)]=t*.5; w[i,B.order.index('arm'+s)]=t*.35
    return w
B.sheet('chest',FU,lambda u,v:kp_(38+284*u,-180+360*v,.86),64,14,2,0,0,lambda u,v:.10*sin(radians(-180+360*v))-.06,True); B.WT[len(B.P)-1]=fw(B.P[-1][2])
rg=random.Random(5)
for k,(f0,n_,l0,w0,tn) in enumerate(((-88,58,62,14,-.20),(-58,60,60,15,-.11),(-30,60,56,16,-.03),(-4,60,52,16,.04),(24,58,48,16,.10),(52,54,44,15,.14),(80,50,36,13,.17),(110,46,28,11,.17),(140,40,20,9,.14))):
    for i in range(n_):
        d=38+284*(i+rg.random()*.8)/n_; c,o,r,A=kw_(d); f=f0+rg.uniform(-9,9); p,n=kp_(d,f,.90); q=radians(f); dn=(o*sin(q)+V((0,1,0))*cos(q)) if f<95 else -(o*sin(q)+V((0,1,0))*cos(q)); t=V((o.z,0,-o.x)); sc=min(1,r/40+.2)
        if f>95: dn=o*-.3+V((0,-1,0))*.8
        tuft(B,'chest',FU,tuple(p),tuple(dn*.75+n*rg.uniform(.30,.55)+t*rg.uniform(-.45,.45)),tuple(n),l0*sc*rg.uniform(.8,1.2),w0*sc*rg.uniform(.85,1.2),tn+rg.uniform(-.03,.03),fw([p])[0],rg.uniform(-.25,.25),.12)
