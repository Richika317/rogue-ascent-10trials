# 迷宮の主 第1形態
import os,sys; sys.path.insert(0,'/home/claude/nu')
from lib import *
import lib
SO=1480; B=Boss3(215,X,SO); lib.B=B
BN=[('hips',None,(X,640,10)),('belly','hips',(X,560,14)),('chest','belly',(X,470,4)),('neck','chest',(X,380,-6)),('head','neck',(X,344,-8)),('halo','head',(X,255,-104)),
 *[(f'tl{i}','hips' if i==1 else f'tl{i-1}',(X,y,z)) for i,y,z in ((1,720,40),(2,860,58),(3,1000,66),(4,1130,72),(5,1260,80),(6,1380,88))]]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('clav'+s,'chest',q(40,412,-14)),('arm'+s,'clav'+s,q(138,432,-52)),('fore'+s,'arm'+s,q(232,622,-78)),('hand'+s,'fore'+s,q(292,752,2)),
     *[(f'f{i}a{s}','hand'+s,q(o,808,z)) for i,o,z in ((1,306,36),(2,312,22),(3,312,6),(4,306,-10))],*[(f'f{i}b{s}',f'f{i}a{s}',q(o,838,z)) for i,o,z in ((1,312,46),(2,320,28),(3,320,8),(4,312,-14))],('tha'+s,'hand'+s,q(276,782,28)),('thb'+s,'tha'+s,q(268,808,42)),
     *[(f'sF{i}{s}','hips' if i==1 else f'sF{i-1}{s}',q(*p)) for i,p in ((1,(76,660,50)),(2,(120,820,34)),(3,(170,980,10)),(4,(190,1140,0)))],
     *[(f'sS{i}{s}','hips' if i==1 else f'sS{i-1}{s}',q(*p)) for i,p in ((1,(150,660,-40)),(2,(210,840,-90)),(3,(270,1020,-170)),(4,(330,1180,-260)))],
     *[(f'sB{i}{s}','hips' if i==1 else f'sB{i-1}{s}',q(*p)) for i,p in ((1,(90,660,-110)),(2,(130,840,-190)),(3,(170,1020,-300)),(4,(200,1190,-410)))],
     *[(f'cp{i}{s}','arm'+s if i==1 else f'cp{i-1}{s}',q(*p)) for i,p in ((1,(246,622,-92)),(2,(262,780,-150)),(3,(262,920,-235)),(4,(262,1040,-330)))],
     *[(f'hr{i}{s}','head' if i==1 else f'hr{i-1}{s}',q(*p)) for i,p in ((1,(40,300,-60)),(2,(110,430,-150)),(3,(190,580,-250)),(4,(250,740,-340)))],
     *[(f'hs{i}{s}','head' if i==1 else f'hs{i-1}{s}',q(*p)) for i,p in ((1,(40,310,10)),(2,(66,420,46)),(3,(110,530,60)))]]
BN+=[(f'hb{i}','head' if i==1 else f'hb{i-1}',(X,y,z)) for i,y,z in ((1,280,-90),(2,430,-210),(3,600,-310),(4,770,-390))]
FORM=1
if os.environ.get('W'):
    for s,g in (('R',-1),('L',1)): BN+=[('wA'+s,'chest',(X+g*50,470,-100)),('wB'+s,'wA'+s,(X+g*190,{1:380,2:380,3:400}[FORM],-200)),('wC'+s,'wB'+s,(X+g*340,{1:420,2:420,3:380}[FORM],-320)),('wD'+s,'wC'+s,(X+g*440,{1:620,2:600,3:520}[FORM],-400))]
for b,p,c in BN: B.bone(b,p,c)
SG=((-1,'R'),(1,'L')); fl=lambda P,sd:[(X+sd*p[0],*p[1:]) for p in P]       # (中心からのよこ,y,z) → 左右
NW,NL,NV,ND,NK,NH,NP,GM='r_nuW','r_nuL','r_nuV','r_nuD','r_nuK','r_nuH','r_nuP','r_gemV'
wT=segw(B,[['hips','tl1','tl2','tl3','tl4','tl5','tl6'],['hips','belly','chest','neck']])
wS={s:segw(B,[[f'{c}{i}{s}' for i in (1,2,3,4)] for c in ('sF','sS','sB')]+[['tl1','tl2','tl3']],(600,720,'hips')) for _,s in SG}
wSl1={s:segw(B,[[f'cp{i}{s}' for i in (1,2,3,4)]],(600,680,'arm'+s)) for _,s in SG}
def wSl(P): P=np.array([tuple(p) for p in P],float); a,b=wSl1['L'](P),wSl1['R'](P); return np.where(P[:,:1]>512,a,b)
wH={s:segw(B,[['head']+[f'hr{i}{s}' for i in (1,2,3,4)],['head']+[f'hb{i}' for i in (1,2,3,4)]]) for _,s in SG}; wHs={s:segw(B,[['head']+[f'hs{i}{s}' for i in (1,2,3)]]) for _,s in SG}
wA={s:segw(B,[['clav'+s,'arm'+s,'fore'+s,'hand'+s]]) for _,s in SG}
EXP=lambda f:exec(compile(open('/home/claude/nu/'+f+'.py').read(),f,'exec'),globals())
EXP('koromo')
for f in (os.environ.get('P') or 'n1_karada,n1_nuno3,n1_suso,n1_kami,n1_atama,n1_kin,n1_kazari').split(','): EXP(f)
if os.environ.get('W'): EXP('tsubasa')
save(B,'nu1'+('w' if os.environ.get('W') else ''),int(os.environ.get('AO','0')))
