import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
src=open('fxv.py').read().split("    T=[")[0]
src=src.replace("with P() as p:","p=P().start()\nif 1:")
exec(src)
C=Image.new('RGB',(720*4,405*2))
for r,c in enumerate(["Object.getPrototypeOf(A.fx).slash(new V3(0,1.4,0),0,{r:3.4,c:'#ffb347',ang:3.2,w:.5,life:.4,tilt:.3})","Object.getPrototypeOf(A.fx).slash(new V3(0,1.4,0),0,{r:3.4,c:'#5ab0ff',life:.4,ang:3,n:[.3,1,.2]})"]):
    for j in range(4):
        g.evaluate('c=>{const A=__t.b.A;eval(c)}',c); g.evaluate('n=>{S(n);__t.cam(1);__t.draw()}',2+j*5); C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(j*720,r*405)); g.evaluate('S(60)')
C.save('/tmp/sl.png'); b.close(); p.stop()
