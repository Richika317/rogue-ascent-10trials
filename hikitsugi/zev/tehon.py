# ゼヴの手本の絵: u(=2mm, 足の底=940, まん中=360) の場所で 切り出す
from PIL import Image
K={'mid':(.6557,360,1256),'low':(.6650,360,1262),'high':(.86,360,905),'art':(.80,0,998)}      # (1画素=何u, まん中のpx, 足の底のpy)
def tehon(v,f,x0,y0,x1,y1,wh):
    k,cx,by=K[v];im=Image.open('/home/claude/gensaku/images/chars/zev_st.png') if v=='art' else Image.open(f'/home/claude/refs/zev/{v}/{int(f)+1:04d}.png')
    if im.mode!='RGB':a=Image.new('RGBA',im.size,'white');a.alpha_composite(im.convert('RGBA'));im=a.convert('RGB')
    X=lambda x:(x-360)/k+cx;Y=lambda y:by-(940-y)/k
    return im.transform(wh,Image.EXTENT,(X(x0),Y(y0),X(x1),Y(y1)),Image.BICUBIC)
