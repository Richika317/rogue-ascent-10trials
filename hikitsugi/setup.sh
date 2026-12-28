#!/bin/bash
# 作業場所を /home/claude に作る（道具のパスが固定なので場所は変えない）: bash hikitsugi/setup.sh
set -e; R=$(cd "$(dirname "$0")/.." && pwd); W=${1:-/home/claude}; mkdir -p $W/{game/out,boss,refs,film}; cd $W
cp -r $R/{index.html,js,lib,models,audio,img} game/; [ -d $R/vendor ] && cp -r $R/vendor game/
cp $R/hikitsugi/view/*.html game/; cp game/models/golem.glb game/out/b_golem.glb; cp game/models/orc.glb game/out/b_orc.glb; cp game/models/firedragon.glb game/out/b_dragon.glb
cp -r $R/hikitsugi/boss/. boss/; cp -r $R/hikitsugi/tools/. .; mkdir -p douga /tmp/w; cp -r $R/hikitsugi/douga/. douga/; cp $R/hikitsugi/tests/*.py /tmp/
mkdir -p sotai && cp -r boss/sotai/. sotai/ && (cd sotai && gcc -O3 -march=native -ffast-math -shared -fPIC ras.c -o ras.so); pip install --break-system-packages -q shapely 2>/dev/null
(cd lod && npm install --no-audit --no-fund >/dev/null 2>&1) || echo 'lod の npm install に失敗'
python3 - "$R" <<'P'
import sys,glob,os
from PIL import Image
for f in glob.glob(sys.argv[1]+'/hikitsugi/refs/*.webp'):
    o='refs/'+os.path.basename(f)[:-5]+'.png'
    if not os.path.exists(o): Image.open(f).save(o)
[__import__('shutil').copy('refs/maou_dark.png','refs/maou1.png')]
a,b=[Image.open(f'refs/maou_white_{n}.png').convert('RGB') for n in ('open','close')]; b.paste(a.crop((0,0,1024,1536)),(0,0)); b.save('refs/maou2.png')
print('参考図',len(glob.glob('refs/*.png')))
P
echo OK
