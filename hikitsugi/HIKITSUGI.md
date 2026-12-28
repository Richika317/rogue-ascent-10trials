# 最新(2026/12/29) — ここを最初に読む
次の「2026/12/28 14:57」の章のうち、**第2形態の「直す所」「残り」と 大技 o_rag・影の海 の事は この章が正しい。** ほかはそのまま有効。

## 今どこか
- **90層 魔王の影 第1+第2形態がゲームに入った。main には未公開。見くらべ画像・全技動画・戦闘動画を渡して、本人の OK 待ち。**
- OK が出たら: 「公開のしかた」のとおり。`kokai.sh` のモデル一覧に maou1 maou2 は足した。`pub` は `git worktree add -B main /home/claude/pub origin/main` で作る。8130 で alltech 0〜9 と uitest。
- そのあと: 迷宮の主(100層) → 裏ボス戦 → 強さの調整。

## 魔王の影 第2形態
- 作り直し: `cd boss && python3 hd2.py && python3 mk2.py`(`NW=1` で翼なし) → `EM='[["r_gem",0.0002],["r_mkG",0.0005]]' C=.03 node lod/karuku.mjs game/out/b_maou2.glb game/models/maou2.glb .0008 .006`
- 見る: `mkk.py`(絵と同じ場所を大きく並べる) `g1.py`(ゲーム内の1コマ) `maou2_film.sh`+`maou2_ev.json`(動画)。
- 金の板は mk2.py の中の `blade`(稜線で面を分ける)。布は `card`(色の境目を線として守る)、`ura=1` で裏も同じ柄。
- 動き `brig.js` の `MA2`。技 crownSpears(王冠の槍) chequer(白黒の市松) twinWings(白翼・黒翼) eclipse(日蝕)。大技 o_rag と 影の海(`kage`) は影らしい中身に作り直した。
- `bosses.js` の `cam`: 背の高いボスで カメラを引く量(main.js の cBig)。**迷宮の主でも使うこと。**
- 新しい `r_○○` の輪郭線は cel.js の `dressB` の中の表 L に足す(`celDress` の表はゲームのボスには使われない)。材質ごとに計算を変えたら `customProgramCacheKey` にも区別を足す。
- 絵とまだ違う所: 顔(絵のほうが細く鋭い)、髪の大きな巻き毛、横から見た肩まわりと腰の飾り、前の布の折り返しの立体、手の甲の板。重なり: 正面.741 横.638 後ろ.638 横.619(翼なし)。
- 未確認: 実機の重さ、マルチでの変身と新しい技、強さ。音は Claude には聞けない。

## 空中ガード・空中ダッシュ (12/29 3:39 の希望。main 未公開・OK 待ち)
- ガード: 地上も空中も 武器を両手で持ち 体の前で縦に(剣=柄を両手、杖=上下を両手)。`motion.js` の guard / guardA(空中)。角度は `gtoku.py` で計算。空中は合計0.7秒だけ ゆっくり落ちる。
- 素手のキャラは 腕を交差する guardX / guardXA。`GIRLS` に weapon が無いキャラで自動で使う(今は該当なし。makeGirl は weapon 無しをまだ読めない)。
- 空中の回避=空中ダッシュ(`airDash`, 姿勢 adash)。高さを保って進む。1回のジャンプで2回まで。無敵の長さは地上の回避と同じ。
- アストラルの剣のふさ飾りを切り分け、重さでたれるようにした(`girl.js` splitTassel / hang)。
- 試験 `kuchu.py ポート`(18項目)、動画 `kuchufilm.py` → `cutv.py kuchu nox film/kuchu.mp4`、ポーズを見る `pz.py`。
- 第2形態の頭は +12%(`hd2.py` の KS_=.85、冠は mk2b.py で 1.12倍)。12/29 3:48 の希望。

## 素体のデータ
- 元の `sotai/sotai.pkl` は枝に入っていなかった。`sotai/kaku_kao.py` で **顔は r.npy から元どおり、体は だいたいの形**で作り直して枝に入れた。**氷の女王・堕天使長を作り直す時は体の形が元と変わるので注意**(素体の資料画像2枚をもらえば正しく作り直せる)。

# 2026/12/28 14:57 の記録
下の古い章(とくに「2. 今の状態」の表と「次にやる事」)は 12/26 の記録。**今の状態は この章が正しい。**

## 今どこか
- 公開済み(main `99ccc17`): 10〜80層のボス(ゴーレム、オークキング、炎竜、骸骨王、闇の騎士、氷の女王、雷獣、堕天使長)、宿命札17枚(`js/fuda.js`)、点数の評価、技のカード演出、新UI・音、回復中は無敵で動けない。
- **作業中: 90層「魔王の影」。まだ main に出していない。** 本人が「一回中断 別クロードに引き継ぎしたい」と言って止めた(12/28 14:57)。
- そのあと: 迷宮の主(100層) → 裏ボス戦(強化版のボス・10体連続) → 強さの調整。ゼヴは まだ作らなくてよい。

## 魔王の影 第1形態(黒い鎧) — ゲームに入っている
- モデル: `cd boss && python3 mk1.py` → `out/b_maou1.glb`。軽量化: `EM='[["r_gem",0.0002],["r_pltM",0.0005]]' C=.03 node lod/karuku.mjs game/out/b_maou1.glb game/models/maou1.glb .0008 .006`
- `brig.js` の `MA1`、`bosses.js` の id `maou1`(ラグナードと入れかえ)。新しい技 `darkHands`(影の手) `heartBeam`(胸の光) `starFall`(赤い星)。`alltech.py 8123 8` は 45技で問題なし。これは技が止まらず動くかの確認で、見た目・強さは未確認。
- 大技 `o_rag` は名前だけ「黒星・玉座の落日」に変えた。中身は ラグナードの炎のまま → 影らしく作り直す。追加の大技「影の海」も中身は前のまま。
- 絵との違い: 横の重なりが低い(絵は歩く足)、背中の腰が無地、つま先が丸い、横から見たマントの前のふちが まっすぐ。
- 見比べ画像は途中として渡した。感想は まだもらっていない。動画は まだ渡していない。

## 魔王の影 第2形態(白い鎧と翼) — モデルの1回目ができた所。ゲームには入れていない
- 作り方: `cd boss && python3 hd2.py`(頭・髪・翼。堕天使長 第2の道具を .76倍で使う → `/tmp/w/hd2.pkl`) → `python3 mk2.py`(体・鎧・布。中で `mk2b.py`=腕 肩 脚 冠 光輪 を読む) → `out/b_maou2.glb`。`NW=1` をつけると翼なし `b_maou2n.glb`。
- くらべる: `MODEL=b_maou2n python3 cmp4.py maou2 236 512 1503 "0,90,180,-90" "0,-20,0,20"` → `/tmp/cmp_maou2.png`。近くは `python3 mkz.py b_maou2n 出力.png "角度,高さ,広さ;…"`。1回目の重なり(翼なし): 正面.738 横.654 後ろ.631 横.629
- `refs/maou2.png` は 正面=open、横と後ろ=close を つないだ図(setup.sh が作る)。横の絵は 体のまん中が x=485。
- 色は `cel.js` の `r_mk○`。今の画像: `progress/maou2_1kaime.png` `progress/maou2_chikaku.jpg`
- **見つけた直す所(まだ手をつけていない)**
  1. 腕が太い。絵は こての半径およそ30px、黒いそで27px。白い上腕が見えすぎ(絵では ほとんど かくれる)
  2. くつの先が開いて 中の黒が見える。絵は 白くとがった先
  3. 前だれ(白い布)が見えない。腰の黒い板の後ろに かくれている(`fD` を前へ)
  4. 腰まわりが前と横へ出すぎ。黒い腰と太ももの つけ根が丸くふくらむ(`hrz` を小さく)
  5. 金の板が ぼこぼこ・ぶあつい(`plt8` の光輪、肩、足首)。平らな面と稜線に
  6. 冠の角が太い。肩の金のひれが 髪に かくれる
  7. 胸の宝石が前へ出すぎ。左右の小さな宝石が赤い(`gemP` の既定色。`mat=GM` を渡す)
  8. 後ろの長いすそが 全部むらさき。絵は 白に金ぶち(裏も同じ柄を張る)
  9. 髪: 後ろに点々の線が出る、背中がすけて見える、絵の大きな巻き毛(高さ330〜430)が細い
  10. 前髪の上に 四角い面が見える。顔は 絵のほうが きりっとした男性の顔
  11. 翼は まだ絵と見比べていない(`refs/maou_wing`)。金の枠が大きすぎ。白=画面の左、黒=右
- 残り: 直す → ずれチェック5回 → 軽量化 → `brig.js` に動き(浮く・翼。`AN2` が土台。布の骨は sF sS sB 各4、tF tB st 各3) → `bosses.js` の `maou1` に `forms:[{id:'maou2',set:'maou2',at:.5,…}]` と第2形態の技・大技・変身 → alltech/uitest → 見比べ画像、全技動画、戦闘動画を渡す → OK をもらってから公開。

## 公開のしかた
- **OK が出るまで main に push しない。** 最後の返事は「GitHub の main に公開していいですか？」で終える。
- `bash kokai.sh` → 8130 で確認 → `pub` で commit → `git push origin HEAD:main`。`kokai.sh` のモデル一覧に `maou1` `maou2` を足すこと(まだ足していない)。`pub` は `git worktree add -B main /home/claude/pub origin/main` で作る。

## 本人の決まり(12/27〜28 に増えた分。上から順に大事)
- 「原作」=ローグアセント `Richika317/rogue-ascent`(読むだけ。`/home/claude/richika317/rogue-ascent` に置く)。原作にある場面の音は 原作の音を使う。**原作で今使われていないカードの絵は使わない**(`sp_impact` `sp_triple` `sp_shield` `evade`)。
- 音は 全部リアルな録音の音。安っぽい音・計算で作った金属音・「かかかか」はだめ。Claude は音を聞けないと正直に言う。
- 「使える」「凍らない！」「麻痺！」などの文字を画面に出さない。スキル欄は小さく静かに。
- 回避は連打できる・無敵は短い。エルフィンの火力は アストラルより少し低いくらい。回復中は無敵(ワールドエンドだけは防げない)。
- 人の形のボスは素体 `boss/kisotai.py` が土台。攻撃は大げさに、人型は回転でなく薙ぎ払い。剣はアストラル、杖はエルフィンの振り方。
- 横顔・横すがたが わからない時は回転動画 `douga/v` を見る(魔王は a06=第1、a07=第2)。
- 堕天使長の顔・横顔は OK 済み → さわらない。強さの調整は全部の敵を作ってから。
- 未確認: マルチでの新しい効果、実機の重さ、札と評価の点のバランス。

## 道具の注意
- `bash srv.sh` は毎回 最初に実行(止まっていることが多い)。途中の保存は `bash hozon.sh "説明"`(hikitsugi の枝だけ)。
- 札・評価・状態異常の試験は `hikitsugi/tests/`(setup.sh が /tmp へ写す: fu.py rs.py ff.py hl.py ls.py au.py)。
- **`boss/` で新しい関数や定数を足す時は 同じ名前がないか確かめる**(`MCH` が重なって ゲームが起動しなくなった)。

# 引き継ぎ書：ローグアセント　10の試練（2026-12-26 16:00 時点）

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
| 10 | ゴーレム | できた。**公開ずみ**（main `cffbfce`） |
| 20 | オークキング | できた。**公開ずみ**（main `cffbfce`） |
| 30 | 炎竜（varg と入れ替え） | できた。火球と炎の息を本物の炎に直した。しっぽの攻撃は体ごと一回転（`tailSpin`、ユーザーの希望）。**公開ずみ** |
| 40 | 骸骨王（marquis と入れ替え） | 第1・第2形態、大剣、技、変身まで入った（`boss/skel1.py` `skel2.py`、モデル `skelking` `skelking2`）。全48技をゲーム内で確認ずみ。動画も渡した。**公開の OK 待ち** |
| 50 | 闇の騎士 | 未着手。第1（剣）・第2形態（大剣） |
| 60 | 氷の女王 | 未着手。第1・第2形態（背中の氷・杖） |
| 70 | 雷獣 | 未着手。第1・第2形態 |
| 80 | 堕天使長 | 未着手。第1・第2・第3形態（各 本体・翼・翼つき、第3は大剣） |
| 90 | 魔王の影 | 絵をもらった（2026-12-26）。`maou_dark`、`maou_white_open`（足を開いた版）、`maou_white_close`（足を閉じた版）、`maou_wing`（翼。片方が白、片方が黒）。第1形態と第2形態の本体・翼。**第1形態＝黒い鎧、第2形態＝白い鎧＋翼**（ユーザーが決めた） |
| 100 | 迷宮の主 | 第1形態の絵をもらった（2026-12-26）。`nushi1`（本体）、`nushi1wing`（翼）。足がなく浮いている。正面図は腕を上げ、横と後ろは下ろしている。第2形態は `nushi2`（本体。迷宮の円盤に乗って浮く）、`nushi2wing`（翼。本人の右が黒、左が白）。第3形態は `nushi3`（本体。くずれた回廊が2重に回る）、`nushi3wing`（翼。右が黒、左が白） |

- 公開版（main）：ゴーレム、オークキング、炎竜、扇の攻撃の強化、敵の体の当たり判定（前転・ジャンプで越えられない）まで。30層は炎竜、40層は marquis のまま（骸骨王は OK 待ち）。
- **公開のしかた**：`git worktree add -B main /home/claude/pub origin/main` で main を別の場所に出し、`js` と `models` を入れる。OK の出ていないボスは `bosses.js` から外す（`FIN` と `MORE` も）。
- 扇の攻撃（`tele` の `r1`）と敵の体の当たり判定（`updPlayer` の最後）は公開ずみ。ユーザー「ジャンプで相手の上越せたら意味ない」
- **公開版を作る時は** `bash kokai.sh`（骸骨王だけ外して `pub` に写す。OK が出たら、外す部分を消して `models/skelking.glb` `skelking2.glb` も入れる）→ `python3 uitest.py 8130` と `alltech.py 8130 0〜9` → `pub` で commit と push。
- 公開ずみの追加（ユーザーの希望）：コントローラー対応と「操作の変更」（`js/input.js`）、「冒険に出る＝最初から／続きから」（`save.floor` は今の冒険、`save.top` は行った一番上）、倒した敵は地面についたまま小さくなって消える、オークの振りかぶりとエルフィンの走りで腕が隠れるのを直した。本物のコントローラーでは未確認。
- **次にやる事**：闇の騎士（`dknight` `dksword` `dknight2` `dk2sword`）。未着手。
- **変身**：`bosses.js` の `forms:[{id,set,at,scale,radius,h,color,title,say}]`。体力が `at` を切ると `main.js` の `morph` → `formTo`。技は `A.form` で分ける。マルチにも `F` で伝わる（実機では未確認）。

### 炎竜・骸骨王でまだ違う所
- 炎竜：胴の毛束の量、角の細かい飾り、横から見た翼の内側、しっぽの向き（正面図と後ろの図で逆。正面に合わせた）。
- 骸骨王 第1：肩のどくろは絵より真横を向く（絵は4枚とも向きが食い違う）。横から見たマントの模様は絵と違う（正面と後ろの絵から作った）。毛皮が角ばって見える。
- 骸骨王 第2：左腕は正面の絵に合わせて鎧つき（横の絵では骨だけ）。肩当てが横から見ると丸い。剣のひびは絵を参考に作った形。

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
2. **絵から形を起こす道具（骸骨王から。いちばん絵に近くなる）** `boss/trace.py`＋`boss/plate.py`：色分けして輪郭だけを読み取り、曲がった面 `fn(x,y)` の上に立体を作る（絵は貼らない）。`card`＝ぼろ布（表と裏、色ごとに素材）、`relief`＝金の飾りや板、`skull`、`gem`、`chainlink`、`bone_rod`、`flex`＝布の骨の重み。正面の絵は前半分、後ろの絵は後ろ半分の面に張る。見本は `skel1.py` `skel2.py`。
   座標を裏返す変換を部品にかけると面が裏返って黒くなるので注意。
   `boss/sdf.py`：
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
- **技の名前を設定名（br, bs, dash, step, walk, hr など）と同じにしない。** `br` で竜が消えた。`dash` でゴーレムの突進がゲームを止めた（走る速さは `dsp`）。
- 歩きながら息をする処理は共通で入っている。
- **公開の前に必ず** `python3 alltech.py 8123 ボス番号`（全技を最後まで動かして止まらないか調べる）。`movet.py`（技ごとのコマの一覧）、`kazu.sh`（足の浮きの要点）、`one.sh`（大きく見る）、`hozon.sh "説明"`（この枝へ保存）。`bossfilm.py` は `"@命令"` で光や玉を出せ、最初に `@__t.form(1)` で第2形態になる。
- 確認の道具：`bm.py モデル 動きの名前 出力 技のJSON`（動きの一覧表。例は dragon_moves1/2.json。モデル名に `&d=22&ly=2.4&hy=4.4` で距離と高さ）、`viewk.html?m=b_名前&s=動きの名前`（全技で床へのめり込み・足の浮きを数える。`shot.py` で開く）、`bossfilm.py`（全技の動画のコマ）、`fightm.py`（自動操作の戦闘）、`cutv.py フォルダ 曲 出力`（音を付けて動画に）。
- `cutv.py` の曲名は title borg carmina dragon marquis nox varg tempesta rosalia ordo morta victory だけ。違う名前だと終わらなくなる。同じ film フォルダに古い番号のコマが残っていると動画に混ざる。
- この環境は CPU 2つ・画面装置なし。撮影は1コマずつなので遅い。

## 6. ほかに直した所（未公開の main.js）
- ボスが間合いの境目で「歩く／止まる」を細かく切り替えて足がバタつくのを直した（`b.go`）。
- まだ作り直していないボスにも、胸がふくらむ呼吸を入れた。
- `beast:1` を付けると獣の扱いになる。

## 7. 確かめていないこと
本物のスマホでの重さ／離れた回線どうしのマルチ／新しいボスでのマルチ／エルフィンの空中攻撃の動画。

## 追記 12/26 16時すぎ
- アストラルの勝ちポーズ: 最後は逆手で剣先を床に。`F`(度)=手の中で剣を回す角度（180で逆手）を rig.js の pose/update に追加。
- ジャスト受付: ガード .2→.15、回避 .24→.18、跳躍 .6→.5。やさしい+.07/むずかしい-.03 は同じ。回避: 全体 .42→.37、無敵 .34→.30。`just.py PORT` で実測できる。
- 公開ずみ。骸骨王は OK 待ち。

## 追記 12/26 16時50分ごろ（すべて公開ずみ。骸骨王だけ OK 待ち）
- 軽量化: `tools/karuku.mjs`（入 出 [こまかさ] [影用]、環境変数 H=大きさの基準 C=色の重み。主人公は C=.1、武器は H=1.3 C=.06）で三角形を約7割へらした。**新しいボスの glb もこれを通してから入れる**（元の細かいモデルは git の履歴にある）。`js/karui.js` が影用の粗い形と骨の共有。画質の段は main.js の QL。設定に「画質」と「描いている部品」(GPU名) が出る。GPUなしのときは警告。
- マルチ: `needGirl/loadGLB/loadGirl` は読みこみ中の約束を使い回す（2重に作ると体が空になるバグだった）。`G.wait` は全員の読みこみを待つ（40秒で部屋主に「待たずに始める」）。必殺は `sp` を送り、仲間の画面で `ghostSp` が同じ手順を再生。
- 凍結: とけてから10秒は凍らない（b.fim、全員共通）。
- エルフィン通常攻撃: STAFF の el 0火球/1氷塊/2雷撃/3竜巻 → fx.spell。足は止まる。紫の魔方陣 fx.mcircle。ブレイブフレアは半径7。アストインパクトは lightSword。必殺の間はカメラを引く(czm)。
- ボスの体力は全員 77500。強さは攻めの激しさ(sp, wait, 続けて攻める go)で。上の層はあとで作り直すので仮。
- 試験: just.py / omosa.py / hayasa.py / matsu.py(mock.js) / hageshisa.py

- 17時: 骸骨王も OK が出て公開ずみ（40層、ゼンマイ侯爵と入れかえ）。次は闇の騎士（dknight, dksword, dknight2, dk2sword）。

## 闇の騎士 (12/26 18:55) — 見くらべと動画を見せて OK 待ち。まだ main に出していない
- 作り方: `boss/dkc.py`(共通) `dk1.py` `dk2.py` → `game/out/b_dknight(2).glb` → `C8=1 C=.03 node lod/karuku.mjs game/out/b_X.glb game/models/X.glb .001 .005`
- `snap()` 浮いた飾りを体によせる / `folds()` かくれた布をひだの色でうめる。`NOSW=1 python3 dk1.py` で剣なし(/tmp/ns.glb, 重なりを測る用)。`iro.py` 色の割合くらべ
- 新技: shadowStep / bladeWave / swordRain / abyssCut / darkCyclone (bosses.js)。動画: `bash dk_film.sh`
- ロゼリア(50層)を置きかえる。**OK 前に main へ出すなら kokai.sh で闇の騎士を外すこと**。OK 後は kokai.sh に `dknight.glb dknight2.glb` のコピーを足す
- 必殺のカメラは場の外の岩にかくれない様に上から見る (main.js czm)
- 次: 氷の女王 (icequeen1/2, iq2wing, iq2staff)

## 剣の振りをアストラルから写す (12/26 19:35) — OK 待ち, main には未公開
- ユーザー指示: 「骸骨王も闇の騎士もアストラルの剣の振り方参考にしてね」→ **これから作る剣のボスも同じ**
- `hakaru.py` (アストラル k1〜k4 を測る) → `utsusu.py` (ボスの骨へ写す) → `game/js/bsword.js` (自動生成, 手で直さない) → `brig.js` の SKEL2/DK1/DK2 が `...SW_○○, exact:EXA, spinV:820` で使う。w1/s1=k1, w1m/s1m=k2(右手のまま返す), spinW/spin=k3, w3/s3=k4(両手)
- 見る: `furi.py ボス 形態 角度 出力 [z]`, ならべる: `narabe.py`
- 骸骨王は公開ずみなので, OK が出たら brig.js / bsword.js も一緒に公開する。第1形態(爪)はそのまま

## 12/26 19:50 — 闇の騎士・アストラルの剣の振り・必殺カメラを main に公開した (ユーザー「はい」)
- 全ボスの技と画面25項目を 8130 で確認ずみ。上の「OK 待ち」は 2つとも済み
- 次: 氷の女王 (icequeen1/2, iq2wing, iq2staff) → 雷獣 → 堕天使長 → 魔王の影 → 迷宮の主

## 氷の女王 (12/26) — 60層, テンペスタと入れかえ。見せて OK 待ち, main には未公開
- モデル: `boss/iqc.py`(道具) + `boss/iq1.py`(両方, `IQ=2` で第2形態) + `boss/iq2/*.py`(第2形態の冠・光輪・そで・足・つばさ・杖)。`bash iqbuild.sh` で両方作って軽くする。`IQ=2 NOSW=1` はつばさと杖なし(くらべる用 b_iqns)
- くらべ: `iqcheck.py`(白い服用の重なりと色)。拡大: `ookiku.py`。姿勢: `shisei.py`。動画: `iq_film.sh`
- 動き: 第1 IQ1(魔法), 第2 IQ2(杖の振りは**エルフィン** e1〜e4 を `hakaru_elf.py`→`utsusu.py` で写した。横なぎは k3)
- 技: icicles / iceRoad / blizzard / snowOrbs / icePrison / wingStorm (bosses.js), fx: icicle, snow
- OK 後: kokai.sh に `icequeen1.glb icequeen2.glb` を足す
- 次: 雷獣 (raiju1/2) → 堕天使長 → 魔王の影 → 迷宮の主

## 12/26 20:50 — 氷の女王を main に公開した (ユーザー「OK」)
- 全ボスの技と画面25項目を 8130 で確認ずみ。上の「OK 待ち」は済み
- 次: 雷獣 (raiju1/2, 70層 = オルドと入れかえ) → 堕天使長 → 魔王の影 → 迷宮の主

## 素体（資料と同じ形）12/27
- 場所: `hikitsugi/boss/sotai/`（作業場所は /home/claude/sotai）
- 体: `karada3d.py`（資料の輪郭を1段ずつ読む）→ `mune.py`（胸の線合わせ）→ `tate.py 8`（立体にして影の輪郭で寸法を直す）
- 顔: `ten.py`（網の目の点）→ `ba.py`（カメラ計算）→ `sankaku.py`（目・耳・あごの点）→ `kao3d.py`（表面）→ `kao_b.py`（目・まゆ・口・耳・首）
- 仕上げ: `shiage.py`（組み立て・見比べ絵・ズレの数字）。描くのは `egaku.py`＋`ras.c`
- ユーザーの回転動画（味方・オーク・ボス全形態）と武器・翼の4方向の絵が届いている。b01/a01＝氷の女王 第1、b02＝第2、a02/a03＝雷獣、a04/a05＝堕天使長の第1/第3（第2は動画なし）、a06/a07＝魔王の影、a08〜a10＝迷宮の主
- 次: 素体のOKが出たら、動画に合わせて氷の女王に服と髪を着せる

## 氷の女王 作り直し 12/27（公開前・ユーザーのOK待ち）
- 素体を着せる共通の道具: `boss/kisotai.py`（class So。資料の素体を骨と大きさに合わせて置く。次の人の形のボスもこれを使う）。素体の書き出しは `sotai/kaku.py` → `sotai.pkl`
- 女王の部品: `boss/iq2/` の sotai / fuku / kegawa / kami / obi / suso / legs。組み立ては `iqbuild.sh`（顔は FB で軽量化から守る）
- 見比べ: `iqkurabe.py` → film/iq_kurabe1.png, 2.png（動画8方向と比べる）、`kaog.py 5 出力`（顔）
- 公開の注意: `kokai.sh` はまだOKの出ていない雷獣も一緒に出すので、そのまま使わない

## 2026-12-27 の追加（まだ main に出していない）
- 氷を本物っぽく: `game/js/ice.js` を `fx.js` `special.js` `cel.js`(女王の氷 r_iqG) で使う。見るのは `koori.py`。
- Q/E=スーパーアーマー(のけぞらない・ダメージ半分)、超必殺=無敵: `main.js` hurt()。測るのは `armor.py`。
- 強い技(元の威力12以上=KO)で吹き飛びダウン: 状態 `blow`、ポーズ blow/lie/rise(`motion.js`)。4秒に1回まで、起きるまで無敵。`down.py` `downn.py` `demo.py`。
- ゼヴ: 新しく使えるキャラ(クナイで戦う)として入れる。ユーザーの指示で「まだ作らなくていい」。技は未定。資料: refs/zev_4men.webp, zev_kunai.webp。
- 公開の時は、まだOKをもらっていない雷獣を入れないこと。
- 大技3つ: `game/js/oogi.js`(SECOND=追加, OUGI=奥義)。HP75/45/25%で1つずつ, あとは34〜42秒ごと。新しいボス(堕天使長・魔王の影・迷宮の主)に変える時は id を書きかえる。見る: `ougi.py` 撮る: `ougifilm.py`。
- ワールドエンド(最後のボス): `main.js` worldEnd/weStep。必ずHP1(死なない), そのあと約5秒ボスは動かない, MP75まで回復。確かめる: `wetest.py`。
- ステージ10個: `game/js/stage.js`。手本は Richika317/rogue-ascent の images/bg(golem, orc, boss_*)。見る: `stagev.py`。空と床は最初に1回だけ焼く。80/90/100層は次のボスに合わせた景色を先に入れてある。
- 勝利ポーズで足がバタバタするのを直した: `winrun.py`。


## 12/27 午後 (main 2c0c051 で公開ずみ)
- 公開した物: 背景10個, 大技3つずつ, ワールドエンド, ダウン, Q/E=スーパーアーマー, F技(fate.js: ボス×技×キャラ), エフェクト作り直し(fx.js), キャラの塗り(cel.js), 氷の女王の新しい体。
- 雷獣は未OKなので公開版から外してある。kokai.sh が sotosu.py を呼び 70層を オルド に戻す。OKが出たら sotosu.py を使わない形にし raiju1/2.glb を足す。
- シェーダーの pow() にマイナスを入れない(ふちに黒い点線が出た)。clamp/max を付ける。
- 確認の道具: alltech.py 8130 0 1 .. / zensou.py ポート OUT / fatet.py / fxv.py / kyara.py / ffilm.py
- 未確認: オンラインでの新しい大技・ダウン・F技, 実物のGPUでの重さ, スマホ実機。
- 次: 雷獣を見せて OK → 堕天使長 → 魔王の影 → 迷宮の主。ゼヴはまだ作らない。

## 12/27 15時 雷獣の作り直し・雷 (15:10 OK, main に公開ずみ)
- 雷獣 v2: boss/rj2.py + rj/head2, fur2, kin2(kin1b/kin2b)。STEP=1 体と顔だけ / 2 毛まで / 9 全部。絵の横2枚は真横でなく約62度。前の作りは boss/rj_old。
- 組み立て: RJ=1|2 python3 rj2.py → lod/karuku.mjs (C8=1 C=.03 .001 .005)。確認: rjc.py(重なり) rjz.py(大写し) rjv.py(回転動画) rjn.py(動きの数字) rjg.py(ゲーム内のポーズ)
- 雷: game/js/thunder.js (bolt/zap/crawl/volt)。FXN に zap を追加ずみ。
- kokai.sh は雷獣入りになった(sotosu.py はもう使わない)。次は堕天使長。

## 12/27 15時半 堕天使長 (80層, 作りかけ)
- boss/an1.py (AN=1|2|3, STEP=1 素体と顔だけ)。女王の素体(kisotai.py)を3形態それぞれの寸法で置いた。重ねる道具 boss/anc.py。
- 次: 顔(目の光・あご) → 髪 → 服と金具(第1=黒と赤, 第2=白と紫, 第3=黒白+光輪) → 翼(第3は白と黒の片翼ずつ) → 第3の大剣 → 動き(剣はアストラル参考) → ずれチェック5回 → 動画 → OK → 公開。
- 回転動画は a04=第1, a05=第3 だけ。第2は4面図だけ。

## 2026-12-27 夜の追加
- エフェクトは全部 `game/js/hikari.js` に作り直し(模様の画像を1回だけ作って使い回す・材質は使い回す `hm()`・`fx.warm` で先に描く)。見本帳: `fxsheet.py OUT 名前|all`、戦いのようす: `senjou.py`。合格の見本=氷(ice.js)と雷(thunder.js)。
- ワープする敵は `A.blink` → `fx.warp(消える所, 出る所)`。出る所に先に魔法陣。
- 胸の形は `boss/an1.py` の `mune_`(水風船: 上なだらか・下がまるい)。人型の女性ボスはこれを使う。
- **全部の敵を作り終わったら**: 攻撃は激しいまま、人間がギリギリ対処できるくらい(目標キングダムハーツ)に調整する。
- 堕天使長は公開のOK待ち。OKなら kokai.sh のモデル一覧に angel1〜3 を足す。

## 12/28 1時 UI・ゲージ・堕天使長の胸
- UI: `game/index.html` の `<style id="hud2">` と main.js の hud()。スキルはキーボードと同じ並び(左上R 右上C 左下Q 右下E)。「使える！」の文字は入れない(ユーザー指示)。アイコンとふちは `boss/ic3.html`+`ic3.py`(シェーダーで描く) → `game/img/sk_*.webp`。
- ゲージは `game/js/gauge.js` (白く光る→赤くひび→割れて飛びちる)。ボスのバーと自分の丸ゲージ。
- たまった時: はじける光・まわる輪・音(ready/ult)。必殺は体からも光。
- 回避: 連打できる。無敵は 1回目.17秒 / 続けて出すと.10秒。
- 堕天使長: `boss/an/mune_kaz.py` (hisi_=ひし形の宝石, hak_=葉の彫金, yabu_=破れたふち)。胸のまん中の黒い点は dogu.py でならした。
- 公開はまだ(OK待ち)。kokai.sh に angel1〜3, js/gauge.js, js/hikari.js, img/sk_*.webp, img/fc_*.webp を入れること。
- 「原作」＝ローグアセント(Richika317/rogue-ascent、/home/claude/richika317/rogue-ascent)。キングダムハーツの事ではない。原作にある場面の音は原作の音(boss/oto_genon)、ゲージの砕け方も原作の stage/gauges.js と同じ。
- 音: `boss/oto.py`。計算で作った金属音(metal)は「最悪すぎる」と言われたので使わない。つづけて鳴る音は audio.js の GAP でおさえる(「かかかか」対策)。
- エルフィンの火力はアストラルより少し低いくらい(12/28)。フロストバインドは原作どおりダメージなし。測る: /tmp/dps.py → hikitsugi/dps.py
- 12/28 11時: フロストバインドにダメージ(10倍率、凍らない時も入る)、エルフィンは hero.pw=.9(攻撃力1割減)。上の「ダメージなし」は古い。
- 足音: main.js の feet()/footsteps()。足の骨が地面についた瞬間に鳴る。fth=重い fta=鎧 ftp=獣 step=自分。浮くボス(hov)は鳴らない。
- 12/28 12時: エルフィンの攻撃音は魔法の録音だけ(mr=出す mh=当たる、0炎1氷2雷3風、風は3種類)。凍結=大きな氷塊(ice.js iceBlock)+うすい青、麻痺=体中の電気+黄色の点滅。main.js の ailFx()。色と印は原作の efrz / rim-par / icons と同じ。flash の値がマイナスの時は状態異常の色になる(cel.js)。
