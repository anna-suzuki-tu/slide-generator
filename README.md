# Slide Generator（学生用ガイド）

このツールは、Pythonを使ってPowerPointスライドを自動生成するためのテンプレートです。

## Features
=======
---

# 🔰 まずこれだけやればOK（3ステップ）
>>>>>>> 851094a (README編集)

## ① このリポジトリをコピー（Fork）

GitHub画面右上の「Fork」ボタンを押す

<<<<<<< HEAD
## Project Structure

```text
.
├── build_slides.py        # スライド生成スクリプト（エントリーポイント）
├── slide_framework.py     # スライド生成ロジック
├── images/                # 使用画像
├── output/                # 生成ファイル（git管理外）
├── docs/                  # 詳細ドキュメント
│   └── slide_framework_reference.md
└── README.md
```

## Usage

```bash
python build_slides.py
```

## Output

- 生成されたスライドは以下に保存されます：
```
output/demo_deck.pptx
```

## Customization

スライド内容は build_slides.py を編集することで変更できます。
=======
---

## ② 自分のPCにダウンロード

```bash
git clone 自分のリポジトリURL
cd slide-generator
```
## ③ スライドを生成
```python build_slides.py```

## ④ 出力ファイル
```output/demo_deck.pptx```

## ✏️ スライド内容の変更方法
>>>>>>> 851094a (README編集)

編集するファイル：
```build_slides.py```
例：
```
<<<<<<< HEAD
title = "Complex Systems Design"
subtitle = "Demo Presentation"
```

## Notes
- output/ 配下のファイルは .gitignore により管理対象外です
- キャッシュファイル（__pycache__ など）も除外されています

## Documentation
- スライド生成メソッドの詳細は以下を参照：
```
docs/slide_framework_reference.md
```

## Version
•v0.1.0 — 初期デモ版
=======
title = "自分の発表タイトル"
subtitle = "サブタイトル"
```
## 💾 保存（Git）

変更したら必ず保存する
```
git add .
git commit -m "スライド更新"
git push
```
## ⚠️ やってはいけないこと
- main ブランチで直接作業しない
- ファイル名を増やさない（final, final2 など禁止）
- outputフォルダの中身はGitに入れない

## 🧭 自分用の作業場所を作る

最初に1回だけ実行：
```
git checkout -b student/自分の名前
```
例：
```
git checkout -b student/suzuki
```
## 🆘 困ったとき

状態確認：
```
git status
```

## 📌 最低限の流れまとめ
```
git clone ...
cd slide-generator
git checkout -b student/自分の名前

python build_slides.py
```
→ 編集
```
git add .
git commit -m "更新"
git push
```

