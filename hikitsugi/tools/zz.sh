bash boss/zoom.sh $1 "$2" $3 $4 /tmp/z1.png 2100 900;  python3 -c "
from PIL import Image
a=Image.open('/tmp/z1.png').convert('RGB');b=Image.open('/tmp/cmp_$5.png').crop((0,720,1920,1440))
c=Image.new('RGB',(2100,900+788));c.paste(a,(0,0));c.paste(b.resize((2100,788)),(0,900));c.save('/tmp/z.png')"
