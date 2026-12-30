# 肩・胸・そで: 絵の 影の形と 細い金のつるを 体の面へのせる (第3形態)
def gold3(v): H,S,V,_=MK.hsv(3,v); g=((H>16)&(H<58)&(S>40)&(V>70)&(V<250)); n,L,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))); return np.isin(L,[i for i in range(1,n) if st[i,4]>=45])
hf0=Hada(3,0,C1=470,cx=CX_); LRc=lambda P:R_(P)|R_([(2*CX_-x,y) for x,y in P]); L0=KR.cls(0); G0=gold3(0)
k0=LRc([(462,352),(420,360),(360,392),(300,440),(262,520),(236,585),(262,610),(330,590),(372,540),(420,560),(452,470)])
hf0.nuri(k0,NN,NL,off=1.,k=.72,sig=2.8); 0
hf0.kin(k0&~G0,G0) if 0 else hf0.kin(k0|LRc([(CX_,350),(440,350),(420,470),(440,560),(460,640),(CX_,700)])|LRc([(262,590),(330,592),(330,700),(300,860),(262,800)]),G0,NB,off=6,top=8,sl=1.,step=4)
for sd in (-1,1):
    h=Hada(3,1,sd,C1=470); L1=KR.cls(1); k1=R_([(440,350),(500,352),(560,380),(590,470),(612,560),(600,610),(470,606),(420,590),(392,520),(400,420)])
    h.nuri(k1,NN,NL,off=1.,k=.72,sig=2.8);  h.kin(k1,gold3(1),NB,off=6,top=8,step=4)
