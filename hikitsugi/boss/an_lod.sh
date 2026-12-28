cd /home/claude
for n in $@; do
python3 - $n <<'P' > /tmp/fb$n
import sys
n=int(sys.argv[1]); S={1:262,2:266,3:248}[n]; ch={1:256,2:276,3:364}[n]; ey={1:196,2:216,3:309}[n]; to={1:1478,2:1500,3:1448}[n]+6
y=lambda p:(to-p)/S
print(f'-.24,.24,{y(ch+8):.2f},{y(ey-52):.2f},-.02,.6')
P
GE=0.0002; [ $n = 3 ] && GE=0.00042; FB=$(cat /tmp/fb$n) EM='[["r_anS$|r_anG|r_anK|r_gem",'$GE'],["r_an[HN]",0.00042],["r_anSf",0.0005]]' C8=1 C=.03 node lod/karuku.mjs game/out/b_angel$n.glb game/models/angel$n.glb ${E1:-.0009} .007; done
