# 3形態を 翼つき・影つきで作って 軽くして ゲームへ: bash nu/tsukuru.sh [1 2 3]
cd /home/claude/nu; for f in ${@:-1 2 3}; do (W=1 AO=1 python3 nu$f.py > /tmp/yy/nu/logw$f.txt 2>&1; tail -1 /tmp/yy/nu/logw$f.txt) & done; wait; cd ..
for f in ${@:-1 2 3}; do EM='[["r_nuB",0.0010],["r_nu[SGIKT]|r_gem",0.0005],["r_nuJ",0.0012],["r_nu[HM]",0.0022],["r_nu[VDWNLPFR]",0.0005]]' C8=1 C=.03 node lod/karuku.mjs game/out/nu${f}w.glb game/models/nushi$f.glb .0005 .014; done; ls -la game/models/nushi*.glb
