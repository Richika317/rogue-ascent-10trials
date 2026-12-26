cd /home/claude; n=$1; bash boss/zoom.sh b_$n "0" 1.5 4.75 /tmp/y1.png 900 900; bash boss/zoom.sh b_$n "0,-60" 3.4 3.6 /tmp/y2.png 1600 1000; python3 -c "
from PIL import Image
a=Image.open('/tmp/cmp_$n.png').convert('RGB').crop((0,720,1920,1440));b=Image.open('/tmp/y1.png').convert('RGB');c=Image.open('/tmp/y2.png').convert('RGB').resize((1440,900));o=Image.new('RGB',(2340,1778));o.paste(b,(0,0));o.paste(c,(900,0));o.paste(a.resize((2340,878)),(0,900));o.save('/tmp/y.png')"
