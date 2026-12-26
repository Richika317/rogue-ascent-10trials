B.sheet('head',GO,band,60,5,5,.2,3,0,True,wt=lambda T:rigid(B,'head',len(T)))
for sd,s in ((-1,'R'),(1,'L')):
    for d,h,l,w,tn in ((15,58,6,9,.05),(33,76,34,11,.0),(62,48,58,10,.06)):
        a=radians(sd*d); p=rp(sd*d,yb(d)-10,3); n=V((sin(a),0,cos(a))); D=V((sin(a)*l+sd*l*.25,-h,cos(a)*l*.3)); shard(B,'head',p,D,n,D.length*1.25,w,.7,tn,root=.6)
        for q in (-1,1): t=V((cos(a),0,-sin(a)))*q; B.cone('head',GO,[tuple(p+t*w*1.5+V((0,14,0))),tuple(p+t*w*1.25+D*.18),tuple(p+t*w*.5+D*.44)],3.8,.10,4,.3)
    for d in (22,43,52,73,86): p=rp(sd*d,yb(d)-2,7); a=radians(sd*d); dia(B,'head',*p,6,9,5,n=(sin(a),-.1,cos(a)))
    for d in (8,24,40,56,72): a=radians(sd*d); p=rp(sd*d,yb(d)+7,4); B.cone('head',GO,[tuple(p),tuple(p+V((0,8,0))),tuple(p+V((-sin(a)*3,17,-cos(a)*3)))],3.4,.10,4,.3)
    flake(B,'head',X+sd*74,350,-10,24,(sd*.65,0,.75))
    for P,r in (([(66,342,-34),(96,334,-40),(122,344,-44)],8),([(70,356,-34),(104,352,-42),(132,366,-46),(146,362,-48)],8),([(66,366,-34),(92,372,-40),(108,386,-42)],6)): B.cone('head',GO,cat([(X+sd*a_,b_,c_) for a_,b_,c_ in P],6),r*.66,.08,4,.3)
    shard(B,'head',(X+sd*92,336,-40),(sd*1,-.22,-.1),(0,0,1),44,7); shard(B,'head',(X+sd*104,354,-42),(sd*1,.26,-.1),(0,0,1),52,7)
    for k_ in range(6): dia(B,'hs1'+s,X+sd*98,384+k_*15,-36+k_*3,4 if k_%2 else 6.5,7,4)      # 冠のさがり
    flake(B,'hs1'+s,X+sd*50,412,14,13,(sd*.4,0,1)); dia(B,'hs1'+s,X+sd*50,432,16,6,13,5)
    B.cone('head',GO,[(X+sd*20,300,44),(X+sd*15,276,46),(X+sd*4,250,42)],4.4,.10,4,.3); B.cone('head',GO,[(X+sd*22,304,44),(X+sd*36,284,38),(X+sd*30,268,36)],3.8,.10,4,.3)
shard(B,'head',(X,284,44),(0,-1,-.06),(0,0,1),104,15,.8,.06,root=.5); flake(B,'head',X,297,58,30)
