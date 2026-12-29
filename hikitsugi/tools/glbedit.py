# GLB の頂点を 直接 読み書きする小さな道具(形だけ動かす。骨・重み・色・UV は そのまま)
import json,struct,numpy as np
class G:
    def __init__(s,p):
        b=open(p,'rb').read(); l=struct.unpack('<I',b[12:16])[0]; s.j=json.loads(b[20:20+l]); o=20+l; bl=struct.unpack('<I',b[o:o+4])[0]; s.bin=bytearray(b[o+8:o+8+bl]); s.names=[s.j['nodes'][i]['name'] for i in s.j['skins'][0]['joints']]
    def arr(s,ai):
        a=s.j['accessors'][ai]; v=s.j['bufferViews'][a['bufferView']]; n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]; dt={5126:'<f4',5123:'<u2',5121:'u1',5125:'<u4',5120:'i1',5122:'<i2'}[a['componentType']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or np.dtype(dt).itemsize*n
        return np.ndarray((a['count'],n),dt,s.bin,o,(st,np.dtype(dt).itemsize)),a
    def prims(s):
        for mi,m in enumerate(s.j['meshes']):
            for p in m['primitives']: yield m['name'],s.j['materials'][p['material']]['name'],p
    def get(s,p):
        P,_=s.arr(p['attributes']['POSITION']); J,_=s.arr(p['attributes']['JOINTS_0']); W,a=s.arr(p['attributes']['WEIGHTS_0']); W=W.astype(float); W=W/np.maximum(W.sum(1,keepdims=True),1e-9); return P,J,W
    def wof(s,p,rx):     # 名前が rx に合う骨の重みの合計
        import re; P,J,W=s.get(p); m=np.array([bool(re.search(rx,n)) for n in s.names]); return (W*m[J]).sum(1)
    def fix(s,p):
        P,a=s.arr(p['attributes']['POSITION']); a['min']=[float(x) for x in P.min(0)]; a['max']=[float(x) for x in P.max(0)]
    def save(s,p):
        js=json.dumps(s.j,separators=(',',':'),ensure_ascii=False).encode(); js+=b' '*((4-len(js)%4)%4); bn=bytes(s.bin)+b'\0'*((4-len(s.bin)%4)%4)
        open(p,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(bn))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(bn),b'BIN\0')+bn)
    def add(s,arr,type_,ctype,norm=False,target=None):      # 新しい配列を 後ろに足して accessor の番号を返す
        while len(s.bin)%4: s.bin.append(0)
        dt={5126:'<f4',5123:'<u2',5121:'u1',5125:'<u4',5120:'i1',5122:'<i2'}[ctype]; a=np.ascontiguousarray(arr,dtype=dt); o=len(s.bin); s.bin+=a.tobytes(); bv={'buffer':0,'byteOffset':o,'byteLength':a.nbytes}
        if target: bv['target']=target
        if a.ndim==2 and (a.shape[1]*a.itemsize)%4 and target==34962: bv['byteStride']=a.shape[1]*a.itemsize
        s.j['bufferViews'].append(bv); ac={'bufferView':len(s.j['bufferViews'])-1,'componentType':ctype,'count':len(a),'type':type_}
        if norm: ac['normalized']=True
        if type_=='VEC3' and ctype==5126: ac['min']=[float(x) for x in a.min(0)]; ac['max']=[float(x) for x in a.max(0)]
        s.j['accessors'].append(ac); s.j['buffers'][0]['byteLength']=len(s.bin); return len(s.j['accessors'])-1
    def save(s,p):
        while len(s.bin)%4: s.bin.append(0)
        s.j['buffers'][0]['byteLength']=len(s.bin); js=json.dumps(s.j,separators=(',',':'),ensure_ascii=False).encode(); js+=b' '*((4-len(js)%4)%4); bn=bytes(s.bin)
        open(p,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(bn))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(bn),b'BIN\0')+bn)
