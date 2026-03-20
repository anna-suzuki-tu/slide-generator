"""
slide_framework_v4.py

v3からの主な追加・変更点:
- title_slide: group_label 引数を追加（例：「環境エネルギーグループ」）
- comparison_slide: 従来手法 vs 本手法の複合比較レイアウト（新規）
- overview_image_slide: 番号付き項目＋右側3画像パネル（新規）
- detail_comparison_slide: 詳細な2列テキスト比較＋上段IO（新規）
- three_column_vertical_slide: 縦型3カードレイアウト（新規）
- workflow_slide: left_top_body / right_top_body を複数行対応
- _multiline: word_wrap=True をデフォルトに変更可能
- スライド番号の自動採番（page_no 引数不要）
  - title_slide は番号なし（表紙扱い）
  - それ以外のスライドは追加順に 2, 3, 4 … と自動付与
  - page_no を明示渡しした場合はその値を優先（カウンターは進む）
  - skip_page_number=True を渡すと番号を非表示にできる
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_VERTICAL_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.dml.color import RGBColor


# =========================================================
# Theme
# =========================================================
FONT_TITLE = "Hiragino Sans W7"
FONT_BODY  = "Hiragino Sans W3"

TITLE_SLIDE_PT    = 44
TITLE_SLIDE_SUB_PT = 24

TITLE_PT    = 36
SUBTITLE_PT = 20
BODY_PT     = 20
BTM_MSG_PT  = 24
PAGE_TAG_PT = 14
REF_PT      = 14

BG       = RGBColor(236, 241, 244)
TEXT     = RGBColor(45,  52,  64)
ACCENT   = RGBColor(70,  120, 155)
SECONDARY= RGBColor(198, 165, 74)
WHITE    = RGBColor(250, 250, 250)
MUTED    = RGBColor(120, 127, 137)
TAG_BG   = RGBColor(232, 229, 225)
TAG_LINE = RGBColor(214, 210, 205)
DARK_BG  = RGBColor(43,  55,  71)
TOPIC_BG = RGBColor(242, 236, 219)

# =========================================================
# Layout constants
# =========================================================
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

TITLE_X      = Inches(0.78)
TITLE_Y      = Inches(0.2)
TITLE_BAR_X  = Inches(0.55)
TITLE_BAR_Y  = Inches(0.18)
TITLE_BAR_H  = Inches(0.9)

SUBTITLE_Y   = Inches(0.8)

PAGE_TAG_X   = Inches(12.45)
PAGE_TAG_Y   = Inches(0.18)
PAGE_TAG_W   = Inches(0.45)
PAGE_TAG_H   = Inches(0.45)

STD_CARD_W   = Inches(5.48)
STD_CARD_H   = Inches(3.10)

BOTTOM_MSG_W = Inches(6.0)
BOTTOM_MSG_H = Inches(1.2)
BOTTOM_MSG_Y = Inches(5.9)


class SlideFramework:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width  = SLIDE_W
        self.prs.slide_height = SLIDE_H
        self._slide_counter = 1   # title_slide が 1 を消費、以降 2, 3, …

    def _next_page(self, page_no_override=None):
        """
        呼び出されるたびにカウンターを +1 して返す。
        page_no_override が None でなければその値を表示に使う（カウンターは進む）。
        """
        self._slide_counter += 1
        return self._slide_counter if page_no_override is None else page_no_override

    # =====================================================
    # Basic shape helpers
    # =====================================================
    def _set_bg(self, slide, color):
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def _rect(self, slide, x, y, w, h, fill, line=None, radius=False, line_width=1.0):
        shape_type = (MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE
                      if radius else MSO_AUTO_SHAPE_TYPE.RECTANGLE)
        shp = slide.shapes.add_shape(shape_type, x, y, w, h)
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
        if line is None:
            shp.line.fill.background()
        else:
            shp.line.color.rgb = line
            shp.line.width = Pt(line_width)
        return shp

    def _shadow_card(self, slide, x, y, w, h, radius=False):
        return self._rect(slide, x, y, w, h, WHITE,
                          line=RGBColor(216, 220, 224),
                          radius=radius, line_width=1.2)

    # =====================================================
    # Text helpers
    # =====================================================
    def _textbox(self, slide, x, y, w, h, text="",
                 font_name=FONT_BODY, font_size=BODY_PT, color=TEXT,
                 bold=False, align=PP_ALIGN.LEFT,
                 valign=MSO_VERTICAL_ANCHOR.TOP,
                 auto_size=False, word_wrap=True, line_spacing=None):
        tb = slide.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = word_wrap
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = valign
        if auto_size:
            tf.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE
        p = tf.paragraphs[0]
        p.alignment = align
        if line_spacing is not None:
            p.line_spacing = line_spacing
        r = p.add_run()
        r.text = text
        r.font.name  = font_name
        r.font.size  = Pt(font_size)
        r.font.bold  = bold
        r.font.color.rgb = color
        return tb

    def _multiline(self, slide, x, y, w, h, lines,
                   font_name=FONT_BODY, font_size=BODY_PT, color=TEXT,
                   bold=False, align=PP_ALIGN.LEFT, line_spacing=1.25,
                   bullet=False, word_wrap=True,
                   valign=MSO_VERTICAL_ANCHOR.TOP):
        tb = slide.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.clear()
        tf.word_wrap = word_wrap
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = valign
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = line_spacing
            if bullet:
                p.bullet = True
            r = p.add_run()
            r.text = line
            r.font.name  = font_name
            r.font.size  = Pt(font_size)
            r.font.bold  = bold
            r.font.color.rgb = color
        return tb

    def _centered_multiline_text(self, slide, x, y, w, h, text,
                                  font_name=FONT_BODY, font_size=BTM_MSG_PT,
                                  color=WHITE, line_spacing=1.2):
        lines = text.split("\n")
        return self._multiline(slide, x, y, w, h, lines,
                               font_name=font_name, font_size=font_size,
                               color=color, align=PP_ALIGN.CENTER,
                               line_spacing=line_spacing, bullet=False,
                               word_wrap=False,
                               valign=MSO_VERTICAL_ANCHOR.MIDDLE)

    # =====================================================
    # Shared title / tag helpers
    # =====================================================
    def _page_tag(self, slide, page_no):
        self._rect(slide, PAGE_TAG_X, PAGE_TAG_Y, PAGE_TAG_W, PAGE_TAG_H,
                   TAG_BG, line=TAG_LINE, radius=False)
        self._textbox(slide,
                      PAGE_TAG_X, PAGE_TAG_Y + Inches(0.01),
                      PAGE_TAG_W, PAGE_TAG_H,
                      str(page_no),
                      font_name=FONT_BODY, font_size=PAGE_TAG_PT, color=MUTED,
                      bold=True, align=PP_ALIGN.CENTER,
                      valign=MSO_VERTICAL_ANCHOR.MIDDLE, word_wrap=False)

    def _normal_title(self, slide, title, subtitle=None, page_no=None,
                      title_color=TEXT, subtitle_color=MUTED):
        self._rect(slide, TITLE_BAR_X, TITLE_BAR_Y,
                   Inches(0.08), TITLE_BAR_H - Inches(0.3),
                   MUTED, line=None, radius=False)
        self._textbox(slide,
                      TITLE_X, TITLE_Y, Inches(9.0), Inches(0.60),
                      title, font_name=FONT_TITLE, font_size=TITLE_PT,
                      color=title_color, bold=True, align=PP_ALIGN.LEFT,
                      word_wrap=False)
        if subtitle:
            self._rect(slide, TITLE_BAR_X, TITLE_BAR_Y,
                       Inches(0.08), TITLE_BAR_H, MUTED, line=None, radius=False)
            self._textbox(slide,
                          TITLE_X, SUBTITLE_Y, Inches(5.2), Inches(0.28),
                          subtitle, font_name=FONT_BODY, font_size=SUBTITLE_PT,
                          color=subtitle_color, align=PP_ALIGN.LEFT,
                          word_wrap=False)
        if page_no is not None:
            self._page_tag(slide, page_no)

    def _bottom_message_card(self, slide, text,
                              w=BOTTOM_MSG_W, h=BOTTOM_MSG_H, y=BOTTOM_MSG_Y):
        x = (self.prs.slide_width - w) / 2
        self._rect(slide, x, y, w, h, ACCENT, line=None, radius=True)
        self._centered_multiline_text(slide, x, y, w, h, text,
                                      font_name=FONT_BODY, font_size=BTM_MSG_PT,
                                      color=WHITE, line_spacing=1.2)

    # =====================================================
    # Slide builders
    # =====================================================

    # --------------------------------------------------
    # 1. title_slide  ※ group_label 引数を追加
    # --------------------------------------------------
    def title_slide(self, title_lines, subtitle, affiliation, name,
                    meeting=None, date_text=None, group_label=None):
        """
        表紙スライド。
        group_label: 右上に表示するグループ名（例: "環境エネルギーグループ"）
        """
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)

        if meeting:
            self._textbox(slide, Inches(0.40), Inches(0.22),
                          Inches(7.0), Inches(0.30), meeting,
                          font_name=FONT_BODY, font_size=20, color=MUTED,
                          word_wrap=False)
        if date_text:
            self._textbox(slide, Inches(0.40), Inches(0.52),
                          Inches(2.5), Inches(0.28), date_text,
                          font_name=FONT_BODY, font_size=20, color=MUTED,
                          word_wrap=False)

        # 右上グループラベル（新規）
        if group_label:
            gl_w = Inches(3.2)
            self._rect(slide,
                       self.prs.slide_width - gl_w - Inches(0.35),
                       Inches(0.22), gl_w, Inches(0.40),
                       ACCENT, line=None, radius=True)
            self._textbox(slide,
                          self.prs.slide_width - gl_w - Inches(0.35),
                          Inches(0.22), gl_w, Inches(0.40),
                          group_label,
                          font_name=FONT_BODY, font_size=18, color=WHITE,
                          align=PP_ALIGN.CENTER,
                          valign=MSO_VERTICAL_ANCHOR.MIDDLE, word_wrap=False)

        if isinstance(title_lines, str):
            title_lines = [title_lines]

        title_box = slide.shapes.add_textbox(
            Inches(2.30), Inches(1.45), Inches(8.75), Inches(1.65))
        tf = title_box.text_frame
        tf.clear()
        tf.word_wrap = False
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_VERTICAL_ANCHOR.MIDDLE
        for i, line in enumerate(title_lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            p.line_spacing = 1.5
            r = p.add_run()
            r.text = line
            r.font.name  = FONT_TITLE
            r.font.size  = Pt(TITLE_SLIDE_PT)
            r.font.bold  = True
            r.font.color.rgb = TEXT

        badge_w = Inches(8.60)
        badge_x = (self.prs.slide_width - badge_w) / 2
        badge_y = Inches(3.5)
        self._rect(slide, badge_x, badge_y, badge_w, Inches(0.46),
                   ACCENT, line=None, radius=False)
        self._textbox(slide,
                      badge_x + Inches(0.08), badge_y + Inches(0.03),
                      badge_w - Inches(0.16), Inches(0.34),
                      subtitle,
                      font_name=FONT_BODY, font_size=TITLE_SLIDE_SUB_PT,
                      color=WHITE, align=PP_ALIGN.CENTER,
                      valign=MSO_VERTICAL_ANCHOR.MIDDLE, word_wrap=False)

        line_w = Inches(3.00)
        line_x = (self.prs.slide_width - line_w) / 2
        self._rect(slide, line_x, Inches(4.10), line_w, Inches(0.04),
                   ACCENT, line=None, radius=False)

        self._textbox(slide, Inches(3.10), Inches(4.55),
                      Inches(7.10), Inches(0.32), affiliation,
                      font_name=FONT_BODY, font_size=20, color=TEXT,
                      align=PP_ALIGN.CENTER, word_wrap=False)
        self._textbox(slide, Inches(3.10), Inches(4.92),
                      Inches(7.10), Inches(0.36), name,
                      font_name=FONT_BODY, font_size=20, color=TEXT,
                      align=PP_ALIGN.CENTER, word_wrap=False)

    # --------------------------------------------------
    # 2. profile_slide
    # --------------------------------------------------
    def profile_slide(self, title, profile_lines, keyword_box_text,
                      image_path=None, page_no=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, None, auto_pno)

        card_x = TITLE_X
        card_y = Inches(1.80)
        card_w = STD_CARD_W
        card_h = STD_CARD_H
        self._shadow_card(slide, card_x, card_y, card_w, card_h)
        self._multiline(slide,
                        card_x + Inches(0.20), card_y + Inches(0.25),
                        card_w - Inches(0.40), card_h - Inches(0.35),
                        profile_lines, font_size=BODY_PT,
                        line_spacing=1.28, bullet=False)

        gap   = Inches(0.27)
        blue_x = TITLE_X
        blue_y = card_y + card_h + gap
        blue_w = card_w
        blue_h = Inches(1.15)
        self._rect(slide, blue_x, blue_y, blue_w, blue_h, ACCENT,
                   line=None, radius=False)
        self._centered_multiline_text(slide,
                                      blue_x + Inches(0.18),
                                      blue_y + Inches(0.10),
                                      blue_w - Inches(0.36),
                                      blue_h - Inches(0.20),
                                      keyword_box_text,
                                      font_name=FONT_BODY, font_size=BODY_PT,
                                      color=WHITE, line_spacing=1.45)
        line_y = blue_y + blue_h / 2
        self._rect(slide,
                   blue_x + Inches(0.35), line_y,
                   blue_w - Inches(0.70), Inches(0.035),
                   SECONDARY, line=None, radius=False)

        if image_path:
            slide.shapes.add_picture(image_path, Inches(8.65), Inches(1.05),
                                     height=Inches(3.30))

    # --------------------------------------------------
    # 3. one_column_cards_slide
    # --------------------------------------------------
    def one_column_cards_slide(self, title, subtitle, bullet_lines, message_text,
                                image_path=None, page_no=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno)

        card_x = TITLE_X
        card_y = Inches(1.70)
        card_w = STD_CARD_W
        card_h = STD_CARD_H
        self._shadow_card(slide, card_x, card_y, card_w, card_h)
        self._rect(slide, card_x, card_y, Inches(0.15), card_h,
                   ACCENT, line=None, radius=False)

        tb = slide.shapes.add_textbox(
            card_x + Inches(0.5), card_y + Inches(0.45),
            card_w - Inches(0.30), card_h - Inches(0.60))
        tf = tb.text_frame
        tf.clear()
        tf.word_wrap = False
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for i, line in enumerate(bullet_lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.LEFT
            p.line_spacing = 1.5
            p.bullet = True
            r = p.add_run()
            r.text = line
            r.font.name  = FONT_BODY
            r.font.size  = Pt(BODY_PT)
            r.font.color.rgb = TEXT

        if image_path:
            slide.shapes.add_picture(image_path, Inches(7), Inches(1.45),
                                     height=Inches(5))
        self._bottom_message_card(slide, message_text)

    # --------------------------------------------------
    # 4. transition_slide
    # --------------------------------------------------
    def transition_slide(self, title, subtitle, left_text, right_text,
                         bottom_message, show_labels=True, page_no=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, DARK_BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno,
                           title_color=WHITE,
                           subtitle_color=RGBColor(210, 214, 220))

        slide_width = self.prs.slide_width
        circle_d        = Inches(2.8)
        gap_from_center = Inches(3.4)
        center_x = slide_width / 2
        circle_y = Inches(2.05)
        left_x  = center_x - gap_from_center - circle_d / 2
        right_x = center_x + gap_from_center - circle_d / 2

        if show_labels:
            left_circle = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.OVAL, left_x, circle_y, circle_d, circle_d)
            left_circle.fill.solid()
            left_circle.fill.fore_color.rgb = RGBColor(148, 158, 174)
            left_circle.line.fill.background()
            self._centered_multiline_text(slide,
                                          left_x + Inches(0.18),
                                          circle_y + Inches(0.42),
                                          circle_d - Inches(0.36), Inches(1.6),
                                          left_text,
                                          font_name=FONT_BODY, font_size=24,
                                          color=WHITE, line_spacing=1.2)

        if show_labels:
            right_circle = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.OVAL, right_x, circle_y, circle_d, circle_d)
            right_circle.fill.solid()
            right_circle.fill.fore_color.rgb = RGBColor(176, 149, 80)
            right_circle.line.fill.background()
            self._centered_multiline_text(slide,
                                          right_x + Inches(0.18),
                                          circle_y + Inches(0.42),
                                          circle_d - Inches(0.36), Inches(1.6),
                                          right_text,
                                          font_name=FONT_BODY, font_size=24,
                                          color=WHITE, line_spacing=1.2)

        if show_labels:
            self._textbox(slide,
                          center_x - Inches(0.75), Inches(2.70),
                          Inches(1.5), Inches(0.6), "➡︎",
                          font_name=FONT_TITLE, font_size=60, color=SECONDARY,
                          align=PP_ALIGN.CENTER, word_wrap=False)

        self._centered_multiline_text(slide,
                                      Inches(3.20), Inches(5.70),
                                      Inches(6.9), Inches(0.6),
                                      bottom_message,
                                      font_name=FONT_BODY, font_size=BTM_MSG_PT,
                                      color=WHITE, line_spacing=1.2)

    # --------------------------------------------------
    # 5. topicchange_slide
    # --------------------------------------------------
    def topicchange_slide(self, title, bullet_lines, page_no=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, TOPIC_BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, None, auto_pno)

        card_w = Inches(9.8)
        card_h = Inches(4.2)
        card_x = (self.prs.slide_width - card_w) / 2
        card_y = Inches(1.55)
        self._shadow_card(slide, card_x, card_y, card_w, card_h, radius=False)
        self._multiline(slide,
                        card_x + Inches(0.45), card_y + Inches(0.45),
                        card_w - Inches(0.90), card_h - Inches(0.90),
                        bullet_lines,
                        font_size=22, line_spacing=1.35,
                        bullet=True, word_wrap=False)

    # --------------------------------------------------
    # 6. workflow_slide  ※ 複数行body対応
    # --------------------------------------------------
    def workflow_slide(self, title, subtitle,
                       left_top_label, left_top_body,
                       right_top_label, right_top_body,
                       left_bottom, center_bottom, right_bottom,
                       reference_text="", page_no=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno)

        slide_width = self.prs.slide_width
        card_w = Inches(4.6)
        card_h = Inches(2.2)
        top_y  = Inches(1.40)
        left_x  = Inches(0.50)
        right_x = slide_width - Inches(0.50) - card_w

        self._shadow_card(slide, left_x, top_y, card_w, card_h, radius=False)
        self._textbox(slide, left_x + Inches(0.35), top_y + Inches(0.18),
                      Inches(1.2), Inches(0.35),
                      left_top_label, font_name=FONT_TITLE, font_size=BODY_PT,
                      color=ACCENT, bold=True, word_wrap=False)
        self._centered_multiline_text(slide,
                                      left_x + Inches(0.35),
                                      top_y + Inches(0.70),
                                      card_w - Inches(0.70), Inches(1.3),
                                      left_top_body,
                                      font_name=FONT_BODY, font_size=BODY_PT,
                                      color=TEXT, line_spacing=1.2)

        self._shadow_card(slide, right_x, top_y, card_w, card_h, radius=False)
        self._textbox(slide, right_x + Inches(0.35), top_y + Inches(0.18),
                      Inches(1.4), Inches(0.35),
                      right_top_label, font_name=FONT_TITLE, font_size=BODY_PT,
                      color=ACCENT, bold=True, word_wrap=False)
        self._centered_multiline_text(slide,
                                      right_x + Inches(0.35),
                                      top_y + Inches(0.70),
                                      card_w - Inches(0.70), Inches(1.3),
                                      right_top_body,
                                      font_name=FONT_BODY, font_size=BODY_PT,
                                      color=TEXT, line_spacing=1.2)

        panel_w = Inches(11.4)
        panel_h = Inches(2.80)
        panel_x = (slide_width - panel_w) / 2
        panel_y = Inches(4.50)
        self._rect(slide, panel_x, panel_y, panel_w, panel_h,
                   WHITE, line=RGBColor(216, 220, 224), radius=False)

        block_y = panel_y + Inches(0.85)
        block_w = Inches(2.8)
        left_bx   = panel_x + Inches(0.60)
        center_bx = panel_x + panel_w / 2 - block_w / 2
        right_bx  = panel_x + panel_w - Inches(0.60) - block_w

        for bx, txt in [(left_bx, left_bottom),
                        (center_bx, center_bottom),
                        (right_bx, right_bottom)]:
            self._centered_multiline_text(slide,
                                          bx, block_y,
                                          block_w, Inches(1.60),
                                          txt,
                                          font_name=FONT_TITLE,
                                          font_size=BODY_PT,
                                          color=TEXT, line_spacing=1.2)

        self._textbox(slide,
                      panel_x + Inches(3.20), block_y + Inches(0.40),
                      Inches(0.6), Inches(0.5), "▶",
                      font_name=FONT_BODY, font_size=30, color=ACCENT,
                      align=PP_ALIGN.CENTER, word_wrap=False)
        self._textbox(slide,
                      panel_x + Inches(7.00), block_y + Inches(0.40),
                      Inches(0.6), Inches(0.5), "▶",
                      font_name=FONT_BODY, font_size=30, color=ACCENT,
                      align=PP_ALIGN.CENTER, word_wrap=False)

        self._textbox(slide,
                      left_x + Inches(1.25), Inches(3.55),
                      Inches(0.8), Inches(0.5), "⬇",
                      font_name=FONT_TITLE, font_size=60, color=ACCENT,
                      align=PP_ALIGN.CENTER, word_wrap=False)
        self._textbox(slide,
                      right_x + Inches(1.25), Inches(3.55),
                      Inches(0.8), Inches(0.5), "⬆︎",
                      font_name=FONT_TITLE, font_size=60, color=ACCENT,
                      align=PP_ALIGN.CENTER, word_wrap=False)

        if reference_text:
            self._textbox(slide,
                          panel_x + panel_w - Inches(1.7),
                          panel_y + panel_h - Inches(0.35),
                          Inches(1.4), Inches(0.22),
                          reference_text,
                          font_name=FONT_BODY, font_size=REF_PT, color=MUTED,
                          align=PP_ALIGN.RIGHT, word_wrap=False)

    # --------------------------------------------------
    # 7. two_column_cards_slide
    # --------------------------------------------------
    def two_column_cards_slide(self, title, subtitle,
                                left_title, left_body,
                                right_title, right_body,
                                bottom_message=None, page_no=None,
                                reference_text=None,
                                left_image_path=None,
                                right_image_path=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno)

        card_w = Inches(5.6)
        card_h = Inches(3.4)
        gap    = Inches(0.5)
        total_w = card_w * 2 + gap
        left_x  = (self.prs.slide_width - total_w) / 2
        right_x = left_x + card_w + gap
        y = Inches(1.55)

        self._shadow_card(slide, left_x, y, card_w, card_h, radius=False)
        self._rect(slide, left_x, y, card_w, Inches(0.15), ACCENT,
                   line=None, radius=False)
        self._textbox(slide, left_x + Inches(0.25), y + Inches(0.25),
                      card_w - Inches(0.50), Inches(0.40),
                      left_title, font_name=FONT_TITLE, font_size=22,
                      color=TEXT, bold=True, align=PP_ALIGN.LEFT,
                      word_wrap=False)
        self._centered_multiline_text(slide,
                                      left_x + Inches(0.25),
                                      y + Inches(0.78),
                                      card_w - Inches(0.50),
                                      card_h - Inches(1.00),
                                      left_body,
                                      font_name=FONT_BODY, font_size=20,
                                      color=TEXT, line_spacing=1.3)

        self._shadow_card(slide, right_x, y, card_w, card_h, radius=False)
        self._rect(slide, right_x, y, card_w, Inches(0.15), SECONDARY,
                   line=None, radius=False)
        self._textbox(slide, right_x + Inches(0.25), y + Inches(0.25),
                      card_w - Inches(0.50), Inches(0.40),
                      right_title, font_name=FONT_TITLE, font_size=22,
                      color=TEXT, bold=True, align=PP_ALIGN.LEFT,
                      word_wrap=False)
        self._centered_multiline_text(slide,
                                      right_x + Inches(0.25),
                                      y + Inches(0.78),
                                      card_w - Inches(0.50),
                                      card_h - Inches(1.00),
                                      right_body,
                                      font_name=FONT_BODY, font_size=20,
                                      color=TEXT, line_spacing=1.3)

        # オプション: カード内画像（グラフ等）をカード上部に配置
        for cx, path in [(left_x, left_image_path), (right_x, right_image_path)]:
            if path:
                slide.shapes.add_picture(path, cx + Inches(0.15), y + Inches(0.20),
                                         width=card_w - Inches(0.30),
                                         height=card_h - Inches(0.30))

        if bottom_message:
            self._bottom_message_card(slide, bottom_message)

        if reference_text:
            self._textbox(slide,
                          self.prs.slide_width - Inches(3.0), Inches(5.25),
                          Inches(2.7), Inches(0.25),
                          reference_text,
                          font_name=FONT_BODY, font_size=REF_PT, color=MUTED,
                          align=PP_ALIGN.RIGHT, word_wrap=False)

    # --------------------------------------------------
    # 8. three_column_cards_slide
    # --------------------------------------------------
    def three_column_cards_slide(self, title, subtitle,
                                  card1_title, card1_body,
                                  card2_title, card2_body,
                                  card3_title, card3_body,
                                  bottom_message=None, page_no=None,
                                  card_image_paths=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno)

        slide_width = self.prs.slide_width
        card_w = Inches(3.65)
        card_h = Inches(3.10)
        gap    = Inches(0.28)
        total_w = card_w * 3 + gap * 2
        start_x = (slide_width - total_w) / 2
        y = Inches(1.70)
        x1 = start_x
        x2 = x1 + card_w + gap
        x3 = x2 + card_w + gap
        top_bar_h = Inches(0.08)

        for xi, bar_color, ctitle, cbody in [
            (x1, ACCENT,     card1_title, card1_body),
            (x2, SECONDARY,  card2_title, card2_body),
            (x3, MUTED,      card3_title, card3_body),
        ]:
            self._shadow_card(slide, xi, y, card_w, card_h, radius=False)
            self._rect(slide, xi, y, card_w, top_bar_h, bar_color,
                       line=None, radius=False)
            self._textbox(slide,
                          xi + Inches(0.22), y + Inches(0.22),
                          card_w - Inches(0.44), Inches(0.35),
                          ctitle, font_name=FONT_TITLE, font_size=22,
                          color=TEXT, bold=True, align=PP_ALIGN.LEFT,
                          word_wrap=False)
            self._centered_multiline_text(slide,
                                          xi + Inches(0.22),
                                          y + Inches(0.72),
                                          card_w - Inches(0.44),
                                          card_h - Inches(0.95),
                                          cbody,
                                          font_name=FONT_BODY, font_size=18,
                                          color=TEXT, line_spacing=1.3)

        # オプション: カード画像 (アイコン等) を各カード下部に配置
        if card_image_paths:
            img_h = Inches(1.80)
            img_y = y + card_h - img_h - Inches(0.10)
            for xi, path in zip([x1, x2, x3], (card_image_paths or [])[:3]):
                if path:
                    slide.shapes.add_picture(path, xi + Inches(0.20), img_y,
                                             width=card_w - Inches(0.40),
                                             height=img_h)

        if bottom_message:
            self._bottom_message_card(slide, bottom_message,
                                      w=Inches(7.0), h=Inches(1.1),
                                      y=Inches(5.95))

    # --------------------------------------------------
    # 9. conclusion_slide
    # --------------------------------------------------
    def conclusion_slide(self, title, main_message,
                         left_title, left_body_lines, left_footer,
                         right_title, right_body_lines, right_footer,
                         bottom_message, sub_message=None, page_no=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, DARK_BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, None, auto_pno,
                           title_color=WHITE,
                           subtitle_color=RGBColor(210, 214, 220))

        self._textbox(slide, Inches(2.1), Inches(1.45),
                      Inches(9.2), Inches(0.75), main_message,
                      font_name=FONT_TITLE, font_size=28, color=WHITE,
                      bold=True, align=PP_ALIGN.CENTER, word_wrap=True)

        if sub_message:
            self._textbox(slide, Inches(1.5), Inches(2.25),
                          Inches(10.2), Inches(0.70), sub_message,
                          font_name=FONT_BODY, font_size=20, color=SECONDARY,
                          bold=False, align=PP_ALIGN.CENTER, word_wrap=True)

        card_w = Inches(5.75)
        card_h = Inches(2.45)
        gap    = Inches(0.35)
        total_w = card_w * 2 + gap
        left_x  = (self.prs.slide_width - total_w) / 2
        right_x = left_x + card_w + gap
        card_y  = Inches(2.35) if not sub_message else Inches(3.05)

        self._shadow_card(slide, left_x, card_y, card_w, card_h, radius=False)
        self._rect(slide, left_x, card_y, Inches(0.15), card_h, ACCENT,
                   line=None, radius=False)
        self._textbox(slide,
                      left_x + Inches(0.42), card_y + Inches(0.28),
                      Inches(4.5), Inches(0.38),
                      left_title, font_name=FONT_TITLE, font_size=24,
                      color=RGBColor(0, 0, 0), bold=True, word_wrap=False)
        self._multiline(slide,
                        left_x + Inches(0.42), card_y + Inches(0.82),
                        Inches(4.9), Inches(1.00),
                        left_body_lines, font_name=FONT_BODY, font_size=BODY_PT,
                        color=RGBColor(0, 0, 0), line_spacing=1.2, bullet=False)
        self._textbox(slide,
                      left_x + Inches(0.42), card_y + Inches(1.86),
                      Inches(4.8), Inches(0.30),
                      left_footer, font_name=FONT_BODY, font_size=REF_PT,
                      color=MUTED, word_wrap=False)

        self._shadow_card(slide, right_x, card_y, card_w, card_h, radius=False)
        self._rect(slide, right_x, card_y, Inches(0.15), card_h, SECONDARY,
                   line=None, radius=False)
        self._textbox(slide,
                      right_x + Inches(0.42), card_y + Inches(0.28),
                      Inches(4.5), Inches(0.38),
                      right_title, font_name=FONT_TITLE, font_size=24,
                      color=RGBColor(0, 0, 0), bold=True, word_wrap=False)
        self._multiline(slide,
                        right_x + Inches(0.42), card_y + Inches(0.82),
                        Inches(4.9), Inches(1.00),
                        right_body_lines, font_name=FONT_BODY, font_size=BODY_PT,
                        color=RGBColor(0, 0, 0), line_spacing=1.2, bullet=False)
        self._textbox(slide,
                      right_x + Inches(0.42), card_y + Inches(1.86),
                      Inches(4.8), Inches(0.30),
                      right_footer, font_name=FONT_BODY, font_size=REF_PT,
                      color=MUTED, word_wrap=False)

        self._bottom_message_card(slide, bottom_message,
                                   w=Inches(7), h=Inches(1.15), y=Inches(5.95))

    # ==========================================================
    # ▼▼▼  NEW METHODS in v4  ▼▼▼
    # ==========================================================

    # --------------------------------------------------
    # 10. comparison_slide  【新規】
    #     従来手法（左・縦積みリスト）vs 本手法（右・縦積みリスト）
    #     中央に画像ゾーン or テキスト
    # --------------------------------------------------
    def comparison_slide(self, title, subtitle,
                         left_title, left_items,
                         right_title, right_items,
                         center_image_path=None,
                         bottom_message=None,
                         reference_text=None,
                         page_no=None):
        """
        従来アプローチ vs 本手法の対比スライド。

        left_items / right_items : list of str（各項目テキスト）
        center_image_path        : 中央に挟む画像（任意）
        """
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno)

        panel_y = Inches(1.40)
        panel_h = Inches(4.50)

        # --- 左パネル（従来）---
        lw = Inches(4.20)
        lx = Inches(0.45)
        self._shadow_card(slide, lx, panel_y, lw, panel_h, radius=False)
        self._rect(slide, lx, panel_y, lw, Inches(0.08), MUTED,
                   line=None, radius=False)
        self._textbox(slide,
                      lx + Inches(0.25), panel_y + Inches(0.20),
                      lw - Inches(0.50), Inches(0.40),
                      left_title, font_name=FONT_TITLE, font_size=22,
                      color=TEXT, bold=True, align=PP_ALIGN.LEFT,
                      word_wrap=False)
        self._multiline(slide,
                        lx + Inches(0.25), panel_y + Inches(0.75),
                        lw - Inches(0.50), panel_h - Inches(1.0),
                        left_items, font_name=FONT_BODY, font_size=18,
                        color=TEXT, line_spacing=1.4, bullet=False,
                        word_wrap=True)

        # --- 中央矢印 ---
        cx = lx + lw + Inches(0.15)
        self._textbox(slide,
                      cx, panel_y + panel_h / 2 - Inches(0.35),
                      Inches(0.75), Inches(0.7), "→",
                      font_name=FONT_TITLE, font_size=48, color=ACCENT,
                      align=PP_ALIGN.CENTER, word_wrap=False)

        # --- 右パネル（本手法）---
        rw = Inches(4.20)
        rx = cx + Inches(0.80)
        self._shadow_card(slide, rx, panel_y, rw, panel_h, radius=False)
        self._rect(slide, rx, panel_y, rw, Inches(0.08), ACCENT,
                   line=None, radius=False)
        self._textbox(slide,
                      rx + Inches(0.25), panel_y + Inches(0.20),
                      rw - Inches(0.50), Inches(0.40),
                      right_title, font_name=FONT_TITLE, font_size=22,
                      color=TEXT, bold=True, align=PP_ALIGN.LEFT,
                      word_wrap=False)
        self._multiline(slide,
                        rx + Inches(0.25), panel_y + Inches(0.75),
                        rw - Inches(0.50), panel_h - Inches(1.0),
                        right_items, font_name=FONT_BODY, font_size=18,
                        color=TEXT, line_spacing=1.4, bullet=False,
                        word_wrap=True)

        # --- 右端・画像ゾーン ---
        if center_image_path:
            img_x = rx + rw + Inches(0.20)
            img_w = self.prs.slide_width - img_x - Inches(0.30)
            slide.shapes.add_picture(center_image_path, img_x, panel_y,
                                     width=img_w, height=panel_h)

        if bottom_message:
            self._bottom_message_card(slide, bottom_message)

        if reference_text:
            self._textbox(slide,
                          self.prs.slide_width - Inches(3.5), Inches(6.80),
                          Inches(3.2), Inches(0.25),
                          reference_text,
                          font_name=FONT_BODY, font_size=REF_PT, color=MUTED,
                          align=PP_ALIGN.RIGHT, word_wrap=False)

    # --------------------------------------------------
    # 11. overview_image_slide  【新規】
    #     左：番号付き項目リスト、右：3枚画像縦並び
    # --------------------------------------------------
    def overview_image_slide(self, title, numbered_items,
                              image_paths=None,
                              page_no=None):
        """
        全体像スライド。左に番号付き項目リスト（最大5項目）、
        右に画像を最大3枚縦並び表示。

        numbered_items : list of (str, str)  # (番号ラベル, 説明テキスト)
        image_paths    : list of str（最大3枚）
        """
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, None, auto_pno)

        # --- 左テキストゾーン ---
        lx = Inches(0.65)
        ly = Inches(1.45)
        lw = Inches(6.80)

        for idx, (num_label, desc) in enumerate(numbered_items):
            item_y = ly + idx * Inches(1.10)
            # 番号バッジ
            self._rect(slide, lx, item_y, Inches(0.50), Inches(0.50),
                       ACCENT, line=None, radius=True)
            self._textbox(slide, lx, item_y, Inches(0.50), Inches(0.50),
                          num_label,
                          font_name=FONT_TITLE, font_size=20, color=WHITE,
                          bold=True, align=PP_ALIGN.CENTER,
                          valign=MSO_VERTICAL_ANCHOR.MIDDLE, word_wrap=False)
            # テキスト
            self._multiline(slide,
                            lx + Inches(0.65), item_y + Inches(0.05),
                            lw - Inches(0.65), Inches(0.90),
                            desc if isinstance(desc, list) else [desc],
                            font_name=FONT_BODY, font_size=20,
                            color=TEXT, line_spacing=1.3, word_wrap=True)

        # --- 右画像ゾーン ---
        if image_paths:
            img_x = Inches(7.80)
            img_w = Inches(5.00)
            n = len(image_paths)
            total_h = Inches(5.60)
            img_h   = total_h / n
            for i, path in enumerate(image_paths[:3]):
                slide.shapes.add_picture(
                    path,
                    img_x, Inches(1.35) + i * img_h,
                    width=img_w, height=img_h - Inches(0.10))

    # --------------------------------------------------
    # 12. detail_comparison_slide  【新規】
    #     上段：Input/Output カード
    #     下段：左右テキスト詳細比較（ラベル付き）
    # --------------------------------------------------
    def detail_comparison_slide(self, title, subtitle,
                                 input_label, input_body,
                                 output_label, output_body,
                                 left_label, left_body_lines,
                                 right_label, right_body_lines,
                                 bottom_message=None,
                                 reference_text=None,
                                 page_no=None,
                                 input_image_path=None,
                                 output_image_path=None):
        """
        逆解析など Input→Output + 左右詳細比較のスライド。

        left_label / right_label : 比較項目のラベル（例: "これまで RML", "今年度 REMC"）
        left_body_lines / right_body_lines : list of str
        """
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno)

        slide_width = self.prs.slide_width

        # --- 上段 IO カード ---
        card_w = Inches(4.6)
        card_h = Inches(1.75)
        top_y  = Inches(1.35)
        left_x  = Inches(0.50)
        right_x = slide_width - Inches(0.50) - card_w

        for cx, lbl, body in [(left_x, input_label, input_body),
                               (right_x, output_label, output_body)]:
            self._shadow_card(slide, cx, top_y, card_w, card_h, radius=False)
            self._textbox(slide, cx + Inches(0.30), top_y + Inches(0.15),
                          Inches(1.2), Inches(0.30),
                          lbl, font_name=FONT_TITLE, font_size=18,
                          color=ACCENT, bold=True, word_wrap=False)
            self._centered_multiline_text(slide,
                                          cx + Inches(0.30),
                                          top_y + Inches(0.55),
                                          card_w - Inches(0.60),
                                          Inches(1.0),
                                          body,
                                          font_name=FONT_BODY, font_size=18,
                                          color=TEXT, line_spacing=1.2)

        # オプション: IO カードに画像を挿入
        for cx, path in [(left_x, input_image_path), (right_x, output_image_path)]:
            if path:
                slide.shapes.add_picture(path, cx + Inches(0.15),
                                         top_y + Inches(0.10),
                                         width=card_w - Inches(0.30),
                                         height=card_h - Inches(0.20))

        # IO 間の矢印（中央）
        self._textbox(slide,
                      slide_width / 2 - Inches(0.55),
                      top_y + Inches(0.55),
                      Inches(1.1), Inches(0.6), "→",
                      font_name=FONT_TITLE, font_size=48, color=ACCENT,
                      align=PP_ALIGN.CENTER, word_wrap=False)

        # --- 下段 詳細比較パネル ---
        panel_y = top_y + card_h + Inches(0.30)
        panel_h = Inches(2.90)
        panel_w = Inches(11.4)
        panel_x = (slide_width - panel_w) / 2
        self._rect(slide, panel_x, panel_y, panel_w, panel_h,
                   WHITE, line=RGBColor(216, 220, 224), radius=False)

        half_w = panel_w / 2 - Inches(0.30)

        # 左カラム
        left_col_x = panel_x + Inches(0.25)
        self._rect(slide, left_col_x, panel_y + Inches(0.15),
                   half_w, Inches(0.40), MUTED, line=None, radius=True)
        self._textbox(slide, left_col_x, panel_y + Inches(0.15),
                      half_w, Inches(0.40),
                      left_label, font_name=FONT_TITLE, font_size=18,
                      color=WHITE, bold=True, align=PP_ALIGN.CENTER,
                      valign=MSO_VERTICAL_ANCHOR.MIDDLE, word_wrap=False)
        self._multiline(slide,
                        left_col_x + Inches(0.15), panel_y + Inches(0.70),
                        half_w - Inches(0.30), panel_h - Inches(0.90),
                        left_body_lines,
                        font_name=FONT_BODY, font_size=17,
                        color=TEXT, line_spacing=1.3, word_wrap=True)

        # 区切り線
        self._rect(slide, panel_x + panel_w / 2 - Inches(0.03),
                   panel_y + Inches(0.20),
                   Inches(0.06), panel_h - Inches(0.40),
                   RGBColor(216, 220, 224), line=None, radius=False)

        # 右カラム
        right_col_x = panel_x + panel_w / 2 + Inches(0.05)
        self._rect(slide, right_col_x, panel_y + Inches(0.15),
                   half_w, Inches(0.40), ACCENT, line=None, radius=True)
        self._textbox(slide, right_col_x, panel_y + Inches(0.15),
                      half_w, Inches(0.40),
                      right_label, font_name=FONT_TITLE, font_size=18,
                      color=WHITE, bold=True, align=PP_ALIGN.CENTER,
                      valign=MSO_VERTICAL_ANCHOR.MIDDLE, word_wrap=False)
        self._multiline(slide,
                        right_col_x + Inches(0.15), panel_y + Inches(0.70),
                        half_w - Inches(0.30), panel_h - Inches(0.90),
                        right_body_lines,
                        font_name=FONT_BODY, font_size=17,
                        color=TEXT, line_spacing=1.3, word_wrap=True)

        if bottom_message:
            self._bottom_message_card(slide, bottom_message,
                                      w=Inches(7.5), h=Inches(0.65),
                                      y=Inches(6.60))

        if reference_text:
            self._textbox(slide,
                          slide_width - Inches(3.0), Inches(6.62),
                          Inches(2.7), Inches(0.22),
                          reference_text,
                          font_name=FONT_BODY, font_size=REF_PT, color=MUTED,
                          align=PP_ALIGN.RIGHT, word_wrap=False)

    # --------------------------------------------------
    # 13. three_column_vertical_slide  【新規】
    #     横並び3カード（縦長・テキスト量多め）+ 右端に画像ゾーン
    # --------------------------------------------------
    def three_column_vertical_slide(self, title, subtitle,
                                     col1_title, col1_lines,
                                     col2_title, col2_lines,
                                     col3_title, col3_lines,
                                     image_path=None,
                                     bottom_message=None,
                                     reference_text=None,
                                     page_no=None):
        """
        2026年計画など、3つの柱を縦長カードで見せるスライド。
        各カラムに複数行テキストが入る。右端に補足画像を挿入可。
        """
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._set_bg(slide, BG)
        auto_pno = self._next_page(page_no)
        self._normal_title(slide, title, subtitle, auto_pno)

        slide_width = self.prs.slide_width
        card_y = Inches(1.35)
        card_h = Inches(4.80)

        if image_path:
            img_zone_w = Inches(2.90)
            usable_w   = slide_width - Inches(0.80) - img_zone_w - Inches(0.25)
        else:
            usable_w   = slide_width - Inches(0.80)

        card_w = (usable_w - Inches(0.30) * 2) / 3
        gap    = Inches(0.30)
        start_x = Inches(0.40)

        for i, (bar_color, ctitle, clines) in enumerate([
            (ACCENT,    col1_title, col1_lines),
            (SECONDARY, col2_title, col2_lines),
            (MUTED,     col3_title, col3_lines),
        ]):
            cx = start_x + i * (card_w + gap)
            self._shadow_card(slide, cx, card_y, card_w, card_h, radius=False)
            self._rect(slide, cx, card_y, card_w, Inches(0.08),
                       bar_color, line=None, radius=False)
            self._textbox(slide,
                          cx + Inches(0.20), card_y + Inches(0.18),
                          card_w - Inches(0.40), Inches(0.40),
                          ctitle, font_name=FONT_TITLE, font_size=20,
                          color=TEXT, bold=True, align=PP_ALIGN.LEFT,
                          word_wrap=False)
            self._multiline(slide,
                            cx + Inches(0.20), card_y + Inches(0.72),
                            card_w - Inches(0.40), card_h - Inches(1.0),
                            clines, font_name=FONT_BODY, font_size=17,
                            color=TEXT, line_spacing=1.35, word_wrap=True)

        if image_path:
            img_x = start_x + 3 * (card_w + gap) - gap + Inches(0.20)
            slide.shapes.add_picture(image_path, img_x, card_y,
                                     width=img_zone_w - Inches(0.10),
                                     height=card_h)

        if bottom_message:
            self._bottom_message_card(slide, bottom_message,
                                      w=Inches(7.5), h=Inches(0.65),
                                      y=Inches(6.60))

        if reference_text:
            self._textbox(slide,
                          slide_width - Inches(3.0), Inches(6.62),
                          Inches(2.7), Inches(0.22),
                          reference_text,
                          font_name=FONT_BODY, font_size=REF_PT, color=MUTED,
                          align=PP_ALIGN.RIGHT, word_wrap=False)

    # =====================================================
    # Save
    # =====================================================
    def save(self, filename="output.pptx"):
        self.prs.save(filename)
        return filename
