"""
build_slides.py

初版デモ版のスライド生成スクリプト。
画像は images/ を参照し、生成物は output/ に保存する。
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from slide_framework import SlideFramework

# -------------------------------------------------------
# 画像フォルダ設定
# Mac でローカル実行する場合は以下を変更してください:
#   IMG_DIR = "/Users/yourname/slides/images"
# -------------------------------------------------------
IMG_DIR = os.path.join(os.path.dirname(__file__), "images")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def img(filename):
    """画像パスを返す。ファイルが存在しない場合は None を返す（スキップ）"""
    path = os.path.join(IMG_DIR, filename)
    return path if os.path.exists(path) else None


def build_deck():
    fw = SlideFramework()

    # -------------------------------------------------------
    # 1. タイトル
    # -------------------------------------------------------
    fw.title_slide(
        title_lines=[
            "地下資源開発のための",
            "構造推定と生産予測",
        ],
        subtitle="構造・物理・社会の不確実性を記述し、意思決定に接続する",
        affiliation="東北大学 流体科学研究所",
        name="鈴木 杏奈",
        meeting="学術変革A「データ記述科学」領域会議",
        date_text="2026.3.18",
        group_label="環境エネルギーグループ",
    )

    # -------------------------------------------------------
    # 2. 背景
    # 右側: 地下資源イラスト
    # -------------------------------------------------------
    fw.one_column_cards_slide(
        title="背景",
        subtitle="地下資源開発の課題",
        bullet_lines=[
            "⚫︎ 地下流路構造が生産性/持続性を左右",
            "しかし、",
            "⚫︎ 地下構造は直接観測できない",
            "⚫︎ 推定には強い不確実性が伴う",
            "⚫︎ 意思決定は科学的正しさだけで決まらない",
        ],
        message_text="地下資源問題は「見えない構造」と\n「決めなければならない現実」の両立問題",
        image_path=img("background_underground.png"),
    )

    # -------------------------------------------------------
    # 3. 従来研究との対比
    # -------------------------------------------------------
    fw.one_column_cards_slide(
        title="従来の技術的な研究",
        subtitle="高精細グリッドによる大規模シミュレーション",
        bullet_lines=[
            "複雑な地下をそのまま再現しようとする",
            "⚫︎ より精密なモデル",
            "⚫︎ より多くのパラメータ",
            "⚫︎ 長い計算時間",
        ],
        message_text="複雑さを増やしても、\n不確実性は消えない",
        image_path=img("background_simulation.jpg"),
        )

    # -------------------------------------------------------
    # 4. 研究目的
    # 各カードの下部に図_21/22/23 を配置
    # -------------------------------------------------------
    fw.three_column_cards_slide(
        title="研究目的",
        subtitle="データの「かたち」と「不確実性」を記述し，意思決定へ接続",
        card1_title="構造記述",
        card1_body="地下構造の連結性を記述",
        card2_title="構造推定",
        card2_body="観測応答から流路構造を\n推定",
        card3_title="不確実性と意思決定",
        card3_body="不確実性を定量化し、\n意思決定へ接続",
        bottom_message="不確実性を複数レイヤーで記述し、\n意思決定に接続する枠組み",
        # 3カードに対応したアイコン画像 (オプション)
        card_image_paths=[
            img("pict_topology.png"),
            img("pict_estimation.png"),
            img("pict_probability.png"),
        ],
    )

    # -------------------------------------------------------
    # 5. 研究の進化
    # -------------------------------------------------------
    fw.three_column_cards_slide(
        title="研究の進化",
        subtitle="2022-2026",
        card1_title="〜2024",
        card1_body=(
            "🧱基盤構築\n"
            "・Mapperによる流路構造記述\n"
            "・逆解析の基本枠組み\n"
            "・実験系による検証"
        ),
        card2_title="今年度(2025)",
        card2_body=(
            "⚙️成果の具体化\n"
            "・構造から熱利用への拡張\n"
            "・社会不確実性の記述\n"
            "・不確実性の枠組み整理"
        ),
        card3_title="来年度(2026)",
        card3_body=(
            "🚀統合と展開\n"
            "・構造・物理・社会の統合\n"
            "・意思決定への接続"
        ),
        bottom_message="今年度は記述の拡張、来年度は統合へ",
    )

    # -------------------------------------------------------
    # 6. 2025年度成果の全体像
    # 右側: 図_7, 図_8, 図_9 を縦並び
    # -------------------------------------------------------
    fw.overview_image_slide(
        title="2025年度の成果の全体像",
        numbered_items=[
            ("1", ["構造の記述", "　Mapperの熱流動解析への拡張"]),
            ("2", ["社会の記述", "　価値観構造の可視化"]),
            ("3", ["枠組み", "　不確実性記述を整理"]),
        ],
        image_paths=[
            img("slide06_図_7.png"),
            img("slide06_図_8.png"),
            img("slide06_図_9.png"),
        ],
    )

    # -------------------------------------------------------
    # 7. Mapperフロー
    # -------------------------------------------------------
    fw.workflow_slide(
        title="2025年度成果① Mapperの熱流動解析への拡張",
        subtitle="構造記述から、動的予測へ",
        left_top_label="Input",
        left_top_body="き裂ネットワーク\n画像データ",
        right_top_label="Output",
        right_top_body="生産井の\n温度変化",
        left_bottom="Mapperグラフに変換",
        center_bottom="き裂表面積の埋め込み",
        right_bottom="質量保存・熱移動解析解の\n逐次シミュレーション",
        reference_text="Fox et al. (2016)",
    )

    # -------------------------------------------------------
    # 8. 温度予測比較
    # 左カード内に図_29（温度グラフ）
    # -------------------------------------------------------
    fw.two_column_cards_slide(
        title="2025年度成果① Mapperの熱流動解析への拡張",
        subtitle="温度予測結果の検証",
        left_title="温度予測比較",
        left_body="・生産井温度の時間変化を予測\n・COMSOL® resultと精度良く再現",
        right_title="温度分布の推移比較",
        right_body="・温度分布の時間発展を再現\n・動的予測への拡張を実証",
        bottom_message="地下構造から生産温度の時間変化を予測可能にした",
        reference_text="Hasumi et al., in prep.",
        left_image_path=img("slide08_図_29.png"),
    )

    # -------------------------------------------------------
    # 9. 計算コスト比較
    # 左右カードに比較グラフ画像
    # -------------------------------------------------------
    fw.two_column_cards_slide(
        title="2025年度成果① Mapperの熱流動解析への拡張",
        subtitle="従来手法との比較",
        left_title="計算時間",
        left_body="10 s → 0.45 s\n約20倍高速化",
        right_title="使用メモリ",
        right_body="2.3 GB → 160 MB\n約1/14に削減",
        bottom_message="高速・軽量な実用的解析手法を提案",
        reference_text="Hasumi et al., in prep.",
        left_image_path=img("slide09_Picture_23.png"),
        right_image_path=img("slide09_Picture_21.png"),
    )

    # -------------------------------------------------------
    # 10. 逆解析の高度化
    # IO カードに画像差し込み
    # -------------------------------------------------------
    fw.detail_comparison_slide(
        title="進行中の課題① 逆解析の高度化",
        subtitle="単一解から確率分布へ：REMCの導入",
        input_label="Input",
        input_body="観測データ\n（温度・濃度応答）",
        output_label="Output",
        output_body="構造の確率分布\n（推定対象）\n将来予測へ反映",
        left_label="これまで  RML（Randomized Maximum Likelihood）",
        left_body_lines=[
            "・最適化ベース",
            "・分布はGaussian近似",
            "・非線形・非ガウス問題で破綻の可能性",
        ],
        right_label="今年度着手  REMC（Replica Exchange Monte Carlo）",
        right_body_lines=[
            "・MCMCベース",
            "・分布を直接サンプリング",
            "・非ガウス・多峰性posteriorにも対応可能",
        ],
        bottom_message="構造の不確実性を正しく記述する",
        input_image_path=img("slide10_Picture_4.png"),
        output_image_path=img("slide10_Picture_2.png"),
    )

    # -------------------------------------------------------
    # 11. 社会への転換
    # -------------------------------------------------------
    fw.transition_slide(
        title="しかし：地下構造を正しく推定できても\nそれだけでは意思決定は決まらない",
        subtitle=None,
        left_text=(
            "・合理的な設計が\n"
            "  社会に受け入れられるとは限らない\n\n"
            "・「科学的正しさ」≠「納得」\n"
            "  という現実"
        ),
        right_text="",
        bottom_message="地下の不確実性には、\n物理だけでは扱えない層がある",
        show_labels=False,
    )

    # -------------------------------------------------------
    # 12. 社会的不確実性
    # -------------------------------------------------------
    fw.one_column_cards_slide(
        title="2025年度成果② 社会的不確実性（価値基準構造）の記述",
        subtitle="賛否は単純な二項対立ではなく、価値観フレームの差に依存する",
        bullet_lines=[
            "⚫︎ 意見と価値基準との関係を可視化",
            "    UMAP＋Wardクラスタリング",
            "⚫︎ 同じ反対でも『環境重視』が分岐",
            "⚫︎ 既存尺度の限界を確認",
        ],
        message_text="社会的不確実性も\n「記述」の対象となる",
        image_path=None,   # UMAPクラスタ図はベクター埋め込みのため抽出不可
    )

    # -------------------------------------------------------
    # 13. 2026年度計画
    # -------------------------------------------------------
    fw.three_column_vertical_slide(
        title="2026年度：不確実性を記述・統合し、意思決定へ接続",
        subtitle="物理構造と社会意思決定の統合",
        col1_title="構造の不確実性記述",
        col1_lines=[
            "TDA + REMCの統合",
            "",
            "・トポロジカルモデルで構造を記述",
            "・REMCで確率分布としてサンプリング",
            "・複数構造シナリオを生成",
        ],
        col2_title="物理応答の不確実性記述",
        col2_lines=[
            "PINN / サロゲート",
            "",
            "・物理法則に基づく代替モデル",
            "・高速な順解析を実現",
            "・不確実性の伝播を記述",
        ],
        col3_title="意思決定の不確実性記述",
        col3_lines=[
            "価値基準の可視化\n＋ 受容性モデル",
            "",
            "・価値観フレームを定量化",
            "・社会的受容性を予測",
            "・意思決定への接続",
        ],
        image_path=None,
        bottom_message="構造 → 物理 → 社会を統合",
    )

    # -------------------------------------------------------
    # 14. まとめ
    # -------------------------------------------------------
    fw.conclusion_slide(
        title="まとめ",
        main_message=(
            "本研究は、不確実性を排除するのではなく記述し、\n"
            "意思決定に接続する枠組みである。"
        ),
        sub_message=(
            "2025年度：構造・社会の不確実性の記述基盤を具体化\n"
            "2026年度：構造・物理・社会の不確実性を統合し，意思決定へ接続する"
        ),
        left_title="2025年度の到達点",
        left_body_lines=[
            "⚫︎ Mapperの熱流動解析への拡張",
            "⚫︎ 価値観構造の可視化基盤を構築",
            "⚫︎ 不確実性を記述対象として明確化",
        ],
        left_footer="記述科学としての基盤を強化",
        right_title="2026年度の焦点",
        right_body_lines=[
            "⚫︎ TDA＋REMCの統合",
            "⚫︎ PINN・サロゲートとの統合",
            "⚫︎ 意思決定との統合",
        ],
        right_footer="統合の年度へ",
        bottom_message=(
            "本研究は、地下資源利用における\n"
            "不確実性を扱うデータ記述科学の実装を目指す"
        ),
    )

    out = os.path.join(OUTPUT_DIR, "demo_deck.pptx")
    fw.save(out)
    print(f"Saved: {out}")


if __name__ == "__main__":
    build_deck()
