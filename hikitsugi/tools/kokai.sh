# 公開版(pub = main の作業場所)を game から作る。push はしない: bash kokai.sh
# 雷獣は 12/27 15:10 OK。
set -e; cd /home/claude/pub; git fetch -q origin main; git show origin/main:js/bosses.js > /tmp/main_bosses.js
cp ../game/js/*.js js/; cp ../game/index.html .
cp ../game/models/{skelking,skelking2,dknight,dknight2,icequeen1,icequeen2,raiju1,raiju2,angel1,angel2,angel3,maou1,maou2,nushi1,nushi2,nushi3,astral,astral_lite,elfin,elfin_lite}.glb models/
mkdir -p lib/pp lib/shaders; cp ../game/lib/pp/*.js lib/pp/; cp ../game/lib/shaders/*.js lib/shaders/
mkdir -p audio img; cp ../game/audio/*.mp3 ../game/audio/manifest.json audio/; cp ../game/img/sk_*.webp ../game/img/fc_*.webp ../game/img/fc2_*.webp ../game/img/fcj_*.webp ../game/img/st_*.webp ../game/img/fu_*.webp ../game/img/fn_*.webp img/
cp ../game/models/astral_{battle,blink,shout,hurt}.png models/; cp ../game/models/astral_{battle,blink,shout,hurt}.png models/; cp ../game/img/icon-*.png img/; cp ../game/app.webmanifest .
cp ../game/models/astral_{battle,blink,shout,hurt}.png models/
# エルフィンは 本人のOKが出るまで 公開版(12/29)の見た目のまま: モデル・顔は 控えから, 塗りは cel_e.js
E=../rogue-ascent-10trials/hikitsugi/koukaiban_elfin; cp $E/elfin.glb $E/elfin_lite.glb $E/elfin_*.png $E/elfin_staff.glb models/
sed -i "s/elfin:{n:'エルフィン',model:'elfin',cel:1,/elfin:{n:'エルフィン',model:'elfin',cel:1,old:1,/" js/girl.js; grep -q "cel:1,old:1" js/girl.js
for f in js/*.js; do node --check --input-type=module < $f || echo こわれている $f; done; git status --short
