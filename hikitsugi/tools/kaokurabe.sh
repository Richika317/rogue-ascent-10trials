cd /home/claude; export M=${1:-_h}; for v in "0,45 1" "90,180 2" "270,315 3"; do set -- $v; python3 tonari.py astral /tmp/h$2.png $1 -.135,.79,.135,1.02 >/dev/null; done
python3 -c "
from PIL import Image
I=[Image.open(f'/tmp/h{i}.png').convert('RGB') for i in(1,2,3)];w=2100;H=[im.resize((w,int(im.height*w/im.width))) for im in I];W=Image.new('RGB',(w,sum(h.height for h in H)));y=0
for h in H:W.paste(h,(0,y));y+=h.height
W.save('/tmp/hh.png')"
