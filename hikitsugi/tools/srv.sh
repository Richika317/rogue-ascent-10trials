curl -sI localhost:8123/ >/dev/null || { (setsid nohup python3 -m http.server 8123 -d /home/claude/game >/dev/null 2>&1 &); sleep 1.5; }
curl -sI localhost:8130/ >/dev/null || { (setsid nohup python3 -m http.server 8130 -d /home/claude/pub >/dev/null 2>&1 &); sleep 1.5; }
curl -sI localhost:8140/ >/dev/null || { (setsid nohup python3 -m http.server 8140 -d /home/claude/kokaiban >/dev/null 2>&1 &); sleep 1.5; }   # 公開版(見くらべ用)
