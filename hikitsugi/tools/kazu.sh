# 数え上げの要点だけ: kazu.sh モデル 動きの名前  → 足の浮き 3cm 以上と, 床下 6cm 以上の技だけ出す
python3 /home/claude/shot.py "http://localhost:8123/viewk.html?m=$1&s=$2" /tmp/k.png 600 400 | python3 -c "
import sys,re
n=0
for l in sys.stdin:
    a=re.search(r'^(\S+)\s+床下\s+(-?\d+)cm (\S+).*足の浮き (\d+)cm',l)
    if a:
        n+=1
        if int(a[4])>2 or int(a[2])<-6: print(a[1],'床下',a[2],a[3],'浮き',a[4])
print('$2 技',n)"
