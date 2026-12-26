# 公開版(pub = main の作業場所)を game から作る。OKの出ていないボスは外す。push はしない: bash kokai.sh
set -e; cd /home/claude/pub; git fetch -q origin main; cp ../game/js/*.js js/; cp ../game/index.html .
python3 - <<'P'
import subprocess,re
old=subprocess.run(['git','show','HEAD:js/bosses.js'],capture_output=True,text=True).stdout; s=open('js/bosses.js').read()
if 'skelking' in s and "id:'marquis'" in old:   # 骸骨王は OK 待ち → 40層は marquis のまま
    a,b=s.index("{id:'skelking'"),s.index("{id:'rosalia'"); c,d=old.index("{id:'marquis'"),old.index("{id:'rosalia'"); s=s[:a]+old[c:d]+s[b:]
    s=re.sub(r"skelking:'(\w+)'","marquis:'%s'"%re.search(r"marquis:'(\w+)'",old)[1],s); mo=re.search(r"^ marquis:A=>.*$",old,re.M)[0]; s=re.sub(r"^ skelking:A=>.*$",lambda m:mo,s,flags=re.M); open('js/bosses.js','w').write(s)
P
for f in js/*.js; do node --check --input-type=module < $f || echo こわれている $f; done; git status --short
