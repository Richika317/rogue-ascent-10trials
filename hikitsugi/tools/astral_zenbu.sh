# アストラルを元から作り直す: 服(fuku) → くぼみの影 → 顔と髪の絵 → 仲間用の軽い版
cd /home/claude; python3 fuku_astral.py kao_mae/astral.glb /tmp/c1.glb >/tmp/fu.txt 2>&1 || { tail -5 /tmp/fu.txt; exit 1; }
python3 kage_yaku.py /tmp/c1.glb kao_mae/astral_ao.glb >/tmp/ao.txt && python3 kao_kaku.py && (cd /tmp/mk && node karuku.mjs /home/claude/game/models/astral.glb /home/claude/game/models/astral_lite.glb ${1:-.0014} .004 | tail -1); ls -la game/models/astral.glb game/models/astral_lite.glb | awk '{print $5,$9}'
