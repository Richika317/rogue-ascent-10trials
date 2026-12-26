# 作って4面でくらべる: mk.sh スクリプト 参考図 S sole
cd /home/claude/boss && python3 $1.py 2>&1 | grep "Error\|error\|三角\|line\|剣" ; cd .. && python3 cmp4.py $2 $3 512 $4 "0,90,180,-90" ${5:-0,0,0,0} ${6:-0,0,0,0} 2>&1 | grep 重なり
