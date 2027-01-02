import sys,os,time;sys.path.insert(0,'/home/claude/zev');os.chdir('/home/claude');t0=time.time()
for f in('karada','mant','kao','kami'):
    if os.path.exists(f'zev/{f}.py') and f not in os.environ.get('NO','').split(','):exec(open(f'zev/{f}.py').read());print(f,round(time.time()-t0,1))
if os.environ.get('AO','1')=='1':exec(open('mirei/kage.py').read());kage_bake(K);print('影',round(time.time()-t0,1))
if os.environ.get('TO','1')=='1':exec(open('zev/toushin.py').read());hd_=toushin(K);print('頭の高さ hy',round((940-226+hd_)*S,4),'目',round((940-225.7+hd_)*S,4))
save(K,sys.argv[1],'zev/kao.png' if os.path.exists('zev/kao.png') else None);print('秒',round(time.time()-t0,1))
if os.environ.get('DOKO'):
    c=np.array([float(x) for x in os.environ['DOKO'].split(',')])
    for p in K.L:
        d=np.linalg.norm((p['P']-c[:3])*np.array([1,1,.15]),axis=1)
        m=d<c[3]
        if m.any():q=p['P'][m];print('ここ',p['mat'],p['name'],int(m.sum()),q.min(0).round(1),q.max(0).round(1))
