# 部分を大きく: zoom.sh モデル "角度,角度" 高さo 中心y 出力 横 縦
cd /home/claude; python3 shot.py "http://localhost:8123/viewg.html?m=$1&a=$2&o=$3&y=$4" $5 $6 $7 >/dev/null 2>&1
