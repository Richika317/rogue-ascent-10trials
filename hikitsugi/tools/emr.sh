# 角度ごとに 1段ずつ(手本|公開版|今) 大きく: bash emr.sh モデル "角度,.." 枠 出力 [1段の幅] [列]
cd /home/claude; bash em.sh $1 "$2" "$3" /tmp/yy/_r.png $((${5:-1300}*$(echo $2|tr , '\n'|wc -l))) | grep -v proxy; python3 -c "
from PIL import Image
im=Image.open('/tmp/yy/_r.png');n=len('$2'.split(','));w=im.width//n;c=${6:-1};O=Image.new('RGB',(w*c,im.height*((n+c-1)//c)),'white')
for i in range(n):O.paste(im.crop((i*w,0,i*w+w,im.height)),(i%c*w,i//c*im.height))
O.save('$4')"
