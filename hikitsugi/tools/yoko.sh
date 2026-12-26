cd /home/claude; python3 - <<'P'
from PIL import Image
C=Image.new('RGB',(1800,900),'white'); r=Image.open('refs/icequeen1.png').convert('RGB').crop((1024,0,2048,1536)); s=7/1.13; W,H=600,900
m=Image.open('/tmp/ko1.png').convert('RGB').crop((720,0,1440,675)).resize((1120,1050),3)
a=r.crop((int(394-20*1.13),int(313-60*1.13),int(394-20*1.13+W/s),int(313-60*1.13+H/s))).resize((W,H),3); cx=560-46*7; cy=(374-285)*7; b=m.crop((cx-140,cy-420,cx-140+W,cy-420+H)); C.paste(a,(0,0)); C.paste(b,(600,0)); C.paste(Image.blend(a,b,.5),(1200,0)); C.save('/tmp/yoko.png')
P
