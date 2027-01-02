# 作業中の物を hikitsugi の枝へ保存する(main には入れない): bash hozon.sh "説明"
set -e; R=/home/claude/rogue-ascent-10trials; cd /home/claude
cp game/js/*.js $R/js/; cp game/index.html $R/; cp $(ls game/models/*.glb | grep -v '/_') $R/models/; cp game/models/*.png $R/models/; cp game/models/*.webp $R/models/; cp game/view*.html $R/hikitsugi/view/; cp -r boss/*.py boss/*.sh boss/iq2 boss/an boss/rj boss/sotai $R/hikitsugi/boss/; cp *.py *.sh *.mjs *.json $R/hikitsugi/tools/
mkdir -p $R/hikitsugi/nu; cp nu/*.py nu/*.sh $R/hikitsugi/nu/; mkdir -p $R/hikitsugi/mirei; cp mirei/*.py mirei/kao*.png $R/hikitsugi/mirei/; mkdir -p $R/hikitsugi/zev; cp zev/*.py zev/kao*.png z.sh $R/hikitsugi/zev/; cp -r game/img game/audio $R/; mkdir -p $R/hikitsugi/tools/lod $R/hikitsugi/douga; cp lod/*.mjs lod/package*.json $R/hikitsugi/tools/lod/; cp -r douga/. $R/hikitsugi/douga/
cd $R; [ "$(git branch --show-current)" = hikitsugi ]; git add -A; git commit -qm "$1"; git push -q origin hikitsugi; git log --oneline -1
