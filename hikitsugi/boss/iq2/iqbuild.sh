cd /home/claude/boss; for k in 1 2; do IQ=$k timeout 250 python3 iq1.py 2>&1 | grep -i "error\|line\|SKIN"; done; cd ..
for n in icequeen1 icequeen2; do FB=-.26,.26,4.50,5.12,-.06,.5 C8=1 C=.03 node lod/karuku.mjs game/out/b_$n.glb game/models/$n.glb ${E1:-.0013} .006; done
