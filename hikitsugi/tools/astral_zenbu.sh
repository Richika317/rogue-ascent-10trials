# アストラルを元から作り直す: マント → くぼみの影 → 顔と髪の絵
cd /home/claude; python3 cape_astral2.py kao_mae/astral.glb /tmp/c1.glb && python3 kage_yaku.py /tmp/c1.glb kao_mae/astral_ao.glb >/tmp/ao.txt && python3 kao_kaku.py && ls -la game/models/astral.glb
