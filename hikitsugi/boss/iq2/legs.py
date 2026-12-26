C=Clay(CX); C.cap('leg*',(41,858,15),(41,948,21),37.6,32.6,k=10); C.cap('shin*',(41,952,21),(41,1060,8),31.6,31.2,k=12); C.cap('shin*',(41,1060,8),(40,1290,-9),31.2,18.8,k=12); C.ell('leg*',(41,800,14),(80,42,80),k=2,op='-'); body(B,C,WH,2.4,12000,8,lambda x,y,z:.15,.04)
lw=lambda s:(lambda P:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[920,970,1290,1330,1380,1396],[0,1,1,2,2,3])) for p in P]))
C=Clay(CX); C.cap('foot*',(40,1285,-10),(40,1335,-14),17,17,k=12); C.cap('foot*',(40,1338,-8),(41,1376,34),16.5,14.5,k=14); C.cap('toe*',(41,1378,38),(41,1386,74),14,8,k=10); C.ell('foot*',(40,1346,-20),(15,16,16),k=10); body(B,C,SK,2.2,9000,7,None,.04)
C=Clay(CX); C.cap('foot*',(40,1366,-26),(40,1404,-28),9,5,k=8); C.cap('foot*',(41,1392,30),(41,1392,50),17,17,k=8); C.cap('toe*',(41,1396,52),(42,1398,88),16,8,k=10); C.cap('foot*',(40,1362,-26),(41,1390,28),9,8,k=10); C.ell('foot*',(41,1426,20),(90,20.5,200),k=2,op='-'); body(B,C,WH,2.2,7000,7,lambda x,y,z:.05,.08)
for sd,s in ((-1,'R'),(1,'L')):
    cx=X+sd*41
    def rg_(bone,y,r,cz,h=9,n=6,w=5,cx=cx,s=s): B.sheet(bone+s,GO,lambda u,v:(lambda a:(V((cx+sin(a)*r,y+h*v+w*cos(a*n)*(2*v-1),cz+cos(a)*r)),V((sin(a),0,cos(a)))))(2*pi*u),30,2,2,0,0,0,True,cu=True,wt=lambda T:rigid(B,bone+s,len(T)))
    rg_('leg',800,38.5,13,5,6,6); rg_('leg',846,36.5,16,7,8,9); dia(B,'leg'+s,cx,800,52,8,17,6,frm=GO,fr=.6); dia(B,'leg'+s,cx,854,53,11,22,8,frm=GO,fr=.8)
    rg_('shin',1062,30.5,8,3,5,7); dia(B,'shin'+s,cx,1056,40,8,14,6,frm=GO,fr=.9); dia(B,'shin'+s,cx,1096,38,5,10,5,frm=GO,fr=.5)
    rg_('shin',1236,21.5,-6,7,6,7); rg_('foot',1296,20.5,-12,6,5,6); dia(B,'shin'+s,cx,1246,18,10,20,7,frm=GO,fr=.9); dia(B,'foot'+s,cx,1300,10,7,9,6,frm=GO,fr=.6); dia(B,'foot'+s,cx,1352,28,8,20,6,frm=GO,fr=.5,n=(0,-.7,.7))
    for q in (-1,1): B.rod('foot'+s,GO,[(cx+q*14,1312,0),(cx+q*4,1334,18),(cx-q*12,1366,34),(cx-q*17,1386,40)],[(2.6,2.4)]*4,.02,6,4)
