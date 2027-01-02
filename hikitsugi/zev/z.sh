# ゼヴを 作って 並べて見る: bash z.sh "見る所" 倍
cd /home/claude; rm -f ${T:-/tmp/yy/a.png}; python3 zev/tsukuru.py game/models/_z.glb > /tmp/yy/oz.txt 2>&1 || { tail -6 /tmp/yy/oz.txt | cut -c1-400; exit 1; }; tail -1 /tmp/yy/oz.txt; python3 zev/miru.py ${T:-/tmp/yy/a.png} "$1" $2 _z l=.9 2>&1 | tail -1 | cut -c1-300
