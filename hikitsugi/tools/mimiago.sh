cd /home/claude; timeout 250 python3 soroe.py /tmp/mR.png 255,270,285,300,315 "10,1320,80,1420;-10,1320,60,1420;-35,1320,35,1420;-60,1320,10,1420;-85,1320,-15,1420"; timeout 250 python3 soroe.py /tmp/mL.png 30,45,60,75,90 "40,1320,110,1420;15,1320,85,1420;-5,1320,65,1420;-30,1320,40,1420;-55,1320,15,1420"; N=3 K=620 timeout 280 python3 soroe.py /tmp/ag.png 0,30,330,45,315,270 "-75,1280,75,1365;-95,1280,55,1365;-55,1280,95,1365;-105,1280,45,1365;-45,1280,105,1365;-20,1280,130,1365"
python3 -c "
from PIL import Image
a,b=Image.open('/tmp/mR.png'),Image.open('/tmp/mL.png');o=Image.new('RGB',(a.width,a.height*2));o.paste(a,(0,0));o.paste(b,(0,a.height));o.resize((a.width*3//4,a.height*3//2)).save('/tmp/mm.png')"
