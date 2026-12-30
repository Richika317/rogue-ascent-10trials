# 作り直して 6方向の 手本/今回 を1枚に: bash mite.sh 出力 [角度6こ]
cd /home/claude; timeout 580 bash astral_zenbu.sh .0010 2>&1 | tail -4; grep -n Error /tmp/fu.txt
