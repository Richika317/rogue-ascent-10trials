# 目の色: 手本の青(上=こい青, 下=明るい水色)に。顔の絵 4まい + glb の中の絵
import io;from PIL import Image
def ao(im):
    a=np.asarray(im.convert('RGB')).astype(float)/255;mx=a.max(2);mn=a.min(2);c=mx-mn;r,g,b=a[...,0],a[...,1],a[...,2];h=np.zeros_like(mx);m=c>1e-6
    h=np.where(m&(mx==r),((g-b)/np.maximum(c,1e-6))%6,h);h=np.where(m&(mx==g)&(mx!=r),(b-r)/np.maximum(c,1e-6)+2,h);h=np.where(m&(mx==b)&(mx!=r)&(mx!=g),(r-g)/np.maximum(c,1e-6)+4,h);h*=60;s=np.where(mx>0,c/np.maximum(mx,1e-6),0)
    cool=(b>r+.03)&(h>150)&(h<300);teal=cool&(h<222);h2=np.where(teal,np.interp(h,[150,175,190,205,222],[196,199,204,212,220]),np.where(cool,222,h));s2=np.where(teal,np.clip(s*1.12,0,.92),np.where(cool,np.clip(s*1.8+.22,0,.68),s));v2=np.where(cool&~teal,mx*.86,np.where(teal,np.clip(mx*1.02,0,1),mx))
    hh=h2/60;i=np.floor(hh).astype(int)%6;f=hh-np.floor(hh);p=v2*(1-s2);q=v2*(1-s2*f);t=v2*(1-s2*(1-f));R=np.choose(i,[v2,q,p,p,t,v2]);G=np.choose(i,[t,v2,v2,q,p,p]);B_=np.choose(i,[p,p,t,v2,v2,q]);o=np.stack([R,G,B_],-1);o=np.where(cool[...,None],o,a);return Image.fromarray((o*255+.5).astype('u1'))
j_=n.g.j;n.imo={}
for i_ in j_['images']:
    b_=j_['bufferViews'][i_['bufferView']];d_=bytes(n.g.bin)[b_.get('byteOffset',0):b_.get('byteOffset',0)+b_['byteLength']];im=Image.open(io.BytesIO(d_))
    if im.size==(1536,1248):f_=io.BytesIO();ao(im).save(f_,'PNG',optimize=True);n.imo[i_['bufferView']]=f_.getvalue()
for k in('battle','hurt','shout','blink'):
    s_=f'kao_mae/elfin_{k}.png'
    if not os.path.exists(s_):Image.open(f'game/models/elfin_{k}.png').save(s_)
    ao(Image.open(s_)).save(f'game/models/elfin_{k}.png',optimize=True)
