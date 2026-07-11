"""
build_slides.py — サンプルデッキ（slide_framework v2 の使い方見本）

10分ゼミ発表の例：「逆解析手法の比較 — RML と REMC」
このファイルを Claude に書き換えてもらう（または自分で編集して）使う。

構成原則
  - タイトル = 主張文（1スライド1メッセージ）
  - リード文 = 発表全体の中での位置づけ
  - takeaway = タイトルの言い換えではなく「So What / 次への橋渡し」
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from slide_framework import SlideFramework

BASE = os.path.dirname(os.path.abspath(__file__))
SKILL_ICONS = os.path.expanduser(
    "~/.claude/skills/suzuki-slide-builder/assets/icons")
OUTPUT_DIR = os.path.join(BASE, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def img(filename):
    """ローカル（images/png → images → 直下）→ スキル同梱アイコンの順に探す。"""
    for d in (os.path.join(BASE, "images", "png"),
              os.path.join(BASE, "images"), BASE, SKILL_ICONS):
        path = os.path.join(d, filename)
        if os.path.exists(path):
            return path
    return None


def build_deck():
    fw = SlideFramework(lang="ja-en")   # ja / ja-en / en-ja / en

    # 1. 表紙
    fw.cover(
        title="逆解析手法の比較 — RMLとREMC",
        subtitle="Inverse analysis: how should we treat uncertainty?",
        event="SUZUKI LAB SEMINAR",
        affiliation="東北大学 流体科学研究所",
        name="鈴木 太郎",
        date="2026.7.11",
    )

    # 2. アジェンダ（本日の問い → 最終スライドで回収する）
    fw.agenda(
        items=[
            ("背景", "Why inverse analysis"),
            ("2つの手法", "RML vs REMC"),
            ("検証結果", "Validation"),
            ("今後の計画", "Next steps"),
        ],
        question="不確実性は「消す」ものか、「使う」ものか？",
    )

    # 3. 背景（図＋箇条書き）
    fw.figure_text(
        "地下は直接見えない — だから逆解析が要る",
        "Background — why we estimate underground structures",
        image_path=img("background_underground.png"),
        points=[
            ("観測は点でしかない", "坑井データは空間のごく一部"),
            ("構造は非一意", "同じ観測を説明するモデルは無数にある"),
            ("それでも意思決定は必要", "掘削位置・注入条件を決めねばならない"),
        ],
        takeaway="複数の解を「分布」として扱う枠組みが要る",
    )

    # 4. 2つの手法の対比
    fw.two_column(
        "RMLとREMCは、不確実性の扱いが根本的に違う",
        "Two approaches to posterior sampling",
        ("RML", [
            "最適化ベースのサンプリング",
            "実装が簡単・計算が速い",
            "非線形が強いと分布が歪む",
        ]),
        ("REMC", [
            "レプリカ交換モンテカルロ",
            "多峰性の分布を正しく探索",
            "計算コストが大きい",
        ]),
        takeaway="では、精度とコストはどれだけ違うのか → 検証へ",
    )

    # 5. 検証結果（数値インパクト）
    fw.kpi_3(
        "REMCは多峰分布で真値を捕捉、RMLは単峰に縮退",
        "Validation on synthetic reservoir models",
        kpis=[
            ("**2峰**", "REMCが捕捉した解", "真値を含む2つのモードを再現"),
            ("1峰", "RMLの推定", "初期値近傍のモードに縮退"),
            ("8倍", "REMCの計算コスト", "並列化で実用範囲に短縮可能"),
        ],
        takeaway="コストを払う価値があるのは「多峰が疑われるとき」",
    )

    # 6. 使い分けの指針
    fw.table_compare(
        "問題の性質で手法を使い分ける",
        "Decision guide",
        col_headers=["条件", "RML", "REMC"],
        rows=[
            ["単峰が期待できる", "◎", "○"],
            ["多峰性が疑われる", "✕", "◎"],
            ["計算資源が限られる", "○", "△"],
        ],
        highlight_col=2,
        takeaway="今回の対象貯留層は多峰の疑いあり → REMC を採用",
    )

    # 7. 今後の計画（逆算）
    fw.steps_vertical(
        "9月の中間発表までに、実データ適用まで進める",
        "Count backwards from September",
        steps=[
            ("7月", "合成データで感度解析を完了"),
            ("8月", "実フィールドデータへ適用"),
            ("9月", ("中間発表", "不確実性を含めた設計提案まで")),
        ],
        takeaway="来週：感度解析の変数リストをレビューしてほしい",
    )

    # 8. まとめ（本日の問いへの答え）
    fw.key_message(
        "不確実性は消すものではなく、設計に使うもの",
        supplement="多峰の分布をそのまま意思決定に渡す — それがREMCを選ぶ理由",
    )

    # 9. 締め
    fw.closing(
        "ご議論をお願いします",
        sub="特に：感度解析の変数選定と、実データの前処理方針",
        contact="Suzuki Lab Seminar / 2026.7.11",
    )

    out = fw.save(os.path.join(OUTPUT_DIR, "demo_deck.pptx"))
    print("Saved:", out, "| slides:", fw._page)


if __name__ == "__main__":
    build_deck()
