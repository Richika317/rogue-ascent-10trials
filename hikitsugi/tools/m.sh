# ミレイを 作って 並べて見る: bash m.sh "見る所" 倍  (T=出力)
cd /home/claude; python3 mirei/tsukuru.py game/models/_m.glb > /tmp/yy/o.txt 2>&1; tail -${H:-2} /tmp/yy/o.txt; python3 mirei/miru.py ${T:-/tmp/yy/a.png} "$1" $2 ${3:-_m} $4 2>&1 | head -3 | cut -c1-300
