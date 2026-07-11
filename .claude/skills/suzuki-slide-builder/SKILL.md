---
name: suzuki-slide-builder
description: >
  Pythonスクリプト（build_slides.py）を生成・実行してPowerPoint(.pptx)スライドを自動作成するスキル。
  ユーザーが発表タイトル・聴衆・発表時間・概要を伝えるだけで、slide_framework.py（v2）の17パターンから
  適切なレイアウトを選択し、build_slides.py を丸ごと生成して実行し、.pptxファイルを出力する。
  「スライドを作って」「発表資料を生成して」「pptxにして」「build_slides.py を書いて」
  「スライド構成を考えて」「プレゼン資料を自動生成」といったフレーズが含まれる場合は必ずこのスキルを使うこと。
  既存の build_slides.py を受け取って改善・修正する場合にも使用する。
---

# Suzuki Slide Builder（v2）

`slide_framework.py` v2 + `build_slides.py` によるスライド自動生成スキル。
デザインは SLIDE.md（20260703エンジニアリング協会スタイル）を framework に焼き込み済み。
**Claude が書くのは build_slides.py の内容（構成と文言）だけ**。色・余白・影・フォント・
文字の自動縮小・ページ番号は framework が保証するため、コード側で調整しない。

---

## デザイン原則（framework が自動で守る — 変更しない）

- アイスブルー背景 #E7F2F6・フラット単色。カードは白・角丸12px・薄い影
- 見出し左に Primary（#207A91）の縦バー。ページ番号は右下「N / 総数」
- Accent（ゴールド #C6A44A）は強調したい数値・キーワードのみ
- フォント：ヒラギノ角ゴ W8（見出し）/ W6（小見出し）/ W4（本文）。
  en 系モードでは欧文のみ Avenir Next に自動切替
- 本文中の `**テキスト**` は Accent 色＋太字になる（1スライド1箇所まで）

---

## 言語モード（4種）— framework は1つ、`lang` 引数で切り替える

**4種類の framework を用意しない。** pptx は内部で欧文フォント（a:latin）と
日本語フォント（a:ea）を別々に持つため、1つの framework で日英混在を正しく描画できる。
言語で変わるのは「どのスロットにどちらの言語を書くか」という文言設計ルールだけ。

```python
fw = SlideFramework(lang="ja-en")   # ja / ja-en / en-ja / en
```

| モード | 使う場面 | タイトル | リード文 | 本文 | takeaway |
|---|---|---|---|---|---|
| `ja` | 研究室内・国内一般向け | 日本語の主張文 | 日本語 | 日本語 | 日本語 |
| `ja-en` | 国内学会・Lab Forum | 日本語の主張文 | **英語**（位置づけを英語一行で） | 日本語 | 日本語 |
| `en-ja` | 留学生混在のゼミ・国内国際会議 | 英語の主張文 | **日本語**（補助訳） | 英語 | 英語 |
| `en` | 国際学会・海外講演 | 英語の主張文 | 英語 | 英語 | 英語 |

- 迷ったら：聴衆に日本語非話者が1人でもいれば `en-ja`、全員日本語なら `ja-en`
- 固有名詞・専門用語（Paper card, Major revision 等）はどのモードでも原語のまま
- `en` 系では主張文タイトルも「動詞で言い切る」形に（例：*Struggling marks novelty*）

---

## 文言設計ルール（最重要 — スライドの質はここで決まる）

### タイトル＝主張文
- トピック名ではなく言い切りの一文。「背景」「手法」等のラベル型は禁止
- 良い例：「書く脳と直す脳は、同時に動かない」「12月投稿なら、10月にFigures確定」
- **28字以内**を目安に（超えると自動縮小されるが、切り詰めた方が強い）

### リード文（lead）＝位置づけ
- そのスライドが発表全体のどこに当たるかを一行で。**45字以内**
- 例：`"Multi-stage drafting — Perfect Draft Syndrome の回避"`

### takeaway ＝ 橋渡し（タイトルの言い換え禁止）
話の流れを「左上（主張）→ 中央（根拠）→ 下（含意）」で完結させ、
視線が最後にタイトルへ戻らないようにするための帯。次のいずれかを書く：
1. **次のスライドへの橋渡し**：「次：この処方箋を仕組みにしたのが Writing Paper Skills」
2. **So What（一段抽象化した含意・行動）**：「カレンダーに書く時間と直す時間を別の枠で入れる」

悪い例（禁止）：タイトル「根性ではなく、症状に合った介入を」→ takeaway「症状を見極め、処方箋を変える」（同じ内容の言い換え）
- **32字以内**。省略も可（毎枚に付けない。3枚に2枚程度）

### 文字数上限（スロット別・全角換算の目安）

| スロット | 上限 | 備考 |
|---|---|---|
| タイトル | 28字 | 超えると2行化・縮小される |
| リード文 | 45字 | 1行固定 |
| カード見出し（head） | 14字 | |
| カード本文（body） | 55字 | 2行まで |
| 箇条書き1項目 | 30字 | |
| takeaway | 32字 | |

**改行を手動で入れない**（全角スペース調整も禁止）。折返し・縮小は framework が行う。

---

## パターン選択ガイド（17種）

詳細な引数仕様は `references/slide_framework_reference.md` を参照。

| # | メソッド | 用途 | 選ぶ基準 |
|---|---|---|---|
| 1 | `cover` | 表紙 | 必ず1枚目 |
| 2 | `agenda` | 目次＋本日の問い | 10分超の発表で2枚目。`question=` に「本日の問い」 |
| 3 | `section` | 章扉（背景に薄い巨大数字） | Part の切り替え。ダーク背景は使わない |
| 4 | `key_message` | 1文だけ大きく | 転換点・最重要メッセージ。1発表2〜3枚まで |
| 5 | `numbered_cards` | 番号付き横長カード（〜5件） | 手順・要点の列挙。**主力パターン** |
| 6 | `icon_list` | アイコンチップ付きリスト（〜4件) | 番号に意味がない列挙。アイコンで記憶に残す |
| 7 | `two_column` | 2カラム箇条書き | 対等な2概念の並列（比較でなく並置） |
| 8 | `before_after` | Before（✕）→ After（✓） | 改善・変化を見せる |
| 9 | `problem_solution` | 課題（✕）→ 解決策（✓） | 課題起点の提案 |
| 10 | `steps_horizontal` | 横フロー（3〜5段） | 時系列・プロセス |
| 11 | `steps_vertical` | 縦フロー（3〜5段・最終段ゴールド） | 逆算スケジュール・到達点強調 |
| 12 | `cards_3` | 3カラムアイコンカード | 3本柱・立場別メッセージ |
| 13 | `cards_2x2` | 2×2グリッド | 対等な4要素 |
| 14 | `figure_text` | 図＋箇条書き | データ図・概念図があるスライド |
| 15 | `table_compare` | 比較表（○△✕自動着色・列強調） | 条件比較・ルール整理 |
| 16 | `kpi_3` | 大数字3つ | 実績・数値インパクト |
| 17 | `profile` / `closing` | 自己紹介 / 締め | 表紙直後 / 最終枚 |

### 同一パターンの連続は2枚まで
3枚以上同じパターンが続く構成は組み直す（v1 の反省点：33枚中18枚が同一レイアウトだった）。

### アイコン（icon_list / cards_3 / figure_text 用）
- `images/png/` の iconmonstr PNG を `img("iconmonstr-xxx.png")` で渡す
- チップ（56px相当）に自動で収まる。**大きく単独掲示しない**
- PNG がなければ 1〜2文字（例 `"B4"`, `"地"`）を渡すと文字チップになる

---

## ワークフロー

```
[0. セットアップ] → [1. ヒアリング] → [2. 構成設計] → [3. build_slides.py 生成] → [4. 実行] → [5. .pptx 出力]
```

## Step 0：セットアップ（どのフォルダでも動かすため・最初に必ず確認）

作業フォルダ（cwd）に `slide_framework.py` が**なければ**、このスキル同梱の原本をコピーする：

```bash
cp ~/.claude/skills/suzuki-slide-builder/assets/slide_framework.py ./
```

- アイコン：ユーザーが用意した図は作業フォルダの `images/png/`（なければ `images/` や cwd 直下も探す）。
  汎用アイコンはスキル同梱の `~/.claude/skills/suzuki-slide-builder/assets/icons/` にある
  （iconmonstr 65種）。`img()` ヘルパーは両方を探すよう書く（Step 3 の雛形参照）
- ユーザーがフォルダに置いた画像ファイル（png/jpg）は「使いたい Figure」とみなし、
  内容に合うスライド（`figure_text` 等）に組み込む
- 既に `slide_framework.py` がある場合：バージョンを確認（`__version__ = "2.0"` が現行）。
  古ければ上書き前にユーザーに確認する

## Step 1：ヒアリング

必須4項目が揃っていれば即座に構成設計へ。不足時のみ一度にまとめて質問する。

| 項目 | 必須 | 例 |
|---|---|---|
| 発表タイトル | ✅ | "不確実性を扱う意思決定支援" |
| 聴衆 | ✅ | 学会・ゼミ・研究報告会・一般向け など |
| 発表時間 | ✅ | 10分、20分、45分 など |
| 発表の概要・背景 | ✅ | 研究内容を2〜3文で |
| 言語モード | 任意（聴衆から推定） | ja / ja-en / en-ja / en |
| 氏名・所属・日付・画像 | 任意 | |

### 発表時間 → 推奨枚数

| 発表時間 | 推奨枚数 |
|---|---|
| 〜5分 | 5〜6枚 |
| 10分 | 8〜10枚 |
| 15〜20分 | 12〜15枚 |
| 30分以上 | 18〜25枚 |
| 60分講義 | 25〜30枚 |

---

## Step 2：構成設計

### 構成の型（問いのブックエンド構造）

```
cover
agenda（question= に「本日の問い」）
key_message または section 1        ← なぜこの話か
  各Part： section → 本文3〜5枚（パターンを混ぜる）
           Part末尾の takeaway で次Partへ橋渡し
steps_vertical                      ← 行動への落とし込み（逆算など）
cards_3                             ← 聴衆の立場別の持ち帰り
closing                             ← 「本日の問い」への答えで締める
```

**【短時間・5〜6枚】**
```
cover → problem_solution（背景・課題）→ steps_horizontal（手法）
→ figure_text or kpi_3（結果）→ closing
```

**【標準・8〜10枚】ゼミ・研究報告**
```
cover → agenda → section → figure_text（データ）→ before_after（改善）
→ table_compare（比較）→ steps_vertical（計画）→ cards_3（まとめ）→ closing
```

**【講義・25〜30枚】Lab Forum 型**
→ 実例：`~/Desktop/Makeslide_Anna/20260709Labforum_writingpaper/build_slides.py`（writing_papers）を参照。

---

## Step 3：build_slides.py 生成のルール

```python
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from slide_framework import SlideFramework

BASE = os.path.dirname(os.path.abspath(__file__))
SKILL_ICONS = os.path.expanduser(
    "~/.claude/skills/suzuki-slide-builder/assets/icons")
OUTPUT_DIR = os.path.join(BASE, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def img(filename):
    """ローカル（images/png → images → cwd）→ スキル同梱アイコンの順に探す。"""
    for d in (os.path.join(BASE, "images", "png"),
              os.path.join(BASE, "images"), BASE, SKILL_ICONS):
        path = os.path.join(d, filename)
        if os.path.exists(path):
            return path
    return None

def build_deck():
    fw = SlideFramework(lang="ja-en")   # 言語モードを必ず指定
    # --- スライドをここに追加（コメントで番号と用途を書く）---
    fw.save(os.path.join(OUTPUT_DIR, "output.pptx"))

if __name__ == "__main__":
    build_deck()
```

- 画像は必ず `img("ファイル名")` 経由（存在しなければ None で安全にスキップ）
- **page_no は渡さない**（自動採番・「N / 総数」も自動）
- **手動改行（\n・全角スペース）を書かない**。唯一の例外は `cover` の複数行タイトル（list で渡す）
- 強調は `**テキスト**` マークアップで（Accent色になる。1スライド1箇所まで）

## Step 4：実行

```bash
python3 build_slides.py    # slide_framework.py と同じディレクトリで
```

## Step 5：出力と案内

- 生成した `build_slides.py` と `.pptx` を提示
- 修正が必要な箇所は差分と理由を簡潔に説明

---

## エラー対応

| エラー | 対処 |
|---|---|
| `ModuleNotFoundError: slide_framework` | 同ディレクトリに slide_framework.py（v2）があるか確認 |
| `ModuleNotFoundError: PIL` | `pip3 install pillow`（python-pptx の依存で通常は入っている） |
| `TypeError: unexpected keyword argument` | v1 の旧API（one_column_cards_slide 等）を使っていないか確認。v2 のメソッド名は references を参照 |
| `AssertionError: unknown lang` | lang は ja / ja-en / en-ja / en のみ |
| 画像が出ない | `images/png/` にあるか確認。`img()` は無ければ None を返すので正常動作 |

## 参照ファイル

- `references/slide_framework_reference.md` — v2 全17パターンの引数・用途一覧
