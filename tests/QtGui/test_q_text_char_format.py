"""
TestQTextCharFormat asks each function of QTextCharFormat what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QMap, QStringList, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QGuiApplication, QPen
from cutienator.QtGui import QTextCharFormat, QTextFormat

from tests.charon_test import CharonTest


class TestQTextCharFormat(CharonTest):
  """The functions of QTextCharFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextCharFormat(QTextFormat(2))
    self.other = QTextCharFormat()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_font_families(self) -> None:
    """What 'fontFamilies' answers."""
    one, other = self.one, self.other
    #  QVariant QTextCharFormat::fontFamilies() const
    self.assertAnswer(one.fontFamilies(), QVariant())
    self.assertAnswer(other.fontFamilies(), QVariant())

  def test_font_style_name(self) -> None:
    """What 'fontStyleName' answers."""
    one, other = self.one, self.other
    #  QVariant QTextCharFormat::fontStyleName() const
    self.assertAnswer(one.fontStyleName(), QVariant())
    self.assertAnswer(other.fontStyleName(), QVariant())

  def test_font_point_size(self) -> None:
    """What 'fontPointSize' answers."""
    one, other = self.one, self.other
    #  qreal QTextCharFormat::fontPointSize() const
    self.assertAnswer(one.fontPointSize(), 0.0)
    self.assertAnswer(other.fontPointSize(), 0.0)

  def test_font_weight(self) -> None:
    """What 'fontWeight' answers."""
    one, other = self.one, self.other
    #  int QTextCharFormat::fontWeight() const
    self.assertAnswer(one.fontWeight(), 400)
    self.assertAnswer(other.fontWeight(), 400)

  def test_font_italic(self) -> None:
    """What 'fontItalic' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::fontItalic() const
    self.assertAnswer(one.fontItalic(), False)
    self.assertAnswer(other.fontItalic(), False)

  def test_font_capitalization(self) -> None:
    """What 'fontCapitalization' answers."""
    one, other = self.one, self.other
    #  QFont::Capitalization QTextCharFormat::fontCapitalization() const
    self.assertAnswer(
        one.fontCapitalization(), QFont.Capitalization.MixedCase)
    self.assertAnswer(
        other.fontCapitalization(), QFont.Capitalization.MixedCase)

  def test_font_letter_spacing_type(self) -> None:
    """What 'fontLetterSpacingType' answers."""
    one, other = self.one, self.other
    #  QFont::SpacingType QTextCharFormat::fontLetterSpacingType() const
    self.assertAnswer(
        one.fontLetterSpacingType(), QFont.SpacingType.PercentageSpacing)
    self.assertAnswer(
        other.fontLetterSpacingType(), QFont.SpacingType.PercentageSpacing)

  def test_font_letter_spacing(self) -> None:
    """What 'fontLetterSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QTextCharFormat::fontLetterSpacing() const
    self.assertAnswer(one.fontLetterSpacing(), 0.0)
    self.assertAnswer(other.fontLetterSpacing(), 0.0)

  def test_font_word_spacing(self) -> None:
    """What 'fontWordSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QTextCharFormat::fontWordSpacing() const
    self.assertAnswer(one.fontWordSpacing(), 0.0)
    self.assertAnswer(other.fontWordSpacing(), 0.0)

  def test_font_underline(self) -> None:
    """What 'fontUnderline' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::fontUnderline() const
    self.assertAnswer(one.fontUnderline(), False)
    self.assertAnswer(other.fontUnderline(), False)

  def test_font_overline(self) -> None:
    """What 'fontOverline' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::fontOverline() const
    self.assertAnswer(one.fontOverline(), False)
    self.assertAnswer(other.fontOverline(), False)

  def test_font_strike_out(self) -> None:
    """What 'fontStrikeOut' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::fontStrikeOut() const
    self.assertAnswer(one.fontStrikeOut(), False)
    self.assertAnswer(other.fontStrikeOut(), False)

  def test_underline_color(self) -> None:
    """What 'underlineColor' answers."""
    one, other = self.one, self.other
    #  QColor QTextCharFormat::underlineColor() const
    self.assertAnswer(one.underlineColor(), QColor())
    self.assertAnswer(other.underlineColor(), QColor())

  def test_font_fixed_pitch(self) -> None:
    """What 'fontFixedPitch' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::fontFixedPitch() const
    self.assertAnswer(one.fontFixedPitch(), False)
    self.assertAnswer(other.fontFixedPitch(), False)

  def test_font_stretch(self) -> None:
    """What 'fontStretch' answers."""
    one, other = self.one, self.other
    #  int QTextCharFormat::fontStretch() const
    self.assertAnswer(one.fontStretch(), 0)
    self.assertAnswer(other.fontStretch(), 0)

  def test_font_style_hint(self) -> None:
    """What 'fontStyleHint' answers."""
    one, other = self.one, self.other
    #  QFont::StyleHint QTextCharFormat::fontStyleHint() const
    self.assertAnswer(one.fontStyleHint(), QFont.StyleHint.Helvetica)
    self.assertAnswer(other.fontStyleHint(), QFont.StyleHint.Helvetica)

  def test_font_style_strategy(self) -> None:
    """What 'fontStyleStrategy' answers."""
    one, other = self.one, self.other
    #  QFont::StyleStrategy QTextCharFormat::fontStyleStrategy() const
    self.assertAnswer(one.fontStyleStrategy(), QFont.StyleStrategy(0))
    self.assertAnswer(other.fontStyleStrategy(), QFont.StyleStrategy(0))

  def test_font_hinting_preference(self) -> None:
    """What 'fontHintingPreference' answers."""
    one, other = self.one, self.other
    #  QFont::HintingPreference QTextCharFormat::fontHintingPreference()
    #      const
    self.assertAnswer(
        one.fontHintingPreference(),
        QFont.HintingPreference.PreferDefaultHinting)
    self.assertAnswer(
        other.fontHintingPreference(),
        QFont.HintingPreference.PreferDefaultHinting)

  def test_font_kerning(self) -> None:
    """What 'fontKerning' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::fontKerning() const
    self.assertAnswer(one.fontKerning(), False)
    self.assertAnswer(other.fontKerning(), False)

  def test_underline_style(self) -> None:
    """What 'underlineStyle' answers."""
    one, other = self.one, self.other
    #  UnderlineStyle QTextCharFormat::underlineStyle() const
    self.assertAnswer(
        one.underlineStyle(), QTextCharFormat.UnderlineStyle.NoUnderline)
    self.assertAnswer(
        other.underlineStyle(), QTextCharFormat.UnderlineStyle.NoUnderline)

  def test_vertical_alignment(self) -> None:
    """What 'verticalAlignment' answers."""
    one, other = self.one, self.other
    #  VerticalAlignment QTextCharFormat::verticalAlignment() const
    self.assertAnswer(
        one.verticalAlignment(),
        QTextCharFormat.VerticalAlignment.AlignNormal)
    self.assertAnswer(
        other.verticalAlignment(),
        QTextCharFormat.VerticalAlignment.AlignNormal)

  def test_text_outline(self) -> None:
    """What 'textOutline' answers."""
    one, other = self.one, self.other
    #  QPen QTextCharFormat::textOutline() const
    self.assertAnswer(
        one.textOutline(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.textOutline(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QTextCharFormat::toolTip() const
    self.assertAnswer(one.toolTip(), '')
    self.assertAnswer(other.toolTip(), '')

  def test_super_script_baseline(self) -> None:
    """What 'superScriptBaseline' answers."""
    one, other = self.one, self.other
    #  qreal QTextCharFormat::superScriptBaseline() const
    self.assertAnswer(one.superScriptBaseline(), 50.0)
    self.assertAnswer(other.superScriptBaseline(), 50.0)

  def test_sub_script_baseline(self) -> None:
    """What 'subScriptBaseline' answers."""
    one, other = self.one, self.other
    #  qreal QTextCharFormat::subScriptBaseline() const
    self.assertAnswer(one.subScriptBaseline(), 16.666666666666668)
    self.assertAnswer(other.subScriptBaseline(), 16.666666666666668)

  def test_baseline_offset(self) -> None:
    """What 'baselineOffset' answers."""
    one, other = self.one, self.other
    #  qreal QTextCharFormat::baselineOffset() const
    self.assertAnswer(one.baselineOffset(), 0.0)
    self.assertAnswer(other.baselineOffset(), 0.0)

  def test_is_anchor(self) -> None:
    """What 'isAnchor' answers."""
    one, other = self.one, self.other
    #  bool QTextCharFormat::isAnchor() const
    self.assertAnswer(one.isAnchor(), False)
    self.assertAnswer(other.isAnchor(), False)

  def test_anchor_href(self) -> None:
    """What 'anchorHref' answers."""
    one, other = self.one, self.other
    #  QString QTextCharFormat::anchorHref() const
    self.assertAnswer(one.anchorHref(), '')
    self.assertAnswer(other.anchorHref(), '')

  def test_anchor_names(self) -> None:
    """What 'anchorNames' answers."""
    one, other = self.one, self.other
    #  QStringList QTextCharFormat::anchorNames() const
    self.assertAnswer(one.anchorNames(), QStringList([]))
    self.assertAnswer(other.anchorNames(), QStringList([]))

  def test_table_cell_row_span(self) -> None:
    """What 'tableCellRowSpan' answers."""
    one, other = self.one, self.other
    #  int QTextCharFormat::tableCellRowSpan() const
    self.assertAnswer(one.tableCellRowSpan(), 1)
    self.assertAnswer(other.tableCellRowSpan(), 1)

  def test_table_cell_column_span(self) -> None:
    """What 'tableCellColumnSpan' answers."""
    one, other = self.one, self.other
    #  int QTextCharFormat::tableCellColumnSpan() const
    self.assertAnswer(one.tableCellColumnSpan(), 1)
    self.assertAnswer(other.tableCellColumnSpan(), 1)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFont(const QFont &font,
    #      FontPropertiesInheritanceBehavior behavior)
    one.setFont(
        QFont('Hello World', 12),
        QTextCharFormat.FontPropertiesInheritanceBehavior.FontPropertiesAll)
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    self.assertAnswer(
        one.fontFamilies(), QVariant(QStringList(['Hello World'])))
    self.assertAnswer(one.fontStyleName(), QVariant(''))
    self.assertAnswer(one.fontPointSize(), 12.0)
    self.assertAnswer(one.fontStyleHint(), QFont.StyleHint.AnyStyle)
    self.assertAnswer(
        one.fontStyleStrategy(), QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(one.fontKerning(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 21)
    other.setFont(
        QFont('abcdefgh', 9, 75),
        QTextCharFormat.FontPropertiesInheritanceBehavior.FontPropertiesAll)
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))
    self.assertAnswer(
        other.fontFamilies(), QVariant(QStringList(['abcdefgh'])))
    self.assertAnswer(other.fontStyleName(), QVariant(''))
    self.assertAnswer(other.fontPointSize(), 9.0)
    self.assertAnswer(other.fontWeight(), 75)
    self.assertAnswer(other.fontStyleHint(), QFont.StyleHint.AnyStyle)
    self.assertAnswer(
        other.fontStyleStrategy(), QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(other.fontKerning(), True)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.propertyCount(), 21)
    one.setFont(QFont('Hello World', 12))

  def test_set_font_family(self) -> None:
    """What 'setFontFamily' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontFamily(const QString &family)
    one.setFontFamily('Hello World')
    self.assertAnswer(one.font(), QFont('Hello World', 9, 400, False))
    self.assertAnswer(
        one.fontFamilies(), QVariant(QStringList(['Hello World'])))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({8167: QVariant(QStringList(['Hello World']))}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontFamily('abcdefgh')
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 400, False))
    self.assertAnswer(
        other.fontFamilies(), QVariant(QStringList(['abcdefgh'])))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({8167: QVariant(QStringList(['abcdefgh']))}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_families(self) -> None:
    """What 'setFontFamilies' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontFamilies(const QStringList &families)
    one.setFontFamilies(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.fontFamilies(),
        QVariant(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant](
            {
                8167: QVariant(
                    QStringList(
                        ['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontFamilies(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.fontFamilies(),
        QVariant(QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {
                8167: QVariant(
                    QStringList(
                        ['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_style_name(self) -> None:
    """What 'setFontStyleName' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontStyleName(const QString &styleName)
    one.setFontStyleName('Hello World')
    self.assertAnswer(one.fontStyleName(), QVariant('Hello World'))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({8168: QVariant('Hello World')}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontStyleName('abcdefgh')
    self.assertAnswer(other.fontStyleName(), QVariant('abcdefgh'))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({8168: QVariant('abcdefgh')}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_point_size(self) -> None:
    """What 'setFontPointSize' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontPointSize(qreal size)
    one.setFontPointSize(1.5)
    self.assertAnswer(one.fontPointSize(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8193: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontPointSize(0.25)
    self.assertAnswer(other.fontPointSize(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8193: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_weight(self) -> None:
    """What 'setFontWeight' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontWeight(int weight)
    one.setFontWeight(2)
    self.assertAnswer(one.fontWeight(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8195: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontWeight(3)
    self.assertAnswer(other.fontWeight(), 3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8195: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_italic(self) -> None:
    """What 'setFontItalic' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontItalic(bool italic)
    one.setFontItalic(True)
    self.assertAnswer(one.fontItalic(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8196: QVariant(True)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontItalic(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8196: QVariant(False)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_capitalization(self) -> None:
    """What 'setFontCapitalization' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontCapitalization(QFont::Capitalization
    #      capitalization)
    one.setFontCapitalization(QFont.Capitalization.AllUppercase)
    self.assertAnswer(
        one.fontCapitalization(), QFont.Capitalization.AllUppercase)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8160: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontCapitalization(QFont.Capitalization.Capitalize)
    self.assertAnswer(
        other.fontCapitalization(), QFont.Capitalization.Capitalize)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8160: QVariant(4)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_letter_spacing_type(self) -> None:
    """What 'setFontLetterSpacingType' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontLetterSpacingType(QFont::SpacingType
    #      letterSpacingType)
    one.setFontLetterSpacingType(QFont.SpacingType.AbsoluteSpacing)
    self.assertAnswer(
        one.fontLetterSpacingType(), QFont.SpacingType.AbsoluteSpacing)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8169: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontLetterSpacingType(QFont.SpacingType.AbsoluteSpacing)
    self.assertAnswer(
        other.fontLetterSpacingType(), QFont.SpacingType.AbsoluteSpacing)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8169: QVariant(1)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_letter_spacing(self) -> None:
    """What 'setFontLetterSpacing' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontLetterSpacing(qreal spacing)
    one.setFontLetterSpacing(1.5)
    self.assertAnswer(one.fontLetterSpacing(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8161: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontLetterSpacing(0.25)
    self.assertAnswer(other.fontLetterSpacing(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8161: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_word_spacing(self) -> None:
    """What 'setFontWordSpacing' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontWordSpacing(qreal spacing)
    one.setFontWordSpacing(1.5)
    self.assertAnswer(one.fontWordSpacing(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8162: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontWordSpacing(0.25)
    self.assertAnswer(other.fontWordSpacing(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8162: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_underline(self) -> None:
    """What 'setFontUnderline' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontUnderline(bool underline)
    one.setFontUnderline(True)
    self.assertAnswer(one.fontUnderline(), True)
    self.assertAnswer(
        one.underlineStyle(), QTextCharFormat.UnderlineStyle.SingleUnderline)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8227: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontUnderline(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8227: QVariant(0)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_overline(self) -> None:
    """What 'setFontOverline' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontOverline(bool overline)
    one.setFontOverline(True)
    self.assertAnswer(one.fontOverline(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8198: QVariant(True)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontOverline(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8198: QVariant(False)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_strike_out(self) -> None:
    """What 'setFontStrikeOut' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontStrikeOut(bool strikeOut)
    one.setFontStrikeOut(True)
    self.assertAnswer(one.fontStrikeOut(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8199: QVariant(True)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontStrikeOut(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8199: QVariant(False)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_underline_color(self) -> None:
    """What 'setUnderlineColor' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setUnderlineColor(const QColor &color)
    one.setUnderlineColor(QColor(12, 34, 56))
    self.assertAnswer(one.underlineColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setUnderlineColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.underlineColor(), QColor(200, 100, 50, 128))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_fixed_pitch(self) -> None:
    """What 'setFontFixedPitch' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontFixedPitch(bool fixedPitch)
    one.setFontFixedPitch(True)
    self.assertAnswer(one.fontFixedPitch(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8200: QVariant(True)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontFixedPitch(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8200: QVariant(False)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_stretch(self) -> None:
    """What 'setFontStretch' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontStretch(int factor)
    one.setFontStretch(2)
    self.assertAnswer(one.fontStretch(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8170: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontStretch(3)
    self.assertAnswer(other.fontStretch(), 3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8170: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_style_hint(self) -> None:
    """What 'setFontStyleHint' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontStyleHint(QFont::StyleHint hint,
    #      QFont::StyleStrategy strategy)
    one.setFontStyleHint(
        QFont.StyleHint.Times, QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(one.fontStyleHint(), QFont.StyleHint.Times)
    self.assertAnswer(
        one.fontStyleStrategy(), QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({8163: QVariant(1), 8164: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 2)
    other.setFontStyleHint(
        QFont.StyleHint.Fantasy, QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(other.fontStyleHint(), QFont.StyleHint.Fantasy)
    self.assertAnswer(
        other.fontStyleStrategy(), QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({8163: QVariant(8), 8164: QVariant(32768)}))
    self.assertAnswer(other.propertyCount(), 2)
    one.setFontStyleHint(QFont.StyleHint.Times)

  def test_set_font_style_strategy(self) -> None:
    """What 'setFontStyleStrategy' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontStyleStrategy(QFont::StyleStrategy
    #      strategy)
    one.setFontStyleStrategy(QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(
        one.fontStyleStrategy(), QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8164: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontStyleStrategy(QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(
        other.fontStyleStrategy(), QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8164: QVariant(32768)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_hinting_preference(self) -> None:
    """What 'setFontHintingPreference' answers."""
    one, other = self.one, self.other
    #  void
    #      QTextCharFormat::setFontHintingPreference(QFont::HintingPreference
    #      hintingPreference)
    one.setFontHintingPreference(QFont.HintingPreference.PreferNoHinting)
    self.assertAnswer(
        one.fontHintingPreference(), QFont.HintingPreference.PreferNoHinting)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8166: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontHintingPreference(QFont.HintingPreference.PreferFullHinting)
    self.assertAnswer(
        other.fontHintingPreference(),
        QFont.HintingPreference.PreferFullHinting)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8166: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_font_kerning(self) -> None:
    """What 'setFontKerning' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setFontKerning(bool enable)
    one.setFontKerning(True)
    self.assertAnswer(one.fontKerning(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8165: QVariant(True)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setFontKerning(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8165: QVariant(False)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_underline_style(self) -> None:
    """What 'setUnderlineStyle' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setUnderlineStyle(UnderlineStyle style)
    one.setUnderlineStyle(QTextCharFormat.UnderlineStyle.SingleUnderline)
    self.assertAnswer(one.fontUnderline(), True)
    self.assertAnswer(
        one.underlineStyle(), QTextCharFormat.UnderlineStyle.SingleUnderline)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({8197: QVariant(True), 8227: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 2)
    other.setUnderlineStyle(
        QTextCharFormat.UnderlineStyle.SpellCheckUnderline)
    self.assertAnswer(
        other.underlineStyle(),
        QTextCharFormat.UnderlineStyle.SpellCheckUnderline)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({8197: QVariant(False), 8227: QVariant(7)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_vertical_alignment(self) -> None:
    """What 'setVerticalAlignment' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setVerticalAlignment(VerticalAlignment
    #      alignment)
    one.setVerticalAlignment(
        QTextCharFormat.VerticalAlignment.AlignSuperScript)
    self.assertAnswer(
        one.verticalAlignment(),
        QTextCharFormat.VerticalAlignment.AlignSuperScript)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8225: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setVerticalAlignment(
        QTextCharFormat.VerticalAlignment.AlignBaseline)
    self.assertAnswer(
        other.verticalAlignment(),
        QTextCharFormat.VerticalAlignment.AlignBaseline)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8225: QVariant(6)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_text_outline(self) -> None:
    """What 'setTextOutline' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setTextOutline(const QPen &pen)
    one.setTextOutline(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.textOutline(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setTextOutline(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.textOutline(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setToolTip(const QString &tip)
    one.setToolTip('Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({8228: QVariant('Hello World')}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setToolTip('abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({8228: QVariant('abcdefgh')}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_super_script_baseline(self) -> None:
    """What 'setSuperScriptBaseline' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setSuperScriptBaseline(qreal baseline)
    one.setSuperScriptBaseline(1.5)
    self.assertAnswer(one.superScriptBaseline(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8229: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setSuperScriptBaseline(0.25)
    self.assertAnswer(other.superScriptBaseline(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8229: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_sub_script_baseline(self) -> None:
    """What 'setSubScriptBaseline' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setSubScriptBaseline(qreal baseline)
    one.setSubScriptBaseline(1.5)
    self.assertAnswer(one.subScriptBaseline(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8230: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setSubScriptBaseline(0.25)
    self.assertAnswer(other.subScriptBaseline(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8230: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_baseline_offset(self) -> None:
    """What 'setBaselineOffset' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setBaselineOffset(qreal baseline)
    one.setBaselineOffset(1.5)
    self.assertAnswer(one.baselineOffset(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8231: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBaselineOffset(0.25)
    self.assertAnswer(other.baselineOffset(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8231: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_anchor(self) -> None:
    """What 'setAnchor' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setAnchor(bool anchor)
    one.setAnchor(True)
    self.assertAnswer(one.isAnchor(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({8240: QVariant(True)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setAnchor(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({8240: QVariant(False)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_anchor_href(self) -> None:
    """What 'setAnchorHref' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setAnchorHref(const QString &value)
    one.setAnchorHref('Hello World')
    self.assertAnswer(one.anchorHref(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({8241: QVariant('Hello World')}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setAnchorHref('abcdefgh')
    self.assertAnswer(other.anchorHref(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({8241: QVariant('abcdefgh')}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_anchor_names(self) -> None:
    """What 'setAnchorNames' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setAnchorNames(const QStringList &names)
    one.setAnchorNames(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.anchorNames(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant](
            {
                8242: QVariant(
                    QStringList(
                        ['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setAnchorNames(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.anchorNames(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {
                8242: QVariant(
                    QStringList(
                        ['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_table_cell_row_span(self) -> None:
    """What 'setTableCellRowSpan' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setTableCellRowSpan(int tableCellRowSpan)
    one.setTableCellRowSpan(2)
    self.assertAnswer(one.tableCellRowSpan(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18448: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTableCellRowSpan(3)
    self.assertAnswer(other.tableCellRowSpan(), 3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({18448: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_table_cell_column_span(self) -> None:
    """What 'setTableCellColumnSpan' answers."""
    one, other = self.one, self.other
    #  void QTextCharFormat::setTableCellColumnSpan(int tableCellColumnSpan)
    one.setTableCellColumnSpan(2)
    self.assertAnswer(one.tableCellColumnSpan(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18449: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTableCellColumnSpan(3)
    self.assertAnswer(other.tableCellColumnSpan(), 3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({18449: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QTextCharFormat &a1)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x00\x00\x00\x02\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other), QByteArray(b'\x00\x00\x00\x02\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QTextCharFormat answers."""
    one, other = self.one, self.other
    #  QTextCharFormat::QTextCharFormat()
    made = QTextCharFormat()
    #  QTextCharFormat::QTextCharFormat(const QTextCharFormat &other)
    made = QTextCharFormat(other)
    made = QTextCharFormat(one)
    #  QTextCharFormat::QTextCharFormat(const QTextFormat &fmt)
    made = QTextCharFormat(QTextFormat(2))
    made = QTextCharFormat(QTextFormat(1))
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
