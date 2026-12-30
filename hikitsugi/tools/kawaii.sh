cd /home/claude; bash emr.sh _v3 "0" "-.075,.755,.085,.875" /tmp/yy/r1.png 2500 1 >/dev/null 2>&1; bash emr.sh _v3 "${1:-325}" "-.06,.755,.10,.875" /tmp/yy/r2.png 2500 1 >/dev/null 2>&1; python3 -c "
from PIL import Image
a=Image.open('/tmp/yy/r1.png');b=Image.open('/tmp/yy/r2.png');O=Image.new('RGB',(a.width,a.height+b.height));O.paste(a,(0,0));O.paste(b,(0,a.height));O.save('/tmp/yy/q.png')"
