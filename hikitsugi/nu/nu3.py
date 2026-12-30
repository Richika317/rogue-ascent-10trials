# 迷宮の主 第3形態: 枝角の冠, 白と黒の長い衣, 紫の割れ目, 二重に回る くずれた回廊
import os,sys; sys.path.insert(0,'/home/claude/nu')
from lib import *
import lib
SO=1470; B=Boss3(185,X,SO); lib.B=B; CX_=512
BN=[('hips',None,(X,640,30)),('belly','hips',(X,560,30)),('chest','belly',(X,460,24)),('neck','chest',(X,372,14)),('head','neck',(X,340,16)),('halo','head',(X,318,-60)),
 ('wa1','hips',(X,1100,-50)),('wa2','hips',(X,1230,-20)),*[(f'tl{i}','hips' if i==1 else f'tl{i-1}',(X,y,z)) for i,y,z in ((1,760,70),(2,940,74),(3,1120,76),(4,1300,76))]]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('clav'+s,'chest',q(46,404,0)),('arm'+s,'clav'+s,q(112,424,-18)),('fore'+s,'arm'+s,q(238,606,-34)),('hand'+s,'fore'+s,q(306,740,2)),
     *[(f'f{i}a{s}','hand'+s,q(o,y,z)) for i,o,y,z in ((1,334,782,24),(2,336,792,8),(3,330,796,-8),(4,318,794,-22))],*[(f'f{i}b{s}',f'f{i}a{s}',q(o,y,z)) for i,o,y,z in ((1,352,814,34),(2,350,828,12),(3,340,834,-8),(4,322,830,-26))],('tha'+s,'hand'+s,q(300,772,26)),('thb'+s,'tha'+s,q(296,796,40)),
     *[(f'sF{i}{s}','hips' if i==1 else f'sF{i-1}{s}',q(*p)) for i,p in ((1,(60,660,90)),(2,(90,840,110)),(3,(130,1020,150)),(4,(160,1200,170)))],
     *[(f'sS{i}{s}','hips' if i==1 else f'sS{i-1}{s}',q(*p)) for i,p in ((1,(130,660,-20)),(2,(180,840,-40)),(3,(250,1020,-70)),(4,(330,1180,-90)))],
     *[(f'sB{i}{s}','hips' if i==1 else f'sB{i-1}{s}',q(*p)) for i,p in ((1,(80,660,-90)),(2,(110,840,-170)),(3,(150,1020,-280)),(4,(180,1190,-370)))],
     *[(f'cp{i}{s}','clav'+s if i==1 else f'cp{i-1}{s}',q(*p)) for i,p in ((1,(170,520,-40)),(2,(230,640,-60)),(3,(240,780,-80)),(4,(260,900,-100)))],
     *[(f'hr{i}{s}','head' if i==1 else f'hr{i-1}{s}',q(*p)) for i,p in ((1,(40,310,-40)),(2,(130,430,-110)),(3,(220,560,-190)),(4,(240,720,-280)))],
     *[(f'hs{i}{s}','head' if i==1 else f'hs{i-1}{s}',q(*p)) for i,p in ((1,(36,326,20)),(2,(60,420,56)),(3,(80,520,70)))]]
BN+=[(f'hb{i}','head' if i==1 else f'hb{i-1}',(X,y,z)) for i,y,z in ((1,300,-60),(2,450,-160),(3,650,-280),(4,850,-350))]
FORM=3
if os.environ.get('W'):
    for s,g in (('R',-1),('L',1)): BN+=[('wA'+s,'chest',(X+g*50,470,-100)),('wB'+s,'wA'+s,(X+g*190,{1:380,2:380,3:400}[FORM],-200)),('wC'+s,'wB'+s,(X+g*340,{1:420,2:420,3:380}[FORM],-320)),('wD'+s,'wC'+s,(X+g*440,{1:620,2:600,3:520}[FORM],-400))]
for b,p,c in BN: B.bone(b,p,c)
SG=((-1,'R'),(1,'L')); fl=lambda P,sd:[(X+sd*p[0],*p[1:]) for p in P]
NN,NL,NV,ND,NK,NH,GM,NB,NI,NT='r_nuN','r_nuF','r_nuV','r_nuD','r_nuK','r_nuJ','r_gemV','r_nuB','r_nuI','r_nuT'; lib.GD=GD=NB
wAll=segw(B,[[f'{c}{i}{s}' for i in (1,2,3,4)] for _,s in SG for c in ('sF','sS','sB')],(560,680,'hips'))
wS={s:segw(B,[[f'{c}{i}{s}' for i in (1,2,3,4)] for c in ('sF','sS','sB')],(560,680,'hips')) for _,s in SG}
wC={s:segw(B,[['clav'+s]+[f'cp{i}{s}' for i in (1,2,3,4)]]) for _,s in SG}
wH={s:segw(B,[['head']+[f'hr{i}{s}' for i in (1,2,3,4)],['head']+[f'hb{i}' for i in (1,2,3,4)]]) for _,s in SG}; wHs={s:segw(B,[['head']+[f'hs{i}{s}' for i in (1,2,3)]]) for _,s in SG}
wA={s:segw(B,[['clav'+s,'arm'+s,'fore'+s,'hand'+s]]) for _,s in SG}; wBd=segw(B,[['hips','belly','chest','neck']]); wT=segw(B,[['hips','tl1','tl2','tl3','tl4']])
EXP=lambda f:exec(compile(open('/home/claude/nu/'+f+'.py').read(),f,'exec'),globals())
for f in (os.environ.get('P') or 'n3_karada,n3_nuno2,n3_kazari,n3_kami,n3_atama,n3_iseki').split(','): EXP(f)
if os.environ.get('W'): EXP('tsubasa')
save(B,'nu3'+('w' if os.environ.get('W') else ''),int(os.environ.get('AO','0')))
