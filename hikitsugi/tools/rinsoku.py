# rinkaku.py が撮った /tmp/_r0〜3.png と絵で、段ごとの はしの ずれ を出す: python3 rinsoku.py
import numpy as np
from PIL import Image
from scipy import ndimage as ND
R=Image.open('/home/claude/refs/maou2.png').convert('RGB'); DX=[0,-27,0,27]
def mask(im,t=22):
    a=np.abs(np.asarray(im).astype(int)-np.asarray(im)[4,4].astype(int)).max(2)>t; a=ND.binary_closing(a,iterations=3); return ND.binary_fill_holes(a)
o={}
for f in range(4):
    r=mask(R.crop((f*1024,0,f*1024+1024,1536))); M=Image.open(f'/tmp/_r{f}.png').convert('RGB'); s=Image.new('RGB',(1024,1536),M.getpixel((4,4))); s.paste(M,(DX[f],0)); m=mask(s)
    if f==3: r=r[:,::-1]; m=m[:,::-1]
    o[f]=(r,m)
print(' y  | 正面 左 右 | 後ろ 左 右 | 横1 前 後ろ | 横2 前 後ろ   (モデル−絵。正面後ろ: 左−/右+ が外へ出すぎ。横: 前−が前へ, 後ろ+が後ろへ出すぎ)')
for y in range(240,1500,60):
    L=[]
    for f in (0,2,1,3):
        r,m=o[f]; a=np.where(r[y-8:y+8].any(0))[0]; b=np.where(m[y-8:y+8].any(0))[0]; L.append(f'{b[0]-a[0]:+4d} {b[-1]-a[-1]:+4d}' if len(a) and len(b) else '   -    -')
    print(f'{y:5d}| '+' | '.join(L))
