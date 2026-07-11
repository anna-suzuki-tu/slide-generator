# slide_framework.py v2 — API リファレンス

全メソッド共通：
- `title` はスライドの主張文、`lead` は位置づけの一行（省略可 `None`）
- `takeaway` は下部帯（省略可）。**タイトルの言い換え禁止**、橋渡しか So What を書く
- ページ番号・文字縮小・折返し・画像のアスペクト比は自動。改行を手で入れない
- 本文中 `**強調**` → Accent 色＋太字

```python
fw = SlideFramework(lang="ja")   # "ja" / "ja-en" / "en-ja" / "en"
fw.save("output/deck.pptx")      # 保存時にページ番号「N / 総数」が確定
```

---

## 1. cover — 表紙

```python
fw.cover(
    title="論文は、書き上げて初めて研究になる",   # str or list[str]（複数行）
    subtitle="Writing Papers — From Draft to the World",  # 任意
    event="SUZUKI LAB FORUM",       # 最上部・字間広め表示（任意）
    affiliation="東北大学 流体科学研究所",  # 任意
    name="鈴木 杏奈",                # 任意
    date="2026.7.9",                # 任意
)
```

## 2. section — 章扉（背景に薄い巨大数字）

```python
fw.section(1, "最大の敵は、完璧主義",
           "Draft Mindset — 苦しさの正体を知り、生成と編集を分ける")  # subtitle任意
```

## 3. agenda — 目次＋本日の問い

```python
fw.agenda(
    items=[("第1幕　書く", "Draft mindset"),   # (項目, 右端の補足) or str
           "第2幕　整える"],
    question="60分後、投稿する自分が見えているか？",  # 任意。下部ゴールドカード
    title="本日の流れ", lead=None,              # 既定値あり
)
```

## 4. key_message — 1文強調

```python
fw.key_message(
    "スラスラ書けるなら、それは新しくない",
    supplement="Struggling is a marker of novelty — 補足や出典（任意）",
)
```

## 5. numbered_cards — 番号付き横長カード（主力・最大5件）

```python
fw.numbered_cards(
    "根性ではなく、症状に合った介入を", "Tactical fixes",
    items=[("白紙の不安", "フリーライティング10分"),   # (見出し, 本文)
           ("勢いの低下", None)],                     # 本文None可（見出しのみ大きく）
    takeaway="次：〜〜",       # 任意
    accent_last=False,        # True: 最終項目を「+」ゴールドに
)
```

## 6. icon_list — アイコンチップ付きリスト（最大4件）

```python
fw.icon_list(
    "著者資格には、4つの条件すべてが要る", "ICMJE",
    items=[(img("iconmonstr-pencil-15.png"), "見出し", "本文"),
           ("B4", "見出し", "本文")],   # icon: PNGパス or 1〜2文字
    takeaway=None,
)
# チップ色は Primary → Secondary → Gold の順で自動循環
```

## 7. two_column — 2カラム箇条書き（並置）

```python
fw.two_column(
    "書く脳と直す脳は、同時に動かない", "Multi-stage drafting",
    ("初稿（生成）", ["項目1", "項目2", "項目3"]),   # (見出し, list[str])
    ("推敲（編集）", ["項目1", "項目2"]),
    takeaway=None,
)
```

## 8. before_after — Before（✕）→ After（✓）

```python
fw.before_after(
    "主張を強くする「型」を、鈴木研は言語化した", "Writing Paper Skills",
    before_items=["「Xを観察した」と書いてしまう"],
    after_items=["「Xを**初めて可能にした**」と言い切る"],
    before_label="Before", after_label="After",   # 既定値あり
    takeaway=None,
)
```

## 9. problem_solution — 課題（✕）→ 解決策（✓）

```python
fw.problem_solution(
    "AIは著者になれない ― 責任を負えないから", "Accountability",
    problem_items=["リスク1", "リスク2"],
    solution_items=["対策1", "対策2"],
    problem_label="課題", solution_label="解決策",  # 既定値あり
    takeaway=None,
)
```

## 10. steps_horizontal — 横フロー（3〜5段）

```python
fw.steps_horizontal(
    "投稿から掲載まで、平均して数ヶ月の対話", "After you click submit",
    steps=[("投稿", "エディター判断"),      # (ラベル, 本文)
           ("査読", "1〜3ヶ月"),
           ("判定", "Accept〜Reject")],
    takeaway=None,
)
```

## 11. steps_vertical — 縦フロー（3〜5段・最終段強調）

```python
fw.steps_vertical(
    "12月投稿なら、10月にFigures確定", "Count backwards",
    steps=[("今（7月）", "主張1文を磨く"),                 # (ラベル, str)
           ("12月", ("投稿", "Submission — 完了"))],      # 本文は (見出し, 補足) も可
    accent_last=True,    # 最終段をゴールドに（既定 True）
    takeaway=None,
)
```

## 12. cards_3 — 3カラムアイコンカード

```python
fw.cards_3(
    "あなたの次の一歩は、これ", "One action per stage",
    cards=[("B4", "主張を1文で書く", "本文"),     # (icon, 見出し, 本文)
           ("M・D", "自己診断する", "本文"),
           ("PD", "型を更新する", "本文")],
    takeaway=None,
)
```

## 13. cards_2x2 — 2×2グリッド

```python
fw.cards_2x2(
    "信頼・論理・好奇心・時宜の4軸で語る", "Ethos, Logos, Pathos, Kairos",
    cards=[("Ethos（信頼）", "本文"), ("Logos（論理）", "本文"),
           ("Pathos（好奇心）", "本文"), ("Kairos（時宜）", "本文")],  # 4件
    takeaway=None,
)
```

## 14. figure_text — 図＋箇条書き

```python
fw.figure_text(
    "データも論文の一部として審査される時代", "Open science",
    image_path=img("figure.png"),
    points=[("FAIR原則", "本文"), ...],   # (見出し, 本文) or list[str]
    caption="図の出典（任意・図カード内下部）",
    image_right=False,     # True で図を右に
    image_frac=0.44,       # 図カードの幅比 0.35〜0.55
    takeaway=None,
)
```

## 15. table_compare — 比較表

```python
fw.table_compare(
    "自分の文章でも、コピペは自己盗用になる", "Text recycling",
    col_headers=["セクション", "再利用", "条件"],     # 先頭は行ラベル列
    rows=[["Methods", "○", "出典を引用すれば一般的"],
          ["Results", "✕", "二重出版にあたる"]],
    highlight_col=1,       # 強調列（1始まり・任意）
    takeaway=None,
)
# セル値 ○/✓/◎ → Primary色、✕ → グレー、△ → ゴールドに自動着色
```

## 16. kpi_3 — 大数字3つ

```python
fw.kpi_3(
    "60分後、投稿までの全工程が映像になる", "Today's goal",
    kpis=[("4幕", "今日の構成", "補足"),      # (値, 指標名, 補足)
          ("5ヶ月", "投稿まで", "補足"),
          ("1文", "今週やること", "補足")],
    takeaway=None,
)
```

## 17a. profile — 自己紹介

```python
fw.profile(
    "鈴木 杏奈｜地下と社会、2つの見えない構造を読む",
    image_path=img("photo.png"),                    # 任意（白カード内に配置）
    rows=[("所属", "東北大学 流体科学研究所 准教授"),  # (ラベル, 値)
          ("専門", "地熱工学・TDA・合意形成")],
    keywords=["地熱", "TDA", "不確実性"],            # Primaryティントのタグ
)
```

## 17b. closing — 締め

```python
fw.closing(
    "さあ、書き始めよう",                       # 中央大きく
    sub="本日の問いへの答えをここに書く",         # 任意
    contact="質問はいつでも：Lab Forum / 個別",   # Primaryのピル（任意）
)
```

---

## v1 → v2 対応表（旧APIからの移行）

| v1（廃止） | v2 |
|---|---|
| `title_slide` | `cover` |
| `topicchange_slide` / `transition_slide` | `section`（転換の強調は `key_message`） |
| `one_column_cards_slide` | `numbered_cards` / `icon_list` / `key_message` に分解 |
| `two_column_cards_slide` | `two_column` |
| `comparison_slide` | `before_after` / `problem_solution` |
| `workflow_slide` | `steps_horizontal` |
| `three_column_cards_slide` / `three_column_vertical_slide` | `cards_3` |
| `detail_comparison_slide` | `table_compare` / `two_column` |
| `overview_image_slide` | `agenda` / `figure_text` |
| `conclusion_slide` | `cards_3` + `closing` |
| `profile_slide` | `profile` |
