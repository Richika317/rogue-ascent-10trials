cd /home/claude; timeout 200 python3 rin.py /tmp/ri.png | tail -1; N=3 K=620 timeout 280 python3 soroe.py /tmp/ag.png 0,30,330,45,315,270 "-75,1280,75,1365;-95,1280,55,1365;-55,1280,95,1365;-105,1280,45,1365;-45,1280,105,1365;-20,1280,130,1365"; python3 -c "
from PIL import Image
a,b=Image.open('/tmp/ri.png'),Image.open('/tmp/ag.png');a=a.resize((1880,int(a.height*1880/a.width)));b=b.resize((1880,int(b.height*1880/b.width)));o=Image.new('RGB',(1880,a.height+b.height));o.paste(a,(0,0));o.paste(b,(0,a.height));o.save('/tmp/q.png')"
