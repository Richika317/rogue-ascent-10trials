# 第3版を ゲームに入れる(見た目を変えずに軽くした本物 + 仲間用の軽い版 + 表情の絵)
cd /home/claude; for k in battle hurt shout blink; do cp /tmp/yy/tx_$k.png game/models/elfin_$k.png; done; D=/tmp/mk; [ -d $D ] || D=/home/claude/lod; cd $D; node karuku.mjs /tmp/yy/v3.glb /home/claude/game/models/elfin.glb .00008 .0006 2>&1 | tail -1; node karuku.mjs /tmp/yy/v3.glb /home/claude/game/models/elfin_lite.glb .0014 .004 2>&1 | tail -1
