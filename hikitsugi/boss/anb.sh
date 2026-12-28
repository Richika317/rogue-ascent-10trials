cd /home/claude/boss; AN=$1 STEP=${ST:-3} timeout 580 python3 an1.py > /tmp/anb$1.log 2>&1; grep -i "error\|line [0-9]\|部品\|SKIN" /tmp/anb$1.log | tail -5
