# 女王を作って確認画像: iqb.sh → /tmp/q1.png /tmp/q2.png
cd /home/claude/boss; for k in 1 2; do IQ=$k timeout 280 python3 iq1.py > /tmp/iqb$k.log 2>&1 & done; wait; cd ..; bash iqz.sh 1 /tmp/q1.png; bash iqz.sh 2 /tmp/q2.png
