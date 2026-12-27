# 公開版(pub = main の作業場所)を game から作る。push はしない: bash kokai.sh
# 雷獣はまだOKが出ていないので外し、60→70層は今までのオルドのままにする。OKが出たら sotosu.py の行を消すこと
set -e; cd /home/claude/pub; git fetch -q origin main; git show origin/main:js/bosses.js > /tmp/main_bosses.js
cp ../game/js/*.js js/; cp ../game/index.html .
cp ../game/models/{skelking,skelking2,dknight,dknight2,icequeen1,icequeen2}.glb models/
mkdir -p lib/pp lib/shaders; cp ../game/lib/pp/*.js lib/pp/; cp ../game/lib/shaders/*.js lib/shaders/
python3 /home/claude/sotosu.py
for f in js/*.js; do node --check --input-type=module < $f || echo こわれている $f; done; git status --short
