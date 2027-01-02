import sys,os,time;sys.path.insert(0,'/home/claude/mirei');os.chdir('/home/claude');t0=time.time()
exec(open('mirei/karada.py').read());print('体',round(time.time()-t0,1))
for f in('kao','kami'):
    if os.path.exists(f'mirei/{f}.py'):exec(open(f'mirei/{f}.py').read());print(f,round(time.time()-t0,1))
if os.environ.get('AO','1')=='1':exec(open('mirei/kage.py').read());kage_bake(K);print('影',round(time.time()-t0,1))
save(K,sys.argv[1],'mirei/kao.png' if os.path.exists('mirei/kao.png') else None);print('秒',round(time.time()-t0,1))
