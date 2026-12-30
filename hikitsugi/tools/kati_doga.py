# 前/今(前から)/今(横から) を 並べた動画: python3 kati_doga.py 出力.mp4
import pickle,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
L=[(pickle.load(open(f,'rb')),n) for f,n in(('/tmp/vb.pkl','今の公開版'),('/tmp/va.pkl','今回(前から)'),('/tmp/vc.pkl','今回(横から)'))];ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',26);W,H=1800,600
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
n=max(len(v) for v,_ in L)
for rep in(1,2):          # ふつうの速さ → 半分の速さ
    for i in range(n):
        F=Image.new('RGB',(W,H))
        for k,(v,nm) in enumerate(L):
            _,b,s=v[min(i,len(v)-1)];x=Image.frombytes('RGB',s,b);ImageDraw.Draw(x).text((12,6),nm+(' ゆっくり' if rep==2 else ''),font=ft,fill='white',stroke_width=3,stroke_fill='black');F.paste(x,(k*600,0))
        for _ in range(rep):p.stdin.write(F.tobytes())
p.stdin.close();p.wait()
