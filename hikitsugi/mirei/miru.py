# 手本と ならべて見る: python3 mirei/miru.py 出力 "動画,コマ,角度,x0,y0,x1,y1;..." 倍 [モデル] [clay=1]   (場所は 手本の画素 = モデルの u)
import sys,os;from PIL import Image
from playwright.sync_api import sync_playwright
out,V,k=sys.argv[1],[v.split(',') for v in sys.argv[2].split(';')],float(sys.argv[3]);m=sys.argv[4] if len(sys.argv)>4 else '_m';ex=sys.argv[5] if len(sys.argv)>5 else '';S=.002;R=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);W=max(int((float(v[5])-float(v[3]))*k) for v in V);H=max(int((float(v[6])-float(v[4]))*k) for v in V);g=b.new_page(viewport={'width':W,'height':H});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda e:e.type=='error' and er.append(e.text))
    g.goto(f'http://localhost:8123/viewc.html?m=models/{m}&a=0&hy=1.56&W={os.environ.get("IW",".0016")}&pd={os.environ.get("PD","4.8")}&ph=.14&{ex}')
    try:g.wait_for_function("document.title=='ready'",timeout=90000)
    except Exception as e:print('err',er[:3]);raise
    for v in V:
        x0,y0,x1,y1=map(float,v[3:7]);w,h=int((x1-x0)*k),int((y1-y0)*k);g.set_viewport_size({'width':W,'height':H})
        # 画面は W×H なので 枠を 広げて とる
        X1=x0+W/k;Y1=y0+H/k;g.evaluate(f"Z({float(v[2])},{(x0-360)*S},{(940-Y1)*S},{(X1-360)*S},{(940-y0)*S})");g.screenshot(path='/tmp/yy/_v.png');im=Image.open('/tmp/yy/_v.png').convert('RGB').crop((0,0,w,h))
        if v[0]!='-':
            rf=Image.open(f'refs/mirei/{v[0]}/{int(v[1])+1:04d}.png').convert('RGB');sc=float(v[7]) if len(v)>7 else 1;ox=float(v[8]) if len(v)>8 else 0;oy=float(v[9]) if len(v)>9 else 0;rf=rf.crop((int(360+(x0-360)*sc+ox),int(y0*sc+oy),int(360+(x1-360)*sc+ox),int(y1*sc+oy))).resize((w,h),3);o=Image.new('RGB',(w*2+4,h),'red');o.paste(rf,(0,0));o.paste(im,(w+4,0));im=o
        R.append(im)
    if er:print('ERR',er[:3])
o=Image.new('RGB',(sum(i.width for i in R)+8*(len(R)-1),max(i.height for i in R)),'black');x=0
for i in R:o.paste(i,(x,0));x+=i.width+8
o.save(out);print(o.size)
