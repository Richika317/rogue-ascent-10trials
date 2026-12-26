# 大きく見る: one.sh モデル S cx sole 角度 中心x 中心y 幅 出力   (px)
python3 - "$@" <<'P'
import sys,subprocess
m,S,cx,sole,a,x,y,w,o=sys.argv[1:]; S,cx,sole,x,y,w=map(float,(S,cx,sole,x,y,w))
subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewz.html?m=b_{m}&a={a}&o={w/S}&y={(sole-y)/S}&x={(x-cx)/S}',o,'1100','1100'],capture_output=True)
P
