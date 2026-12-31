# 公開前の試験を ぜんぶ: bash shiken.sh → /tmp/yy/shi/*.txt (約25分。push はしない)
cd /home/claude; O=/tmp/yy/shi
(python3 alltech.py 8130 0 1 2 3 4 > $O/a.txt 2>&1) & (python3 alltech.py 8130 5 6 7 8 9 > $O/b.txt 2>&1) & wait
python3 kuchu.py 8130 > $O/kuchu.txt 2>&1; python3 uitest.py 8130 > $O/ui.txt 2>&1; python3 kao.py 8130 > $O/kao.txt 2>&1
python3 mfx.py 8130 8 > $O/mfx.txt 2>&1; for c in elfin astral; do python3 elf_tatakai.py 8130 $c > $O/tt_$c.txt 2>&1; python3 /tmp/yy/et_mid.py 8130 $c > $O/mid_$c.txt 2>&1; done; echo owari > $O/owari.txt
