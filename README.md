# Slide Generator — 学生用ガイド

Claude Code に発表内容を伝えるだけで、PowerPointスライドを自動生成するツールです。  
Claude が `build_slides.py` を生成・実行し、`.pptx` を出力します。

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
pip install python-pptx
```

### ④ 自分用のブランチを作る

```bash
git checkout -b student/自分の名前
# 例: git checkout -b student/suzuki
```

---

## 🤖 スライドを生成する

### ① スキルをインストール（一度だけ）

```bash
claude skill install suzuki-slide-builder.skill
```

### ② チャットで発表内容を伝えるだけ

```
10分のゼミ発表のスライドを作って。
タイトル「逆解析手法の比較」、聴衆は研究室メンバー、
概要：RMLとREMCを比較し、不確実性の扱いを検討した。
```

Claude が `build_slides.py` を生成・実行して `.pptx` を出力します。

出力先：`output/demo_deck.pptx`

### ③ 修正したい場合

チャットで追加指示を出すか、生成された `build_slides.py` を直接編集して再実行：

```bash
python build_slides.py
```

使えるレイアウトの一覧は `docs/slide_framework_reference.md` を参照してください。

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

---

## 🆘 困ったとき

```bash
git status        # 現在の状態を確認
git diff          # 変更内容を確認
git stash         # 変更を一時退避
```

---

## Project Structure

```
slide-generator/
├── build_slides.py              # スライド生成スクリプト（ここを編集する）
├── slide_framework.py           # スライド生成ロジック（触らない）
├── suzuki-slide-builder.skill   # Claude Code 用スキル
├── images/                      # 使用画像
├── output/                      # 生成ファイル（Git管理外）
├── docs/
│   └── slide_framework_reference.md  # レイアウト一覧
└── README.md
```

---

## Notes

- `output/` は `.gitignore` により Git 管理対象外です
- `__pycache__/` も除外されています
- `slide_framework.py` は直接編集しないでください

---

## Version

- v0.1.1 — .skill の追加で、Claude からの指示出しを可能とした
- v0.1.0 — 初期デモ版
