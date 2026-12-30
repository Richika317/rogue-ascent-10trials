cd /home/claude
r(){ D=$4 W=960 H=540 N=$3 python3 jissen.py /tmp/zd_$1_$2.pkl 8123 $5 $2 >/dev/null 2>&1; }
r a re 125 5 2 & r a sa 105 6 9 & r a ct 70 6 2 & wait
mkdir -p /tmp/gm && rm -rf /tmp/gm/* && cp -r game/* /tmp/gm/
for f in hikari main special; do cp /tmp/keep/${f}_mae_zan.js /tmp/gm/js/$f.js; done
(cd /tmp/gm && python3 -m http.server 8124 >/dev/null 2>&1 & echo $! > /tmp/gm.pid); sleep 1.5
q(){ D=$4 W=960 H=540 N=$3 python3 jissen.py /tmp/zd_$1_$2.pkl 8124 $5 $2 >/dev/null 2>&1; }
q b re 125 5 2 & q b sa 105 6 9 & q b ct 70 6 2 & wait
pkill -f "http.server 8124"
for t in uitest kuchu kao; do timeout 190 python3 $t.py 8123 > /tmp/t_$t.txt 2>&1; echo "$t ○ $(grep -c '○' /tmp/t_$t.txt) / 失敗 $(grep '×' /tmp/t_$t.txt | grep -vc '^ *○') / エラー $(grep -c 'ERR\|Error' /tmp/t_$t.txt)"; done
ls -la /tmp/zd_*
