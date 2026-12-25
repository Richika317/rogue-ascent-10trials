# ローグアセント 10の試練

3D・1対1のボス連戦アクション。アストラル(剣)かエルフィン(杖)で、塔の10体のボスに挑みます。最大8人のマルチにも対応。

**遊ぶ: https://richika317.github.io/rogue-ascent-10trials/**

このリポジトリの `main` が、そのまま遊べるページになります(GitHub Pages)。更新は `main` に入れるだけです。

## 中身

| 場所 | 内容 |
|---|---|
| `index.html` | 画面とメニュー |
| `js/main.js` | ゲーム本体 |
| `js/rig.js` `js/motion.js` `js/special.js` | 体の動き・剣の振り・技 |
| `js/cape.js` | マント・スカートの揺れ |
| `js/bosses.js` | ボス |
| `js/net.js` `js/fbroom.js` | マルチの通信 |
| `js/fbconfig.js` | 通信先 (「ローグ・アセント オンライン」と同じ Firebase の `live/t10_…`) |
| `models/` `img/` `audio/` | 3Dモデル・画像・音 |
| `tools/` | モーションやボスを作るときに使ったスクリプト (ゲームには不要。作業場所の置き場に合わせた書き方なので、そのままでは動きません) |

## 手元で動かす

```
python3 -m http.server 8000
```

`http://localhost:8000/` を開きます。ファイルを直接開いても動きません。
