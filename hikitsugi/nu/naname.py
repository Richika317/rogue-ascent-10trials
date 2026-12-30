# ななめ 4方向: python3 nu/naname.py 形態 出力 [-w] [角度,..]
import sys
from playwright.sync_api import sync_playwright as PP
f=int(sys.argv[1]);S,SO={1:(215,1480),2:(205,1500),3:(185,1470)}[f];W='-w' in sys.argv;w,h=(1500 if W else 1000),1500;k=.5 if W else .62;A=[a for a in sys.argv[3:] if a[0]!='-' or a[1:2].isdigit()];A=A[0] if A else '35,-35,145,-145'
n=len(A.split(','))
with PP() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport=dict(width=int(w*k)*n,height=int(h*k)));g.goto(f"http://localhost:8123/viewnu.html?m=out/nu{f}{'w' if W else ''}&S={S}&sole={SO}&cx={','.join(['512']*n)}&cy=750&w={w}&h={h}&a={A}");g.wait_for_function("document.title=='ready'",timeout=90000);g.screenshot(path=sys.argv[2]);b.close()
