cd /home/claude; python3 elfin3.py /tmp/yy/v3.glb > /tmp/yy/e3.log 2>&1 || { tail -5 /tmp/yy/e3.log; exit 1; }; grep "太さ\|だめ\|帽子" /tmp/yy/e3.log | cut -c1-700; cp /tmp/yy/v3.glb game/models/_v3.glb
