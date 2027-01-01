# 参考の動き(Quaternius CC0)を 読むだけ: python3 -I ual_yomu.py ファイル → 動きの名前・長さ
import sys,json,struct,os
def yomu(f):
    b=open(f,'rb').read()
    if b[:4]==b'glTF': n=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+n]),b[28+n:]
    j=json.loads(b); return j,open(os.path.join(os.path.dirname(f),j['buffers'][0]['uri']),'rb').read()
if __name__=='__main__':
    for f in sys.argv[1:]:
        j,_=yomu(f); print('==',f,len(j.get('animations',[])),'骨',len(j.get('skins',[{}])[0].get('joints',[])) if j.get('skins') else 0)
        for a in j.get('animations',[]): print(a['name'],'%.2f'%max(j['accessors'][s['input']]['max'][0] for s in a['samplers']),end=' | ')
        print()
