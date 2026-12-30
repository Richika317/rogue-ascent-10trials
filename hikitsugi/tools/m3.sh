# 第3版を作って 測って 並べる: bash m3.sh "角度" 枠 幅
cd /home/claude; python3 elfin3.py /tmp/yy/v3.glb 2>&1 | tail -${T:-3} && cp /tmp/yy/v3.glb game/models/_v3.glb && OF=8,12,10 U=56,56 python3 hakari.py /tmp/yy/v3.glb /tmp/yy/k1.png | tail -${H:-1}; [ -n "$1" ] && bash em.sh _v3 "$1" "$2" /tmp/yy/a2.png ${3:-2300} | grep -v proxy; true
