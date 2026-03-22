"""
build_slides.py

デモ版のスライド生成スクリプト。
固有の会議名や研究テーマに依存しない、汎用的な説明用デッキを生成する。
画像は images/ を参照し、生成物は output/ に保存する。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from slide_framework import SlideFramework

IMG_DIR = os.path.join(os.path.dirname(__file__), "images")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def img(filename: str):
    """画像パスを返す。存在しない場合は None。"""
    path = os.path.join(IMG_DIR, filename)
    return path if os.path.exists(path) else None


def build_deck():
    fw = SlideFramework()

    # 1. タイトル
    fw.title_slide(
        title_lines=[
            "不確実性を扱う",
            "意思決定支援のデモ",
        ],
        subtitle="複雑な対象を、記述・推定・判断の流れで整理する汎用フレームワーク",
        affiliation="Demo Slide Generator",
        name="Sample Presentation",
        meeting="Reusable Demo Deck",
        date_text="2026.03",
        group_label="DEMO",
    )

    # 2. 背景
    fw.one_column_cards_slide(
        title="背景",
        subtitle="現代の意思決定が難しい理由",
        bullet_lines=[
            "対象が複雑で、全体像を一度に観測できない",
            "観測できても、将来の振る舞いは一意に決まらない",
            "技術的に妥当でも、運用や受容の条件で選択が変わる",
            "そのため、精度だけでなく説明可能性が必要になる",
        ],
        message_text="複雑系では『正しい答えを一つ出す』より\n『選択肢と不確実性を整理する』ことが重要",
        image_path=img("pict_society.png"),
    )

    # 3. 従来アプローチの限界
    fw.one_column_cards_slide(
        title="従来アプローチの限界",
        subtitle="精密化だけでは足りない",
        bullet_lines=[
            "より詳細なモデルを作っても、未知の要因は残る",
            "パラメータを増やすほど、解釈と共有が難しくなる",
            "計算結果が出ても、判断理由が見えにくい",
            "意思決定に必要なのは、単なる高精度ではなく比較可能な構造化",
        ],
        message_text="モデルを複雑にするだけでは、\n不確実性も合意形成の難しさも消えない",
        image_path=img("pict_probability.png"),
    )

    # 4. デモの目的
    fw.three_column_cards_slide(
        title="デモの目的",
        subtitle="複雑な問題を、扱いやすい3層に整理する",
        card1_title="記述",
        card1_body="対象の構造や関係性を\n見える形にする",
        card2_title="推定",
        card2_body="観測データから状態や\n将来シナリオを推定する",
        card3_title="判断",
        card3_body="不確実性を残したまま\n選択肢を比較する",
        bottom_message="『記述 → 推定 → 判断』の流れで、\n再利用可能な説明資料にする",
        card_image_paths=[
            img("pict_topology.png"),
            img("pict_estimation.png"),
            img("pict_probability.png"),
        ],
    )

    # 5. 全体ワークフロー
    fw.workflow_slide(
        title="全体ワークフロー",
        subtitle="入力から意思決定支援までの流れ",
        left_top_label="Input",
        left_top_body="観測データ\n既存知識\n制約条件",
        right_top_label="Output",
        right_top_body="比較可能な\n選択肢と\n説明材料",
        left_bottom="対象の構造を記述",
        center_bottom="複数シナリオを推定",
        right_bottom="不確実性込みで\n判断を支援",
        reference_text="Demo workflow",
    )

    # 6. デモで示したい価値
    fw.two_column_cards_slide(
        title="デモで示したい価値",
        subtitle="このテンプレートで何が伝わるか",
        left_title="整理できること",
        left_body="・論点の分解\n・前提条件の明示\n・選択肢の比較",
        right_title="伝わること",
        right_body="・何が分かっていて\n・何が不確かで\n・どこで判断が必要か",
        bottom_message="詳細な専門知識がなくても、\n意思決定の骨格が共有できる",
        left_image_path=img("pict_topology.png"),
        right_image_path=img("pict_society.png"),
    )

    # 7. 比較例
    fw.detail_comparison_slide(
        title="比較例",
        subtitle="単一解ベースと不確実性考慮型の違い",
        input_label="Input",
        input_body="限られた観測\n不完全な前提",
        output_label="Output",
        output_body="複数の解釈\n複数の選択肢",
        left_label="単一解ベース",
        left_body_lines=[
            "・最もよさそうな解を一つ選ぶ",
            "・前提の揺らぎが見えにくい",
            "・説明は簡単だが頑健性が弱い",
        ],
        right_label="不確実性考慮型",
        right_body_lines=[
            "・複数シナリオを保持する",
            "・前提の違いを比較できる",
            "・説明負荷は増えるが判断は強くなる",
        ],
        bottom_message="重要なのは、\n『当てること』だけでなく『比較できること』",
        input_image_path=img("pict_estimation.png"),
        output_image_path=img("pict_probability.png"),
    )

    # 8. 技術から実装へ
    fw.transition_slide(
        title="技術的に妥当でも、それだけでは採用されない",
        subtitle=None,
        left_text=(
            "分析\nモデル\nシミュレーション"
        ),
        right_text=(
            "運用\n納得\n意思決定"
        ),
        bottom_message="実装で必要なのは、\n技術の正しさと意思決定の文脈をつなぐこと",
        show_labels=True,
    )

    # 9. 今後の拡張
    fw.three_column_vertical_slide(
        title="今後の拡張",
        subtitle="このデモを発展させる方向",
        col1_title="内容の差し替え",
        col1_lines=[
            "分野ごとの題材に置き換える",
            "",
            "・都市計画",
            "・エネルギー運用",
            "・組織意思決定",
        ],
        col2_title="評価の追加",
        col2_lines=[
            "比較軸を増やす",
            "",
            "・コスト",
            "・リスク",
            "・実行可能性",
        ],
        col3_title="対話支援",
        col3_lines=[
            "説明資料として再利用する",
            "",
            "・会議のたたき台",
            "・合意形成の補助",
            "・デモンストレーション",
        ],
        image_path=None,
        bottom_message="汎用テンプレートとして作っておくと、\n中身の差し替えだけで再利用できる",
    )

    # 10. まとめ
    fw.conclusion_slide(
        title="まとめ",
        main_message=(
            "このデモ版は、特定テーマの発表資料ではなく、\n"
            "複雑な問題を整理して説明するための共通テンプレートである。"
        ),
        sub_message=(
            "固有名詞を外し、構造・推定・判断という骨格だけを残すことで、\n"
            "別テーマにも転用しやすくした。"
        ),
        left_title="この版でできること",
        left_body_lines=[
            "・非特定テーマの説明",
            "・フレームワークの紹介",
            "・会議やデモでの再利用",
        ],
        left_footer="汎用性を優先",
        right_title="次にやること",
        right_body_lines=[
            "・題材別コンテンツを分離",
            "・入力データの切替対応",
            "・配色や図版の整理  ",
        ],
        right_footer="再利用性を強化",
        bottom_message="『特定発表の資料』から\n『使い回せる説明テンプレート』へ切り替える",
    )

    out = os.path.join(OUTPUT_DIR, "demo_deck.pptx")
    fw.save(out)
    print(f"Saved: {out}")


if __name__ == "__main__":
    build_deck()
