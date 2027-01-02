# ゼヴの道具: ミレイの kit と 同じ。骨だけ ちがう。単位 u=2mm, X=px-360(本人の左が+), Y=940-py, Z=前が+
_s=open('/home/claude/mirei/kit.py').read();_i=_s.index('BONES=[');_j=_s.index('NB=[b[0]')
HK=.93;WX,WY,WZ=222.,618.5,-5.      # 手の大きさ(ミレイの手 × .93), 手首の場所
def te_(p):return (( abs(p[0])-275)*HK+WX)*(1 if p[0]>=0 else -1),(p[1]-682.3)*HK+WY,(p[2]+6.5)*HK+WZ
def _bones():
    o=[('root',None,(0,0,0)),('hips','root',(0,452,4)),('chest','hips',(0,548,10)),('head','chest',(0,664,0))]
    for s,g in(('L',1),('R',-1)):
        T=lambda x,y,z:te_((x*g,y,z))
        o+=[('sako'+s,'chest',(14*g,628,2)),('arm'+s,'sako'+s,(47*g,627,-5)),('fore'+s,'arm'+s,(135*g,622,-6)),('hand'+s,'fore'+s,T(275,682.3,-6.5)),('palm'+s,'hand'+s,T(284,682.3,-5)),('weapon'+s,'hand'+s,T(302,676,-3))]
        o+=[('fg'+s+f'{i}1','palm'+s,T(x,y,z)) for i,x,y,z in((1,314.5,683.3,8.4),(2,316,684.3,.6),(3,314.5,683.6,-7.0),(4,311.5,681.9,-13.8))]
        o+=[('fg'+s+f'{i}2','fg'+s+f'{i}1',T(x,y,z)) for i,x,y,z in((1,333,683.,10.),(2,336,684.2,.9),(3,333.5,683.2,-8.1),(4,326.5,681.4,-16.))]
        o+=[('fg'+s+f'{i}3','fg'+s+f'{i}2',T(x,y,z)) for i,x,y,z in((1,344.5,681.2,10.6),(2,349,682.2,1.),(3,346,681.2,-8.6),(4,336,679.7,-17.))]
        o+=[('fg'+s+'01','palm'+s,T(287,678.6,6)),('fg'+s+'02','fg'+s+'01',T(317,675.4,21.2)),('leg'+s,'hips',(33*g,432,3)),('shin'+s,'leg'+s,(26*g,272,3)),('foot'+s,'shin'+s,(28.5*g,62,-8))]
        o+=[(f'tl{s}{i+1}',('chest' if i==0 else f'tl{s}{i}'),p) for i,p in enumerate([(70*g,610,-34),(100*g,520,-52),(110*g,420,-62),(104*g,320,-70),(112*g,230,-60)])]
        o+=[(f'kb{s}{i+1}',('head' if i==0 else f'kb{s}{i}'),p) for i,p in enumerate([(42*g,730,8),(50*g,695,6)])]
    o+=[(f'ob{i+1}',('hips' if i==0 else f'ob{i}'),p) for i,p in enumerate([(44,470,30),(62,380,38),(80,290,36),(92,210,32)])]+[('kusari','hips',(-34,462,40)),('ahoge','head',(-4,800,-6)),('kbB1','head',(0,735,-45)),('kbB2','kbB1',(0,695,-48))]
    return o
exec(_s[:_i]+'BONES=_bones()\n'+_s[_j:])
