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
def ke(n_,f0,l0,w0,tn,mt,sp=.45,up=(.30,.55),jt=11):
    for i in range(n_):
        d=38+284*(i+rg.random()*.9)/n_; c,o,r,A=kw_(d); f=f0+rg.uniform(-jt,jt); p,n=kp_(d,f,.90); q=radians(f); dn=(o*sin(q)+V((0,1,0))*cos(q)) if f<95 else -(o*sin(q)+V((0,1,0))*cos(q)); t=V((o.z,0,-o.x)); sc=min(1,r/40+.2)
        if f>95: dn=o*-.3+V((0,-1,0))*.8
        tuft(B,'chest',mt,tuple(p),tuple(dn*.75+n*rg.uniform(*up)+t*(rg.uniform(-sp,sp)+.16*sin(i*.8))),tuple(n),l0*sc*rg.uniform(.75,1.25),w0*sc*rg.uniform(.8,1.2),tn+rg.uniform(-.035,.035),fw([p])[0],rg.uniform(-.3,.3),.12)
NF='r_iqNf'
for f0,n_,l0,w0,tn in ((-92,84,56,9,-.19),(-70,92,56,9,-.13),(-48,96,54,9.5,-.06),(-27,98,52,9.5,.0),(-6,98,48,9.5,.05),(16,96,45,9,.09),(38,92,42,9,.12),(60,86,38,8.5,.14),(84,78,33,8,.15),(112,64,27,7,.14),(142,52,20,6,.11)): ke(n_,f0,l0,w0,tn,NF)
ke(64,-80,64,8,-.10,FU,.5,(.35,.6)); ke(34,20,44,7,.10,FU,.5,(.25,.4),24)      # 線のある毛は少しだけ
