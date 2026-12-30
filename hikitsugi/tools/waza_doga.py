# 技の動画: 公開版 / 今回(ななめ前) / 今回(横) を ならべる。ふつうの速さ2回 → ゆっくり(4分の1): python3 waza_doga.py 出力.mp4 a.pkl b.pkl c.pkl [始めコマ] [終わりコマ]
import pickle,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
L=[pickle.load(open(f,'rb'))[0][1] for f in sys.argv[2:5]];a=int(sys.argv[5]) if len(sys.argv)>5 else 0;z=int(sys.argv[6]) if len(sys.argv)>6 else len(L[0]);S=int((len(L[0][0])/3)**.5);ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',26);NM=tuple(__import__('os').environ.get('NM','今の公開版,今回(左ななめ前),今回(右の手がわ)').split(','))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{S*3}x{S}','-r','60','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
for rep,s0 in((1,0),(1,0),(4,a)):
    for i in range(s0,z):
        F=Image.new('RGB',(S*3,S))
        for k,v in enumerate(L):x=Image.frombytes('RGB',(S,S),v[min(i,len(v)-1)]);ImageDraw.Draw(x).text((12,6),NM[k]+(' ゆっくり' if rep>1 else ''),font=ft,fill='white',stroke_width=3,stroke_fill='black');F.paste(x,(k*S,0))
        for _ in range(rep):p.stdin.write(F.tobytes())
p.stdin.close();p.wait()
