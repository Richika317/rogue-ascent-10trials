import sys,os,time;sys.path.insert(0,'/home/claude/mirei');os.chdir('/home/claude');t0=time.time()
exec(open('mirei/karada.py').read());print('体',round(time.time()-t0,1))
for f in('kao','kami'):
    if os.path.exists(f'mirei/{f}.py'):exec(open(f'mirei/{f}.py').read());print(f,round(time.time()-t0,1))
# 手本のカメラは 4.6m はなれた 低い所(62章の しらべ)。近い所ほど 大きく・高く 写るので もどす
KZ=float(os.environ.get('KZ','.75'))
def modosu(P,hn=False):
    z=np.abs(P[:,2]);pony=ss(14,40,P[:,0])*ss(-22,-44,P[:,2])*ss(420,450,P[:,1]);nuno=float(hn)*ss(505,390,P[:,1]);f=1-KZ*z*(1-np.maximum(pony,nuno))/2300;Q=P.copy();Q[:,0]*=f;Q[:,1]=70+(P[:,1]-70)*f;return Q
for p in K.L:p['P']=modosu(np.asarray(p['P'],float).reshape(-1,3),p['name'].startswith('hane')).reshape(np.shape(p['P']))
if os.environ.get('AO','1')=='1':exec(open('mirei/kage.py').read());kage_bake(K);print('影',round(time.time()-t0,1))
save(K,sys.argv[1],'mirei/kao.png' if os.path.exists('mirei/kao.png') else None);print('秒',round(time.time()-t0,1))
