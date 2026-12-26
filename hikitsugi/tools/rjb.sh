# 雷獣を作る: rjb.sh 1|2
cd /home/claude/boss; RJ=$1 timeout 400 python3 rj1.py 2>&1 | grep -i "error\|line\|三角\|SKIN\|まで"; cd ..
S=$([ $1 = 2 ] && echo 172 || echo 192); python3 shot.py "http://localhost:8123/viewg.html?m=b_raiju$1&a=0,90,180,-90&o=$(python3 -c "print(1024/$S)")&y=$(python3 -c "print((1000-512)/$S)")" /tmp/rm$1.png 2400 400 >/dev/null 2>&1; python3 shot.py "http://localhost:8123/viewg.html?m=b_raiju$1&a=30,150&d=13&h=3.6&y=2.5&f=30" /tmp/rq$1.png 2000 900 >/dev/null 2>&1; bash boss/zoom.sh b_raiju$1 "0,-55" 2.3 3.5 /tmp/rz$1.png 2000 900
python3 -c "
from PIL import Image
a=Image.open('/home/claude/refs/raiju$1.png').convert('RGB').resize((2400,400));c=Image.new('RGB',(2400,2360));c.paste(a,(0,0));c.paste(Image.open('/tmp/rm$1.png').convert('RGB'),(0,400));c.paste(Image.open('/tmp/rq$1.png').convert('RGB').resize((1400,630)),(0,800));c.paste(Image.open('/tmp/rz$1.png').convert('RGB'),(0,1440));c.save('/tmp/r$1_all.png')"
