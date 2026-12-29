# 髪を直した時の 早い確認: 作る→6方向 (/tmp/hh.png)
cd /home/claude; python3 fuku_astral.py kao_mae/astral.glb /tmp/c1.glb >/tmp/fu.txt 2>&1 || { tail -5 /tmp/fu.txt; rm -f /tmp/hh.png; exit 1; }; tail -1 /tmp/fu.txt; cp /tmp/c1.glb game/models/_h.glb; bash kaokurabe.sh _h >/dev/null 2>&1; rm -f game/models/_h.glb
