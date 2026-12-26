# 2枚以上に写った点 → 立体の位置
import json,numpy as np
from cam import proj
from scipy.optimize import least_squares
D=json.load(open('cam.json')); f,C,PP=D['f'],D['C'],D['PP']
def pj(v,X): i={'F':0,'S':1,'Q':2}[v]; X=np.asarray(X,float)*([-1,1,1] if v=='Q' else [1,1,1]); return proj(C[i],f[i],PP[i],X)
def tri(center=False,**o):
    if 'F' in o: o['F']=(PP[0][0]*2-o['F'][0],o['F'][1]) if o['F'][0]<649 else o['F']      # 正面は右がわ(x>0)にそろえる
    g=lambda x: np.concatenate([pj(v,[0 if center else x[0],x[1],x[2]])-np.array(p) for v,p in o.items()]+([[x[0]]] if center else []))
    s=least_squares(g,[10,-5,20]); return np.array([0 if center else s.x[0],*s.x[1:]]),np.abs(g(s.x)).max()
EYE=dict(e8E=dict(F=(247,883),Q=(454,905),S=(310,970)),e9E=dict(F=(266,878),Q=(498,903)),e9b=dict(F=(293,925),Q=(533,957)),e9c=dict(F=(318,942),Q=(560,977)),k1=dict(F=(362,948),Q=(608,984)),k2=dict(F=(403,949),Q=(652,982)),k3=dict(F=(473,945),Q=(727,980)),k4=dict(F=(533,928),Q=(785,958)),k5=dict(F=(550,896),Q=(812,925)),k6=dict(F=(571,896),Q=(837,926)),k7=dict(F=(530,896),Q=(787,925)),
 o1=dict(F=(232,800),Q=(484,817),S=(260,897)),o2=dict(F=(268,766),Q=(578,787)),o3=dict(F=(325,761),Q=(661,786)),o4=dict(F=(390,760),Q=(735,788)),o5=dict(F=(459,771),Q=(788,801)),o6=dict(F=(528,792),Q=(835,826)),o7=dict(F=(588,821),Q=(879,856)),o8=dict(F=(620,827),Q=(908,862)),
 d8=dict(F=(256,706),Q=(491,730)),d2=dict(F=(604,718),Q=(909,751)),d3=dict(F=(560,716),Q=(864,742)))
BALL=dict(pupil=dict(F=(423,893),Q=(697,925)),irL=dict(F=(357,893),Q=(621,923)),irR=dict(F=(489,893),Q=(747,926)),whL=dict(F=(310,870),Q=(560,900)))
LASH=dict(tipo=dict(F=(240,812),Q=(489,834)),inn=dict(F=(530,893),Q=(787,922)),botM=dict(F=(400,840),Q=(655,866)))
EAR=dict(a=dict(F=(158,766),Q=(184,768),S=(512,882)),b=dict(F=(130,757),Q=(133,745),S=(540,873)),c=dict(F=(110,774),Q=(75,760),S=(582,893)),d=dict(F=(106,823),Q=(55,818),S=(612,948)),e=dict(F=(113,860),Q=(50,858),S=(626,985)),f=dict(F=(129,905),Q=(62,910),S=(629,1030)),g=dict(F=(151,950),Q=(92,960),S=(626,1072)),h=dict(F=(187,980),Q=(147,1000),S=(618,1098)),i=dict(F=(226,1015),Q=(213,1032),S=(590,1118)),j=dict(F=(250,1028),Q=(245,1048)),z=dict(F=(178,812),Q=(226,818),S=(493,920)),
 p11=dict(F=(131,792),Q=(106,785),S=(580,908)),p12=dict(F=(142,790),Q=(133,782),S=(560,903)),p13=dict(Q=(180,803),S=(535,918)),p21=dict(F=(133,826),Q=(90,820)),p22=dict(F=(163,838),Q=(133,836)),p23=dict(F=(184,862),Q=(177,870)),p31=dict(F=(139,857),Q=(92,853)),p32=dict(F=(170,879),Q=(130,878)),p33=dict(F=(197,908),Q=(174,912)),p41=dict(F=(143,889),Q=(90,890)),p42=dict(F=(165,915),Q=(118,920)),p43=dict(F=(196,949),Q=(165,957)),p44=dict(F=(232,980),Q=(220,993)))
CHIN=dict(chin=dict(F=(649.5,1431),S=(470,1412)))
if __name__=='__main__':
    O={}
    for G in (EYE,BALL,LASH,EAR,CHIN):
        for k,o in G.items(): x,e=tri(center=k in('chin',),**o); O[k]=x.tolist(); print(k,x.round(1),'ずれ',round(e,1))
    # あごの線: 正面の赤い線の点 と, ななめの赤い線 の交わる所
    from scipy.optimize import brentq
    RQ=np.array([(313,1025),(350,1145),(420,1255),(485,1313),(545,1358),(607,1392),(660,1420),(710,1440),(748,1446),(775,1444)],float)
    def onF(x,y,z):    # 正面の画素(x,y) と 奥行き z → 立体
        s=least_squares(lambda q:pj('F',[q[0],q[1],z])-np.array([PP[0][0]*2-x,y]),[10,-30]); return np.array([*s.x,z])
    for n,(x,y) in enumerate(((475,1340),(500,1352),(525,1367),(555,1388),(580,1404),(607,1420),(630,1427))):
        zs=np.linspace(-5,22,28); d=[]
        for z in zs: q=pj('Q',onF(x,y,z)); d.append(q[1]-np.interp(q[0],RQ[:,0],RQ[:,1]))
        d=np.array(d); k=np.where(np.sign(d[1:])!=np.sign(d[:-1]))[0]
        if len(k): i=k[0]; z=zs[i]-d[i]*(zs[i+1]-zs[i])/(d[i+1]-d[i]); O[f'jaw{n}']=onF(x,y,z).tolist(); print(f'jaw{n}',onF(x,y,z).round(1))
        else: print('jaw',n,'なし',d.round(0)[[0,-1]])
    json.dump(O,open('ten3d.json','w'))
