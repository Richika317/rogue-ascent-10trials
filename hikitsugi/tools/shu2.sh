cd /home/claude; bash shu.sh || exit 1; grep 手ぶくろ /tmp/fu.txt; python3 - <<'P'
from PIL import Image
I=[Image.open(f'/tmp/w{i}.png').convert('RGB') for i in(1,5,6)]
for k in(1,2):I[k]=I[k].crop((0,0,I[k].width//2,I[k].height))
W=Image.new('RGB',(2400,sum(int(i.height*2400/i.width) for i in I)));y=0
for i in I:t=i.resize((2400,int(i.height*2400/i.width)),Image.LANCZOS);W.paste(t,(0,y));y+=t.height
W.save('/tmp/wx.png')
P
