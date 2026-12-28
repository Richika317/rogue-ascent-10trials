# 魔王の影 第2形態の 全技の動画 → film/maou2_waza.mp4, 変身をふくむ戦闘 → film/maou_sentou.mp4
cd /home/claude
python3 bossfilm.py 8 1 24 20.5 "$(cat maou2_ev.json)" 24.6; python3 cutv.py boss8 nox film/maou2_waza.mp4
python3 fightm.py astral 8 1 26 .503; python3 cutv.py fight_astral_8 borg film/maou_sentou.mp4
