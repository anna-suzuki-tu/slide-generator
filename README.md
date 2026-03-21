# Slide Generator (Demo)

Pythonでスライド（PowerPoint）を自動生成するシンプルなフレームワーク。

本リポジトリは、特定の研究内容に依存しない**デモ版**として構成されています。

---

## Features

- スライドのレイアウトをコードで生成
- タイトル・比較・ワークフローなど複数テンプレート対応
- 再利用可能な構造（framework + content 分離）
- デモ用スライドを簡単に出力可能

---

## Project Structure

├── build_slides.py        # スライド生成スクリプト（エントリーポイント）
├── slide_framework.py     # スライド生成ロジック
├── images/                # 使用画像
├── output/                # 生成ファイル（git管理外）
├── docs/                  # 詳細ドキュメント
│   └── slide_framework_reference.md
└── README.md

---

## Usage

```bash
python build_slides.py
```

---

## Output

生成されたスライドは以下に保存されます：
output/demo_deck.pptx

---

## Customization

スライド内容は build_slides.py を編集することで変更できます。

例：

title = "Complex Systems Design"
subtitle = "Demo Presentation"

---

## Notes
	•	output/ 配下のファイルは .gitignore により管理対象外です
	•	キャッシュファイル（__pycache__ など）も除外されています

---

## Documentation

スライド生成メソッドの詳細は以下を参照：
docs/slide_framework_reference.md

---

## Version
	•	v0.1.0 — 初期デモ版
