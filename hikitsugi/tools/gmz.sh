cd /home/claude; python3 _gm2.py /tmp/yy/gm2.png elfin; python3 -c "
from PIL import Image
im=Image.open('/tmp/yy/gm2.png');S=1100;O=Image.new('RGB',(2400,1200))
for k,(i,x,y) in enumerate([(0,250,100),(1,250,100),(2,250,250),(4,250,100),(8,200,100),(9,250,250),(3,250,300),(5,150,200)]):O.paste(im.crop((i%5*S+x,i//5*S+y,i%5*S+x+600,i//5*S+y+600)),(k%4*600,k//4*600))
O.save('/tmp/yy/q.png')"
