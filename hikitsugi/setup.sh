#!/bin/bash
# 作業場所を /home/claude に作る（道具のパスが固定なので場所は変えない）: bash hikitsugi/setup.sh
set -e; R=$(cd "$(dirname "$0")/.." && pwd); W=${1:-/home/claude}; mkdir -p $W/{game/out,boss,refs,film}; cd $W
cp -r $R/{index.html,js,lib,models,audio,img} game/; [ -d $R/vendor ] && cp -r $R/vendor game/
cp $R/hikitsugi/view/*.html game/; cp game/models/golem.glb game/out/b_golem.glb; cp game/models/orc.glb game/out/b_orc.glb; cp game/models/firedragon.glb game/out/b_dragon.glb
cp $R/hikitsugi/boss/*.py boss/; cp $R/hikitsugi/tools/* .
python3 - "$R" <<'P'
import sys,glob,os
from PIL import Image
for f in glob.glob(sys.argv[1]+'/hikitsugi/refs/*.webp'):
    o='refs/'+os.path.basename(f)[:-5]+'.png'
    if not os.path.exists(o): Image.open(f).save(o)
print('参考図',len(glob.glob('refs/*.png')))
P
echo OK
