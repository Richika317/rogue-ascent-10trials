# 長い毛が ケープ・むねに もぐらないように, 高さごとに 前へ出す
_V,_F=[],[];_o=0
for t in n.T:
    if t['mat'] in('hairw','face','line') or t['mn']=='Hair_Back':continue
    P=t['a']['POSITION'].astype(float);I=t['I'][t['keep'][t['I']].all(1)];c=P[I].mean(1);I=I[(np.abs(c[:,0])<.16)&(c[:,1]>.95)&(c[:,1]<1.28)&(c[:,2]>-.02)];_V.append(P);_F.append(I+_o);_o+=len(P)
_tr=BVHTree.FromPolygons(np.concatenate(_V).tolist(),np.concatenate(_F).tolist(),all_triangles=True)
from scipy.ndimage import maximum_filter1d
for o,m_,C_,B_ in NG:
    P=T_['a']['POSITION'];ix=o+np.arange(m_*C_).reshape(m_,C_);ib=o+m_*C_+np.arange(m_*B_).reshape(m_,B_);dz=np.zeros(m_)
    for i in range(m_):
        for j in range(1,C_-1,2):
            x,y,z=P[ix[i,j]].astype(float)
            if y<1.245:
                h=_tr.ray_cast(Vector((x,y,.5)),Vector((0,0,-1)))
                if h[0] is not None:dz[i]=max(dz[i],h[0].z+.0080-z)
    d=gf1(maximum_filter1d(dz,15),4);print('長い毛を 前へ(mm)',(d.max()*1000).round(1));P[ix,2]+=d[:,None].astype('f4');P[ib,2]+=d[:,None].astype('f4')
