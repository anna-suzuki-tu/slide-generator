# Slide Generator — 学生用ガイド

Claude Code に発表内容を伝えるだけで、PowerPointスライドを自動生成するツールです。
Claude が `build_slides.py` を生成・実行し、`.pptx` を出力します。

**v2.0**：デザイン全面刷新（アイスブルー基調・角丸カード＋ソフトシャドウ）、
レイアウト17パターン、日英4言語モード、文字の自動折返し・縮小に対応しました。

---

## 🔰 最初にやること（一度だけ）

### ① リポジトリをFork

GitHub画面右上の **「Fork」** ボタンを押す

### ② 自分のPCにダウンロード

```bash
git clone 自分のリポジトリURL
cd slide-generator
```

### ③ 依存ライブラリをインストール

```bash
pip install python-pptx pillow
```

### ④ 自分用のブランチを作る

```bash
git checkout -b student/自分の名前
# 例: git checkout -b student/suzuki
```

**スキルのインストールは不要です。**
このリポジトリには `.claude/skills/suzuki-slide-builder/` が含まれており、
リポジトリ内で Claude Code を起動すると自動で有効になります。

> 補足：claude.ai（Web版）で使いたい場合のみ、`suzuki-slide-builder.skill`
> をチャットの Skills 設定からアップロードしてください。

---

## 🤖 スライドを生成する

### チャットで4項目を伝えるだけ

```
スライドを作って。
タイトル：逆解析手法の比較
聴衆：研究室メンバー（ゼミ）
時間：10分
内容：RMLとREMCを比較し、不確実性の扱いを検討した。
      結論は「多峰が疑われるときはREMC」。
```

Claude が `build_slides.py` を生成・実行して `.pptx` を出力します。

出力先：`output/*.pptx`

### 使いたい図がある場合

`images/` フォルダに png/jpg を入れて、チャットで一言添えるだけ：

```
images/result_fig.png を結果のスライドで使って
```

### 言語モード（任意・聴衆から自動推定されます）

| モード | 使う場面 |
|---|---|
| `ja` | 研究室内・国内一般向け（日本語のみ） |
| `ja-en` | 国内学会・Lab Forum（日本語中心・英語補助） |
| `en-ja` | 留学生混在のゼミ（英語中心・日本語補助） |
| `en` | 国際学会（英語のみ） |

### 修正したい場合

チャットで追加指示を出すか、生成された `build_slides.py` を直接編集して再実行：

```bash
python build_slides.py
```

使えるレイアウト（17パターン）の一覧は `docs/slide_framework_reference.md` を参照してください。
全パターンの見た目は `build_slides.py`（サンプルデッキ）を実行すると確認できます。

---

## ✍️ 良いスライドのための3原則（Claude は自動で守ります）

1. **タイトルは主張文**：「背景」ではなく「地下は直接見えない — だから逆解析が要る」
2. **下部の帯（takeaway）は橋渡し**：タイトルの言い換えではなく「次にどうする」を書く
3. **改行・文字サイズは触らない**：はみ出し・折返しは framework が自動調整

---

## 💾 変更を保存する（Git）

```bash
git add .
git commit -m "スライド更新"
git push
```

---

## ⚠️ やってはいけないこと

- `main` ブランチで直接作業しない
- ファイル名に `final`, `final2` などをつけない
- `output/` の中身はGitに入れない（`.gitignore` で除外済み）
- `slide_framework.py` を直接編集しない（デザイン変更の要望は鈴木まで）

---

## 🆘 困ったとき

```bash
git status        # 現在の状態を確認
git diff          # 変更内容を確認
git stash         # 変更を一時退避
```

| エラー | 対処 |
|---|---|
| `ModuleNotFoundError: PIL` | `pip install pillow` |
| `TypeError: unexpected keyword argument` | 旧v1のメソッド名を使っている → `docs/slide_framework_reference.md` の v1→v2 対応表を参照 |

---

## Project Structure

```
slide-generator/
├── build_slides.py              # スライド生成スクリプト（ここを編集する）
├── slide_framework.py           # スライド生成ロジック v2（触らない）
├── .claude/skills/              # Claude Code 用スキル（clone するだけで有効）
├── suzuki-slide-builder.skill   # claude.ai（Web版）用の配布パッケージ
├── images/                      # 使用画像（自分の図はここへ）
│   └── png/                     # アイコン集（iconmonstr 65種）
├── output/                      # 生成ファイル（Git管理外）
├── docs/
│   └── slide_framework_reference.md  # 17パターンのAPI一覧
└── README.md
```

---

## Version

- **v2.0.0 — デザイン全面刷新**（2026.7）
  - SLIDE.md（エンジニアリング協会スタイル）準拠：アイスブルー背景・白カード角丸12px＋ソフトシャドウ・ゴールドアクセント
  - レイアウトを17パターンに一新（cover / section / agenda / key_message / numbered_cards / icon_list / two_column / before_after / problem_solution / steps_horizontal / steps_vertical / cards_3 / cards_2x2 / figure_text / table_compare / kpi_3 / profile / closing）
  - 日英4言語モード（`SlideFramework(lang=...)`）
  - 文字の自動折返し・自動縮小（手動改行が不要に）、ページ番号「N / 総数」自動
  - `.claude/skills/` 同梱によりスキルのインストール作業が不要に
- v0.1.1 — .skill の追加で、Claude からの指示出しを可能とした
- v0.1.0 — 初期デモ版
