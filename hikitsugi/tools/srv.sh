curl -sI localhost:8123/ >/dev/null || { (setsid nohup python3 -m http.server 8123 -d /home/claude/game >/dev/null 2>&1 &); sleep 1.5; }
