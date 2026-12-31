# 迷宮の主 第2形態: 角と うろこの冠, 白い たてがみ, 黒い鎧, 迷宮の円盤
import os,sys; sys.path.insert(0,'/home/claude/nu')
from lib import *
import lib
SO=1500; B=Boss3(205,X,SO); lib.B=B; CX_=511
BN=[('hips',None,(X,640,30)),('belly','hips',(X,560,34)),('chest','belly',(X,460,30)),('neck','chest',(X,360,16)),('head','neck',(X,330,20)),('halo','head',(X,268,-90)),('ban','hips',(X,1262,-60)),('ken0','ban',(X,1290,300))]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('clav'+s,'chest',q(60,400,0)),('arm'+s,'clav'+s,q(182,430,-14)),('fore'+s,'arm'+s,q(236,566,6)),('hand'+s,'fore'+s,q(312,672,96)),
     *[(f'f{i}a{s}','hand'+s,q(o,y,z)) for i,o,y,z in ((1,372,692,150),(2,366,716,150),(3,352,728,140),(4,334,728,126))],*[(f'f{i}b{s}',f'f{i}a{s}',q(o,y,z)) for i,o,y,z in ((1,398,716,186),(2,384,748,182),(3,364,760,170),(4,340,756,152))],('tha'+s,'hand'+s,q(350,646,136)),('thb'+s,'tha'+s,q(372,630,166)),
     *[(f'sF{i}{s}','hips' if i==1 else f'sF{i-1}{s}',q(*p)) for i,p in ((1,(70,660,90)),(2,(100,800,90)),(3,(140,940,80)),(4,(180,1080,60)))],
     *[(f'sS{i}{s}','hips' if i==1 else f'sS{i-1}{s}',q(*p)) for i,p in ((1,(150,660,-20)),(2,(200,820,-60)),(3,(280,960,-100)),(4,(360,1080,-140)))],
     *[(f'sB{i}{s}','hips' if i==1 else f'sB{i-1}{s}',q(*p)) for i,p in ((1,(80,660,-140)),(2,(110,820,-250)),(3,(150,980,-370)),(4,(180,1130,-440)))],
     *[(f'cp{i}{s}','chest' if i==1 else f'cp{i-1}{s}',q(*p)) for i,p in ((1,(140,470,-80)),(2,(190,600,-120)),(3,(240,720,-170)),(4,(290,830,-220)))],
     *[(f'hr{i}{s}','head' if i==1 else f'hr{i-1}{s}',q(*p)) for i,p in ((1,(50,300,-50)),(2,(170,430,-150)),(3,(290,580,-250)),(4,(380,760,-330)))],
     *[(f'hs{i}{s}','head' if i==1 else f'hs{i-1}{s}',q(*p)) for i,p in ((1,(46,316,20)),(2,(110,370,40)),(3,(140,440,50)))]]
BN+=[(f'hb{i}','head' if i==1 else f'hb{i-1}',(X,y,z)) for i,y,z in ((1,290,-70),(2,420,-230),(3,600,-370),(4,800,-450))]
FORM=2
if os.environ.get('W'):
    for s,g in (('R',-1),('L',1)): BN+=[('wA'+s,'chest',(X+g*50,470,-100)),('wB'+s,'wA'+s,(X+g*190,{1:380,2:380,3:400}[FORM],-200)),('wC'+s,'wB'+s,(X+g*340,{1:420,2:420,3:380}[FORM],-320)),('wD'+s,'wC'+s,(X+g*440,{1:620,2:600,3:520}[FORM],-400))]
for b,p,c in BN: B.bone(b,p,c)
SG=((-1,'R'),(1,'L')); fl=lambda P,sd:[(X+sd*p[0],*p[1:]) for p in P]
NW,NL,NV,ND,NK,NH,NP,GM='r_nuW','r_nuL','r_nuV','r_nuD','r_nuK','r_nuH','r_nuP','r_gemV'
wAll=segw(B,[[f'{c}{i}{s}' for i in (1,2,3,4)] for _,s in SG for c in ('sF','sS','sB')],(560,680,'hips')); wCa=segw(B,[[f'cp{i}{s}' for i in (1,2,3,4)] for _,s in SG],(440,520,'chest'))
wS={s:segw(B,[[f'{c}{i}{s}' for i in (1,2,3,4)] for c in ('sF','sS','sB')],(560,680,'hips')) for _,s in SG}
wH={s:segw(B,[['head']+[f'hr{i}{s}' for i in (1,2,3,4)],['head']+[f'hb{i}' for i in (1,2,3,4)]]) for _,s in SG}; wHs={s:segw(B,[['head']+[f'hs{i}{s}' for i in (1,2,3)]]) for _,s in SG}
wA={s:segw(B,[['clav'+s,'arm'+s,'fore'+s,'hand'+s]]) for _,s in SG}; wBd=segw(B,[['hips','belly','chest','neck']])
EXP=lambda f:exec(compile(open('/home/claude/nu/'+f+'.py').read(),f,'exec'),globals())
for f in (os.environ.get('P') or 'n2_karada,n2_nuno3,n2_kami,n2_boro,n2_atama,n2_ban').split(','): EXP(f)
if os.environ.get('W'): EXP('tsubasa')
save(B,'nu2'+('w' if os.environ.get('W') else ''),int(os.environ.get('AO','0')))
