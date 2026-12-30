# 第3版を ゲームに入れる(本物 + 仲間用の軽い版 + 表情の絵)
cd /home/claude; cp /tmp/yy/v3.glb game/models/elfin.glb; for k in battle hurt shout blink; do cp /tmp/yy/tx_$k.png game/models/elfin_$k.png; done; D=/tmp/mk; [ -d $D ] || D=/home/claude/lod; cd $D && node karuku.mjs /home/claude/game/models/elfin.glb /home/claude/game/models/elfin_lite.glb .0014 .004 2>&1 | tail -1
