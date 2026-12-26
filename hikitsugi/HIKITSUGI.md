# 引き継ぎ書：ローグアセント　10の試練（2026-12-26 14:30 時点）

## 0. 最初にやること
この枝（`hikitsugi`）に全部入っている。ファイルを付けてもらう必要はない。
1. `git clone -b hikitsugi https://github.com/Richika317/rogue-ascent-10trials /home/claude/rogue-ascent-10trials`
2. `pip install --break-system-packages bpy==5.3.1 scikit-image scipy playwright opencv-python pillow numpy`（Chrome は `/usr/bin/google-chrome` を使う）
3. `cd /home/claude/rogue-ascent-10trials && bash hikitsugi/setup.sh`。`/home/claude` に game・boss・refs・道具が並ぶ。道具のパスは `/home/claude` 固定なので場所は変えない。
4. `cd /home/claude && bash srv.sh`（ポート 8123）。`game/index.html` が動けば準備完了。
- 枝の `js/` と `models/` は、まだ公開していない最新版。`hikitsugi/` には、ボスを作るスクリプト（boss）、道具（tools）、確認用ページ（view）、参考図（refs）、見比べ画像（progress）がある。
- **公開されるのは main だけ。** この枝に push してもゲームは変わらない。作業の途中はこの枝に保存する。
- 公開の OK が出たら、main に `js/` と `models/` だけを入れる（`hikitsugi/` は main に入れない）。例：`git checkout main && git checkout hikitsugi -- js models && git commit && git push`

## 1. ユーザーの決まりごと（必ず守る）
- **返事は日本語。やさしい言葉で。**
- **Tripo は使わない。3D はスクリプトで作る。** 原画をモデルに貼らない。
- 更新は **GitHub だけ**：`Richika317/rogue-ascent-10trials` の main へ push すると https://richika317.github.io/rogue-ascent-10trials/ に出る。claude.ai の公開ページは更新しない。
- **ボスの変更は、見比べ画像と動画を見せて OK をもらってから push する。** 前にゴーレムを見せずに出し「前の方がゴーレムらしかった」と言われて戻した。
- **「ずれチェックは必ず５回行う事　細かい所までちゃんとね」** ボスごとに5回、別の見方で確かめて結果を伝える。
- 「ちゃんと照らし合わせて作ってね」：4面図に合わせる。
- 「後全員滑らかに動くようにねボス」「骨が少ないのだめよ」
- 「モンスターちゃんと全員息する様に若干呼吸してる感じ出してね」「立ちなのに足バタバタ」しない。
- 「重さ無視してステージキャラ敵全て綺麗にしていいからね」：重さよりきれいさ。ステージと主人公も対象。
- 「終わったら戦闘シーン見せてね」：ボスごとに、全技の動画と戦闘シーンの動画を渡す。
- 動きは大げさでよい。ただし人体として自然に、腰から。敵のほうを向く。
- ダッシュの足すべりは触らない（「滑ってるように見えない」と言われた）。
- **「ラスボスは一番でかく」**：迷宮の主は10体の中で一番大きくする。形態が進むごとに大きく。カメラも引く。
- まだ違う所は正直に書く。パスワードは聞かない・打たない。

## 2. 今の状態
| 層 | ボス | 状態 |
|---|---|---|
| 10 | ゴーレム | できた。動画を渡した。**公開の OK 待ち** |
| 20 | オークキング | できた。動画を渡した。**公開の OK 待ち** |
| 30 | 炎竜（varg と入れ替え） | モデル・動き・技まで入った。**動画の撮影途中で停止。ユーザーにはまだ見せていない** |
| 40 | 骸骨王 | 未着手。第1・第2形態＋大剣 |
| 50 | 闇の騎士 | 未着手。第1（剣）・第2形態（大剣） |
| 60 | 氷の女王 | 未着手。第1・第2形態（背中の氷・杖） |
| 70 | 雷獣 | 未着手。第1・第2形態 |
| 80 | 堕天使長 | 未着手。第1・第2・第3形態（各 本体・翼・翼つき、第3は大剣） |
| 90 | 魔王の影 | 絵をもらった（2026-12-26）。`maou_dark`、`maou_white_open`（足を開いた版）、`maou_white_close`（足を閉じた版）、`maou_wing`（翼。片方が白、片方が黒）。第1形態と第2形態の本体・翼。**第1形態＝黒い鎧、第2形態＝白い鎧＋翼**（ユーザーが決めた） |
| 100 | 迷宮の主 | 第1形態の絵をもらった（2026-12-26）。`nushi1`（本体）、`nushi1wing`（翼）。足がなく浮いている。正面図は腕を上げ、横と後ろは下ろしている。第2形態は `nushi2`（本体。迷宮の円盤に乗って浮く）、`nushi2wing`（翼。本人の右が黒、左が白）。第3形態は `nushi3`（本体。くずれた回廊が2重に回る）、`nushi3wing`（翼。右が黒、左が白） |

- GitHub の公開版は `bee43b2`（前の見た目のゴーレム、古いオーク）。**main には1つも入れていない。最新の変更はこの `hikitsugi` の枝だけにある。**
- 公開の OK を聞いたが、返事はまだない。OK なら `game/js/{bosses,brig,cel,main}.js` と `models/` を **まとめて** 入れる。js は炎竜の登録も含むので、ゴーレムとオークだけ先に出すなら `bosses.js` の `firedragon` を外して `varg` に戻す（公開版の `bosses.js` にある）。
- 第2形態以降の絵があるボスは、**体力が減ったら変身する**と伝えてある。仕組みは未実装（`b.ph` が 1〜3 の段階。`main.js` の `mkBoss` で別の glb に差し替える形を想定）。

### 炎竜の残り
1. 全技の動画：`dragon_film.sh` の1〜3本目（`bossfilm.py 2 1/2/3`）と、戦闘 `fightm.py astral 2 1 24 .62`。1本10分ほど。
2. `python3 cutv.py boss2 dragon film/dragon_new.mp4`、`python3 cutv.py fight_astral_2 dragon film/dragon_fight.mp4`
3. **新しい技はゲーム内で一度も動かしていない**（火球 fireBall、炎の息 fireBreath、竜牙の捕食 fangBite、紅蓮の翼 crimsonWing、体力半分以下での炎の再生 rekindle）。戦闘の撮影でエラーと見た目を確かめる。
4. 済んだチェック：4面の輪郭（重なり 73〜78%）、顔のアップ、斜め3方向、全技の足の浮き（2cm 以下）としっぽのめり込み（ほぼ 10cm 以下、前足の技のすねは最大 24cm）。体を細くした後の数え直しは未実施。
5. 絵とまだ違う所：胴の毛束の量、角の細かい飾り、横から見た翼の内側、しっぽの向き（正面図と後ろの図で逆。正面に合わせた）。

### オークでまだ違う所
ポニーテールがひとかたまりに見える／筋肉の線が弱い／前の布の紋と肩の赤い布の上／腰の毛皮が多い／すね当ての段が多い／激しい動きで太ももの横に毛皮が少し埋まる。

## 3. 参考図（hikitsugi/refs/、準備のあとは /home/claude/refs/）
1枚に4面が横並び。幅の4分の1ずつ。名前と中身：
- `golem` `orc` `axe`（オークの斧） `dragon`
- `skel1` `skel2` `skel2sword`（骸骨王）／ `dknight` `dksword` `dknight2` `dk2sword`（闇の騎士。dksword は第1形態の剣）
- `icequeen1` `icequeen2`（背中の氷なし） `iq2wing`（背中の氷） `iq2staff`（杖）／ `raiju1` `raiju2`
- `angel1w`（翼つき） `angel1` `angel1wing`／ `angel2w` `angel2` `angel2wing`／ `angel3w` `angel3` `angel3wing` `angel3sword`
- **angel3w の左から3番目（後ろ姿）は、背中が見えるように羽を前へ出して描いてある**（ユーザーの説明）。羽の位置は正面と横に合わせる。第3形態は、本人の右が白い羽、左が黒い羽。
- 向きは 正面・（顔が画像の左向きの）横・後ろ・（右向きの）横。4枚の間で大きさや飾りが食い違うことがある。その時は正面を優先し、違いを伝える。

## 4. 作り方
1. `python3 refgrid.py 名前` → `/tmp/rg_名前_0..3.png` に目盛りつきの図。座標を読む。奥行きは横の図から `z = 基準 - x`。
2. `boss/sdf.py`：
   - `Clay`：`ell`（だ円）、`cap`（丸い棒）、`op='-'`（けずる）を骨の名前つきで盛る。`'arm*'` は左右両方。`body(B,C,素材,細かさ,面の数,なじみ,tone)` でひとつながりの皮ふになり、骨の重みも自動。
   - `Boss3.sheet`（厚みとふちのある板：鎧・布）、`fur3`/`ring`（毛）、`rod`/`cone`/`spike`/`pillow`（bk.py）、`WT`（部品ごとの骨の重みの上書き）、`cw(鎖,位置)`（髪や布の重み）
   - `finish_ao` → `save3` で `game/out/b_名前.glb`
3. 見本：人型は `orc.py`＋`orc_gear.py`（鎧・毛皮・布・斧）、4本足と翼は `dragon.py`。
4. `python3 cmp4.py 名前 S 中心x 足もとy "0,90,180,-90" 横ずれ 縦ずれ` → 4面図と同じ向き・大きさで並べ、重なりの割合を出す（オーク：`orc 228 503 1497 0,90,180,-90 0,8,0,6 0,-20,0,-10`、炎竜：`dragon 150 768 922 0,90,180,-90 0,32,0,-32`）。
5. 色は `game/js/cel.js` の `RAMPS`（`r_○○`：暗→明）。素材名を足せばよい。`r_scale` はうろこを描く。`r_iron` は照り、`r_fur`/`r_hair` は細い線。
6. `game/models/ボスid.glb` に置く。`bosses.js` のボスは `skin:1` と `set` を付け、`main.js` の `BRIG={…}` に動きを登録。

## 5. 動き（game/js/brig.js）
- 技＝姿勢を時間で並べた配列 `[秒,{骨:[x,y,z]度, H:腰の移動(脚の長さが1), FR/FL/BR/BL:足[横,高さ,前後,つま先,向き], fist, jaw, two}]`。体の芯から先へ順に遅れて動く。
- `HUM`＝人型の共通の技。`ORC2` は斧（`weapon` の角度、`two:1` で両手持ち、`wtip` で刃先が床で止まる、`chains` で髪と布が揺れる）。`GOLEM2`、`DRAGON2`（`legs` 4本、`hug` 足が離れないよう体を寄せる、`drag` しっぽ、`wfl` 翼の先）。
- 必要な技の名前：idle w1 s1 w1m s1m w3 s3 knuW knuS spinW spin lowW lowS judge judgeS roarW roar cast crouch jump wT dash both cross hurt broken。
- **技の名前を設定名（br, bs, dash, step, walk, hr など）と同じにしない。** `br` で竜が消えた。
- 歩きながら息をする処理は共通で入っている。
- 確認の道具：`bm.py モデル 動きの名前 出力 技のJSON`（動きの一覧表。例は dragon_moves1/2.json。モデル名に `&d=22&ly=2.4&hy=4.4` で距離と高さ）、`viewk.html?m=b_名前&s=動きの名前`（全技で床へのめり込み・足の浮きを数える。`shot.py` で開く）、`bossfilm.py`（全技の動画のコマ）、`fightm.py`（自動操作の戦闘）、`cutv.py フォルダ 曲 出力`（音を付けて動画に）。
- `cutv.py` の曲名は title borg carmina dragon marquis nox varg tempesta rosalia ordo morta victory だけ。違う名前だと終わらなくなる。同じ film フォルダに古い番号のコマが残っていると動画に混ざる。
- この環境は CPU 2つ・画面装置なし。撮影は1コマずつなので遅い。

## 6. ほかに直した所（未公開の main.js）
- ボスが間合いの境目で「歩く／止まる」を細かく切り替えて足がバタつくのを直した（`b.go`）。
- まだ作り直していないボスにも、胸がふくらむ呼吸を入れた。
- `beast:1` を付けると獣の扱いになる。

## 7. 確かめていないこと
本物のスマホでの重さ／離れた回線どうしのマルチ／新しいボスでのマルチ／エルフィンの空中攻撃の動画。
