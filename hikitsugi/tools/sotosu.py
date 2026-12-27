# 公開版から雷獣を外して オルド に戻す
import re
P='/home/claude/pub/js/'; b=open(P+'bosses.js').read(); m=open('/tmp/main_bosses.js').read()
i=b.index("{id:'raiju1'"); j=b.index("{id:'nox'",i); a=m.index("{id:'ordo'"); c=m.index("{id:'nox'",a); b=b[:i]+m[a:c]+b[j:]
fin=re.search(r"ordo:'\w+'",m).group(0); b=re.sub(r"raiju1:'\w+'",fin,b); b=b.replace(' raiju1:A=>',' ordo:A=>'); assert 'raiju' not in b.replace("set:'raiju1'",''), re.findall('.{30}raiju.{30}',b); open(P+'bosses.js','w').write(b)
f=open(P+'fate.js').read(); f=f.replace("FNAME.ordo=FNAME.raiju1;","FNAME.ordo={swing:'禁書を斬り裂く',air:'舞う頁を駆け上がる',rush:'禁書の間をすりぬける',shot:'文字の弾をはね返す',breath:'呪文の光を切り開く',ult:'禁じられた頁を閉じる'};"); assert '禁書を斬り裂く' in f; open(P+'fate.js','w').write(f)
o=open(P+'oogi.js').read(); assert " raiju1:['" in o and 'raiju1:o_rai' in o; o=o.replace(" raiju1:['雷檻・百雷'"," ordo:['禁書・百雷の頁'").replace('raiju1:o_rai','ordo:o_rai'); o=o.replace("'千雷一閃'","'禁書解放・千の頁'"); open(P+'oogi.js','w').write(o)
