# 力の伝わり: 腰→胸→肩→腕→手→剣先 の 一番速い時刻(剣先から何コマ前か)
import sys,json,numpy as np
d=json.load(open(sys.argv[1]))
def av(R,k):
    M=np.array([r[k] for r in R]).reshape(-1,3,3).transpose(0,2,1);M/=np.linalg.norm(M,axis=1,keepdims=True);c=(np.einsum('tij,tij->t',M[1:],M[:-1])-1)/2;a=np.degrees(np.arccos(np.clip(c,-1,1)));return np.convolve(np.r_[a,a[-1]],[.25,.5,.25],'same')
for w,R in d.items():
    tip=np.array([r['tip'] for r in R]);v=np.linalg.norm(np.gradient(tip,1/60,axis=0),axis=1);A={k:av(R,k) for k in('hips','chest','up','armR','foreR','handR','armL','head')};h=np.array([r['p_hips'] for r in R]);lo=int(0)
    print('==',w)
    for i in range(3,len(v)-3):
        if v[i]==v[max(0,i-8):i+9].max() and v[i]>26:
            s=max(0,i-12);e=i+5;o=' '.join('%s%+d(%.0f)'%(n,np.argmax(A[k][s:e])+s-i,A[k][s:e].max()) for k,n in(('hips','腰'),('chest','腹'),('up','胸'),('armR','腕'),('foreR','ひじ'),('handR','手'),('armL','左腕'),('head','頭')))
            print(' %-8s %3dコマ ct%.3f 剣先%3.0f | %s | 腰の高さ %.2f→%.2f'%(R[i]['nm'][:8],i,R[i]['ct'],v[i],o,h[max(0,i-14),1],h[i:i+8,1].min()))
