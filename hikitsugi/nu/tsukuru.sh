# 3形態を 翼つき・影つきで作って 軽くして ゲームへ: bash nu/tsukuru.sh [1 2 3]
cd /home/claude/nu; for f in ${@:-1 2 3}; do (W=1 AO=1 python3 nu$f.py > /tmp/yy/nu/logw$f.txt 2>&1; tail -1 /tmp/yy/nu/logw$f.txt) & done; wait; cd ..
for f in ${@:-1 2 3}; do EM='[["r_nuB",0.0024],["r_nu[GIT]",0.0016],["r_nuS|r_gem",0.0005],["r_nuJ",0.0016],["r_nu[HM]",0.0024],["r_nu[VDKWNLPFR]",0.0009]]' C8=1 C=.03 node lod/karuku.mjs game/out/nu${f}w.glb game/models/nushi$f.glb .0005 .014; done; ls -la game/models/nushi*.glb
