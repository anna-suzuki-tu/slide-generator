# Slide Framework Reference

Python `slide_framework.py` のスライド生成メソッド一覧。  

## 全メソッド一覧

---

### 1. title_slide(...)  ★引数追加

**用途**  
表紙スライド

**引数**

- `title_lines` — list of str
- `subtitle` — str
- `affiliation` — str
- `name` — str
- `meeting=None` — 会議名
- `date_text=None` — 日付
- `group_label=None` — 右上に表示するグループ名（例: "環境エネルギーグループ"）

**向いている内容**

- 発表タイトル、学会名、所属、氏名、日付、グループ名

---

### 2. profile_slide(...)

**用途**  
自己紹介・研究背景導入

**引数**

- `title`
- `profile_lines`
- `keyword_box_text`
- `image_path=None`
- `page_no=None`

**特徴**

- 左：本文カード、下：強調ボックス、右：画像

---

### 3. one_column_cards_slide(...)

**用途**  
1カラム箇条書き説明

**引数**

- `title`
- `subtitle`
- `bullet_lines`
- `message_text`
- `image_path=None`
- `page_no=None`

**向いている内容**

- 背景、課題、研究概要、社会的文脈

---

### 4. transition_slide(...)

**用途**  
話題転換・対比

**引数**

- `title`
- `subtitle`
- `left_text`
- `right_text`
- `bottom_message`
- `page_no=None`

**特徴**

- ダーク背景、左右に円、中央に転換ラベル＋矢印

**向いている内容**

- 科学的正しさ → 社会的納得、物理 → 意思決定

---

### 5. topicchange_slide(...)

**用途**  
章タイトル・セクション区切り

**引数**

- `title`
- `bullet_lines`
- `page_no=None`

**特徴**

- 暖色（TOPIC_BG）背景、中央に大カード＋箇条書き

---

### 6. workflow_slide(...)  ★複数行対応

**用途**  
Input → 処理フロー → Output のプロセス図

**引数**

- `title`
- `subtitle`
- `left_top_label` — Input ラベル
- `left_top_body` ★ — 複数行対応（`\n` 区切り）
- `right_top_label` — Output ラベル
- `right_top_body` ★ — 複数行対応（`\n` 区切り）
- `left_bottom` — 下段フロー 左
- `center_bottom` — 下段フロー 中央
- `right_bottom` — 下段フロー 右
- `reference_text=""` — 参考文献
- `page_no=None`

**向いている内容**

- 入力 → 推論 → 出力、データ → モデル → 意思決定

---

### 7. two_column_cards_slide(...)  ★引数追加

**用途**  
2項比較

**引数**

- `title`
- `subtitle`
- `left_title`
- `left_body` — `\n` 区切りで複数行
- `right_title`
- `right_body` — `\n` 区切りで複数行
- `bottom_message=None`
- `page_no=None`
- `reference_text=None` f— 右下に参考文献を表示

**向いている内容**

- 従来法 vs 提案法、計算時間 vs 使用メモリ、温度予測 vs 温度分布

---

### 8. three_column_cards_slide(...)

**用途**  
3要素の横並び比較・整理

**引数**

- `title`
- `subtitle`
- `card1_title` / `card1_body`
- `card2_title` / `card2_body`
- `card3_title` / `card3_body`
- `bottom_message=None`
- `page_no=None`

**向いている内容**

- 研究の3本柱、2024 / 2025 / 2026 の進化、3種類の機能

---

### 9. conclusion_slide(...)

**用途**  
まとめスライド

**引数**

- `title`
- `main_message`
- `left_title` / `left_body_lines` / `left_footer`
- `right_title` / `right_body_lines` / `right_footer`
- `bottom_message`
- `page_no=None`

**特徴**

- ダーク背景、中央メッセージ、左右カード、下部メッセージ

---

### 10. comparison_slide(...)  ★新規

**用途**  
従来手法 vs 本手法の対比（縦長パネル）

**引数**

- `title`
- `subtitle`
- `left_title` — 左パネルのタイトル（例: "従来アプローチ"）
- `left_items` — list of str（各行テキスト）
- `right_title` — 右パネルのタイトル（例: "本手法"）
- `right_items` — list of str
- `center_image_path=None` — 右端補足画像（任意）
- `bottom_message=None`
- `reference_text=None`
- `page_no=None`

**特徴**

- 左パネル（灰色上バー）＋矢印＋右パネル（青色上バー）
- 各パネルに複数行テキスト（word_wrap対応）

**向いている内容**

- 従来アプローチ vs 本手法、精密化戦略 vs 本質抽出戦略

---

### 11. overview_image_slide(...)  ★新規

**用途**  
全体像・アジェンダ（番号付きリスト＋右側画像）

**引数**

- `title`
- `numbered_items` — list of `(番号ラベル str, 説明 str or list[str])`
- `image_paths=None` — list of str（最大3枚、縦並び）
- `page_no=None`

**特徴**

- 左：番号バッジ＋テキスト行（最大5項目）
- 右：画像最大3枚を縦割り配置

**向いている内容**

- 2025年度成果の全体像、発表のアジェンダ

---

### 12. detail_comparison_slide(...)  ★新規

**用途**  
IO上段＋詳細左右比較の複合レイアウト

**引数**

- `title`
- `subtitle`
- `input_label` / `input_body` — 左上IOカード
- `output_label` / `output_body` — 右上IOカード
- `left_label` — 比較左カラムのラベル（例: "これまで  RML"）
- `left_body_lines` — list of str
- `right_label` — 比較右カラムのラベル（例: "今年度着手  REMC"）
- `right_body_lines` — list of str
- `bottom_message=None`
- `reference_text=None`
- `page_no=None`

**特徴**

- 上段：Input/Outputカード＋矢印
- 下段：左右カラム比較パネル（中央区切り線）
- 左ラベルは灰色バッジ、右ラベルは青色バッジ

**向いている内容**

- 逆解析手法の比較（RML vs REMC）
- ベースライン手法 → 提案手法の詳細比較

---

### 13. three_column_vertical_slide(...)  ★新規

**用途**  
縦長3カード＋右端画像の統合計画スライド

**引数**

- `title`
- `subtitle`
- `col1_title` / `col1_lines` — list of str
- `col2_title` / `col2_lines` — list of str
- `col3_title` / `col3_lines` — list of str
- `image_path=None` — 右端補足画像（任意）
- `bottom_message=None`
- `reference_text=None`
- `page_no=None`

**特徴**

- 3カラムとも縦に伸びた大カード（card_h = Inches(4.80)）
- 各カードに複数行テキスト（word_wrap対応）
- 右端に画像を添付可

**向いている内容**

- 2026年度計画（構造 → 物理 → 社会の統合）
- 3つの柱をテキスト量多めで解説するスライド

---

## 保存メソッド

```python
fw.save("filename.pptx")
```

---

## 実務での使い分け

| 用途 | メソッド |
|---|---|
| 表紙 | `title_slide` |
| 背景・課題・社会文脈 | `one_column_cards_slide` |
| 章切替 | `topicchange_slide` / `transition_slide` |
| 研究フロー・IO | `workflow_slide` |
| 2項比較（数値・結果） | `two_column_cards_slide` |
| 従来 vs 本手法（縦長詳細） | `comparison_slide` ★ |
| 3本柱・時系列 | `three_column_cards_slide` |
| 縦長3柱（テキスト多め） | `three_column_vertical_slide` ★ |
| 全体像・アジェンダ | `overview_image_slide` ★ |
| 手法の詳細比較（IO付き） | `detail_comparison_slide` ★ |
| まとめ | `conclusion_slide` |
