cd /home/claude; bash rjb.sh 1 & bash rjb.sh 2; wait; for n in raiju1 raiju2; do C8=1 C=.03 node lod/karuku.mjs game/out/b_$n.glb game/models/$n.glb .001 .005; done
