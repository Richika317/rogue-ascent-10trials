# エルフィンを作って ゲームに入れる(本物 + 仲間用の軽い版)
cd /home/claude;python3 elfin_tsukuru.py kao_mae/elfin.glb /tmp/yy/n.glb && cp /tmp/yy/n.glb game/models/elfin.glb && cd /tmp/mk && node karuku.mjs /home/claude/game/models/elfin.glb /home/claude/game/models/elfin_lite.glb .0014 .004 2>&1 | tail -1
