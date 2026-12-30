# 見くらべ動画: python3 yarare_doga.py 出力.mp4  (yarare.py が /tmp/yy/v_PORT_種類.pkl に書いた物を 左=公開中 右=直した後 で ならべる。ふつう→半分の速さ)
import pickle,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s)
S=460;J=dict(hurt='やられ',blow='吹き飛び → 起き上がり',heal='癒し',down='負け')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{S*2+20}x{S+70}','-r','60','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
for n,t in J.items():
    a,b=[pickle.load(open(f'/tmp/yy/v_{P}_{n}.pkl','rb'))[0] for P in(8130,8123)];N=min(len(a),len(b))
    for sp,sn in((1,'ふつうの速さ'),(2,'半分の速さ')):
        for i in [0]*12+[i for i in range(N) for _ in range(sp)]+[N-1]*18:
            Z=Image.new('RGB',(S*2+20,S+70),(18,20,34));Z.paste(Image.frombytes('RGB',(S,S),a[i]),(0,70));Z.paste(Image.frombytes('RGB',(S,S),b[i]),(S+20,70));d=ImageDraw.Draw(Z);d.text((12,4),f'{t}   {sn}',font=F(24),fill='#ffe2a0');d.text((12,38),'今 公開中',font=F(20),fill='white');d.text((S+32,38),'直した後',font=F(20),fill='#9fe8ff');p.stdin.write(Z.tobytes())
p.stdin.close();p.wait()
