cd /home/claude; bash boss/anb.sh $1 && python3 boss/anz.py $1 /tmp/z$1.png | head -1; python3 -c "
from PIL import Image
y={1:40,2:20,3:130}[$1]
a=Image.open('/tmp/anz_full.png'); o=Image.new('RGB',(1800,900)); o.paste(a.crop((262,y,762,y+500)).resize((900,900)),(0,0)); o.paste(a.crop((262,1536+y,762,2036+y)).resize((900,900)),(900,0)); o.save('/tmp/z$1f.png')"
