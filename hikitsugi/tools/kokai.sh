# 公開版(pub = main の作業場所)を game から作る。push はしない: bash kokai.sh
# 雷獣は 12/27 15:10 OK。
set -e; cd /home/claude/pub; git fetch -q origin main; git show origin/main:js/bosses.js > /tmp/main_bosses.js
cp ../game/js/*.js js/; rm -f js/zev3d.js; cp ../game/index.html .
cp ../game/models/{skelking,skelking2,dknight,dknight2,icequeen1,icequeen2,raiju1,raiju2,angel1,angel2,angel3,maou1,maou2,nushi1,nushi2,nushi3,astral,astral_mid,astral_lite,elfin,elfin_mid,elfin_lite,mirei,mirei_mid}.glb models/
mkdir -p lib/pp lib/shaders; cp ../game/lib/pp/*.js lib/pp/; cp ../game/lib/shaders/*.js lib/shaders/
mkdir -p audio img; cp ../game/audio/*.mp3 ../game/audio/manifest.json audio/; cp ../game/img/sk_*.webp ../game/img/fc_*.webp ../game/img/fc2_*.webp ../game/img/fcj_*.webp ../game/img/st_*.webp ../game/img/fu_*.webp ../game/img/fn_*.webp ../game/img/mirei.webp ../game/img/ac_*.webp ../game/img/gold.webp ../game/img/shop_enh.webp img/
cp ../game/models/astral_{battle,blink,shout,hurt}.png models/; cp ../game/models/astral_{battle,blink,shout,hurt}.png models/; cp ../game/img/icon-*.png img/; cp ../game/app.webmanifest .
cp ../game/models/astral_{battle,blink,shout,hurt}.png models/; cp ../game/models/{astral,elfin}_me.webp ../game/models/mirei_{me,ko,toji,niko,blink}.webp models/
# エルフィンは 新しい版(第3版, 12/31 16:16 本人OK)。前の公開版の控えは hikitsugi/koukaiban_elfin/
cp ../game/models/elfin_{battle,blink,shout,hurt}.png ../game/models/elfin_staff.glb models/
for f in js/*.js; do node --check --input-type=module < $f || echo こわれている $f; done; git status --short
