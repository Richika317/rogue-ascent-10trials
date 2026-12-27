# ---- 第2形態の飾り ----
q0=lambda x,y:mask_poly(comp(0,x,y)); q1=lambda x,y:mask_poly(comp(1,x,y))
hwr=lambda:None
# 額のひし形
put_gold(0,q0(743,210),depth(0,[(743,140,380),(743,210,408),(743,268,404),(712,210,392),(774,210,392)],off=0),'head',mir=False,h=14,th=12,st=13); dia(B,'head',X,206,420,16,36,12,GM_,0,GD,(0,.1,1),HW)
# 内の角・外の角(うしろへ大きく反る)
put_gold(0,q0(868,130),depth(0,[(X+75,250,372),(X+100,180,350),(X+140,110,318),(X+200,140,296),(X+103,5,236),(X+130,60,280)],off=0),'head',h=17,th=7,st=16,dbl=1)
mo=comp(0,1045,200)|comp(0,1016,75); mo=cv2.morphologyEx(mo.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))>0; vs_=view3(n_,0); hs_=cv2.cvtColor(vs_,cv2.COLOR_RGB2HSV).astype(int); dk=(hs_[...,2]<150)&(np.abs(vs_.astype(int)-250).max(2)>60); bx=np.zeros_like(mo); bx[4:170,955:1075]=1; dk=cv2.morphologyEx((dk&bx).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0; mo2=cv2.morphologyEx((mo|dk).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0
PO=mask_poly(mo2,1.7,900); put_gold(0,PO,depth(0,[(X+200,262,318),(X+270,290,300),(X+300,200,276),(X+390,185,246),(X+330,120,206),(X+350,80,176),(X+250,50,110),(X+195,8,40)],off=0),'head',h=21,th=7,st=20,dbl=1,tf_=lambda x,y:-.34*sst(150,60,y)*sst(1085,1045,x))
# 胸のひし形
PC=q0(743,560); put_gold(0,PC,depth(0,[(X,490,352),(X,560,372),(X,630,356),(X+80,545,340),(X-80,545,340)],off=0),'chest',mir=False,h=15,th=12,st=14); dia(B,'chest',X,548,384,24,46,14,GM_,0,GD,(0,0,1),lambda P:rigid(B,'chest',len(P)))
# 肩の刃 + むらさきの光
for (x,y),z in (((X+235,410),(250,232)),((X+212,550),(236,236))):
    PLs=q0(x,y); c=np.array(PLs[0][0]).mean(0); put_gold(0,PLs,depth(0,[(c[0],c[1],z[0]+16),(c[0]-30,c[1]-80,z[0]+16+6),(c[0]+40,c[1]+40,z[0]+16-46),(c[0]-20,c[1]+80,z[1]+16)],off=0),'chest',h=13,th=10,st=16)
crack(0,[[(X+205,452),(X+248,440),(X+262,470),(X+252,520),(X+268,560),(X+262,590),(X+244,560),(X+238,510),(X+230,470)]],depth(0,[(X+240,440,244),(X+250,500,234),(X+262,560,222)],off=0),'chest',GL,h=5)
# 前足・後ろ足のすね当て(宝石つき)
m6=comp(0,(382*2.385),785); PB=mask_poly(m6,1.6); cx=X+LG['wri'][0]; dx_=cx-912
fb=depth(0,[(912,700,218),(912,790,252),(912,880,258),(850,800,226),(975,800,226),(985,690,160),(860,860,232),(960,880,226)],off=0)
put_gold(0,PB,fb,'footFL',h=15,th=11,st=15,tf=lambda q:V((q.x+(dx_ if q.x>X else -dx_),q.y,q.z)),wt=None)
for sd,s in ((-1,'R'),(1,'L')): dia(B,'footF'+s,X+sd*LG['wri'][0],786,266,22,46,14,GL,0,GD,(0,0,1),lambda P,s=s:rigid(B,'footF'+s,len(P)))
mo_=cut(comp(1,503,800),500,0,1536,1024); PBo=mask_poly(mo_); put_gold(1,PBo,depth(1,PL=PBo,off=10,quad=False),'footFL',h=11,th=9,st=15)
PR=q1(1100*2.385-1536,775); c=np.array(PR[0][0]).mean(0); fr=depth(1,PL=PR,off=20,quad=False); put_gold(1,PR,fr,'footBL',h=15,th=11,st=15)
gx,gy=1095,790; g3=P3(1,gx,gy,fr(gx,gy)+16)
for sd,s in ((-1,'R'),(1,'L')): dia(B,'footB'+s,X+sd*(g3.x-X),gy,g3.z,20,42,13,GL,0,GD,(sd*ST,0,CT),lambda P,s=s:rigid(B,'footB'+s,len(P)))
# しっぽの大きな爪 と 小さい爪・腰の星
for (x,y),t,k_,l_ in (((557*2.385,600),.78,1.0,86),((573*2.385,430),.96,.9,60)):
    PLt=q0(x,y); c=np.array(PLt[0][0]).mean(0); p=TC[int(t*48)]
    put_gold(0,PLt,lambda x,y:0.,'tail6',mir=False,h=22 if k_==1 else 10,dbl=1,th=8,st=20,wt=lambda P:rigid(B,'tail6' if 1 else 'tail7',len(P)),tf=lambda q,p=p,c=c,k_=k_,l_=l_:V((p.x-14+(q.x-c[0])*k_*.92,p.y+(q.y-c[1])*k_*.92,p.z+q.z+l_)))
for x,y in ((1085*2.385-1536,520),): PLq=q1(x,y); put_gold(1,PLq,depth(1,PL=PLq,off=8,quad=False),'hips',h=8,th=6,st=10,wt=sm_bw)
