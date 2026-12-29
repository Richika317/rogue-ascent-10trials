cd /home/claude; python3 fuku_astral.py kao_mae/astral.glb /tmp/f1.glb >/tmp/fu.txt 2>&1 || { tail -4 /tmp/fu.txt; rm -f /tmp/z*.png; exit 1; }
tail -1 /tmp/fu.txt; cp /tmp/f1.glb game/models/_t.glb; export M=_t; T="python3 tonari.py astral"
$T /tmp/z1.png 0,-45 -.17,.56,.17,.84 >/dev/null; $T /tmp/z2.png 0,50 -.20,.26,.20,.64 >/dev/null; $T /tmp/z3.png 0,90,180 -.36,-.02,.36,1.0 >/dev/null; $T /tmp/z4.png 0,90 -.12,-.02,.12,.30 >/dev/null; $T /tmp/z5.png -10,80 -.02,.68,.16,.86 >/dev/null
