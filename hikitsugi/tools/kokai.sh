# 公開版(pub = main の作業場所)を game から作る。OKの出ていないボスがあるときは外す行を足すこと。push はしない: bash kokai.sh
set -e; cd /home/claude/pub; git fetch -q origin main; cp ../game/js/*.js js/; cp ../game/index.html .
cp ../game/models/skelking.glb ../game/models/skelking2.glb models/   # 骸骨王 12/26 OK
cp ../game/models/dknight.glb ../game/models/dknight2.glb models/   # 闇の騎士 12/26 OK
cp ../game/models/icequeen1.glb ../game/models/icequeen2.glb models/   # 氷の女王 12/26 OK
for f in js/*.js; do node --check --input-type=module < $f || echo こわれている $f; done; git status --short
