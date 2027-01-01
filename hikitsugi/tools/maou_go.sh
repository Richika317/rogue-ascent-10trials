# 魔王 第2形態を作って 見る: bash maou_go.sh 出力 "角度,高さ,広さ;.."
cd /home/claude/boss && python3 hd2.py 2>&1 | grep -i "金 \|error" ; python3 mk2.py 2>&1 | tail -1; cd ..; python3 mkz.py b_maou2 $1 "$2"
