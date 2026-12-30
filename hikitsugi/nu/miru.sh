# 作って見る: bash nu/miru.sh 形態 枠 [view] [倍] [clay]  (P=部品だけ)
cd /home/claude/nu && python3 nu$1.py > /tmp/yy/nu/log$1.txt 2>&1; grep -i "error\|line [0-9]\|SKIN" /tmp/yy/nu/log$1.txt | tail -6; cd /home/claude; python3 nu/kura.py $1 $2 /tmp/yy/nu/k.png ${3:-0123} ${4:-.6} $5 2>&1 | grep -v agent
