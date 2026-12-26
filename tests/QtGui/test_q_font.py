"""
TestQFont asks each function of QFont what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QStringList
from cutienator.QtGui import QFont, QGuiApplication, QPicture

from tests.charon_test import CharonTest


class TestQFont(CharonTest):
  """The functions of QFont."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFont('Hello World', 12)
    self.other = QFont('abcdefgh', 9, 75)

  def test_substitute(self) -> None:
    """What 'substitute' answers."""
    #  QString QFont::substitute(const QString &a0)
    self.assertAnswer(QFont.substitute('Hello World'), 'Hello World')
    self.assertAnswer(QFont.substitute('abcdefgh'), 'abcdefgh')

  def test_substitutes(self) -> None:
    """What 'substitutes' answers."""
    #  QStringList QFont::substitutes(const QString &a0)
    self.assertAnswer(QFont.substitutes('Hello World'), QStringList([]))
    self.assertAnswer(QFont.substitutes('abcdefgh'), QStringList([]))

  def test_substitutions(self) -> None:
    """What 'substitutions' answers."""
    #  QStringList QFont::substitutions()
    self.assertAnswer(QFont.substitutions(), QStringList([]))

  def test_family(self) -> None:
    """What 'family' answers."""
    one, other = self.one, self.other
    #  QString QFont::family() const
    self.assertAnswer(one.family(), 'Hello World')
    self.assertAnswer(other.family(), 'abcdefgh')

  def test_families(self) -> None:
    """What 'families' answers."""
    one, other = self.one, self.other
    #  QStringList QFont::families() const
    self.assertAnswer(one.families(), QStringList(['Hello World']))
    self.assertAnswer(other.families(), QStringList(['abcdefgh']))

  def test_style_name(self) -> None:
    """What 'styleName' answers."""
    one, other = self.one, self.other
    #  QString QFont::styleName() const
    self.assertAnswer(one.styleName(), '')
    self.assertAnswer(other.styleName(), '')

  def test_point_size(self) -> None:
    """What 'pointSize' answers."""
    one, other = self.one, self.other
    #  int QFont::pointSize() const
    self.assertAnswer(one.pointSize(), 12)
    self.assertAnswer(other.pointSize(), 9)

  def test_point_size_f(self) -> None:
    """What 'pointSizeF' answers."""
    one, other = self.one, self.other
    #  qreal QFont::pointSizeF() const
    self.assertAnswer(one.pointSizeF(), 12.0)
    self.assertAnswer(other.pointSizeF(), 9.0)

  def test_pixel_size(self) -> None:
    """What 'pixelSize' answers."""
    one, other = self.one, self.other
    #  int QFont::pixelSize() const
    self.assertAnswer(one.pixelSize(), -1)
    self.assertAnswer(other.pixelSize(), -1)

  def test_weight(self) -> None:
    """What 'weight' answers."""
    one, other = self.one, self.other
    #  Weight QFont::weight() const
    self.assertAnswer(one.weight(), QFont.Weight.Normal)
    self.assertAnswer(other.weight(), QFont.Weight(75))

  def test_bold(self) -> None:
    """What 'bold' answers."""
    one, other = self.one, self.other
    #  bool QFont::bold() const
    self.assertAnswer(one.bold(), False)
    self.assertAnswer(other.bold(), False)

  def test_style(self) -> None:
    """What 'style' answers."""
    one, other = self.one, self.other
    #  Style QFont::style() const
    self.assertAnswer(one.style(), QFont.Style.StyleNormal)
    self.assertAnswer(other.style(), QFont.Style.StyleNormal)

  def test_italic(self) -> None:
    """What 'italic' answers."""
    one, other = self.one, self.other
    #  bool QFont::italic() const
    self.assertAnswer(one.italic(), False)
    self.assertAnswer(other.italic(), False)

  def test_underline(self) -> None:
    """What 'underline' answers."""
    one, other = self.one, self.other
    #  bool QFont::underline() const
    self.assertAnswer(one.underline(), False)
    self.assertAnswer(other.underline(), False)

  def test_overline(self) -> None:
    """What 'overline' answers."""
    one, other = self.one, self.other
    #  bool QFont::overline() const
    self.assertAnswer(one.overline(), False)
    self.assertAnswer(other.overline(), False)

  def test_strike_out(self) -> None:
    """What 'strikeOut' answers."""
    one, other = self.one, self.other
    #  bool QFont::strikeOut() const
    self.assertAnswer(one.strikeOut(), False)
    self.assertAnswer(other.strikeOut(), False)

  def test_fixed_pitch(self) -> None:
    """What 'fixedPitch' answers."""
    one, other = self.one, self.other
    #  bool QFont::fixedPitch() const
    self.assertAnswer(one.fixedPitch(), False)
    self.assertAnswer(other.fixedPitch(), False)

  def test_kerning(self) -> None:
    """What 'kerning' answers."""
    one, other = self.one, self.other
    #  bool QFont::kerning() const
    self.assertAnswer(one.kerning(), True)
    self.assertAnswer(other.kerning(), True)

  def test_style_hint(self) -> None:
    """What 'styleHint' answers."""
    one, other = self.one, self.other
    #  StyleHint QFont::styleHint() const
    self.assertAnswer(one.styleHint(), QFont.StyleHint.AnyStyle)
    self.assertAnswer(other.styleHint(), QFont.StyleHint.AnyStyle)

  def test_style_strategy(self) -> None:
    """What 'styleStrategy' answers."""
    one, other = self.one, self.other
    #  StyleStrategy QFont::styleStrategy() const
    self.assertAnswer(one.styleStrategy(), QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(
        other.styleStrategy(), QFont.StyleStrategy.PreferDefault)

  def test_stretch(self) -> None:
    """What 'stretch' answers."""
    one, other = self.one, self.other
    #  int QFont::stretch() const
    self.assertAnswer(one.stretch(), 0)
    self.assertAnswer(other.stretch(), 0)

  def test_letter_spacing(self) -> None:
    """What 'letterSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QFont::letterSpacing() const
    self.assertAnswer(one.letterSpacing(), 0.0)
    self.assertAnswer(other.letterSpacing(), 0.0)

  def test_letter_spacing_type(self) -> None:
    """What 'letterSpacingType' answers."""
    one, other = self.one, self.other
    #  SpacingType QFont::letterSpacingType() const
    self.assertAnswer(
        one.letterSpacingType(), QFont.SpacingType.PercentageSpacing)
    self.assertAnswer(
        other.letterSpacingType(), QFont.SpacingType.PercentageSpacing)

  def test_word_spacing(self) -> None:
    """What 'wordSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QFont::wordSpacing() const
    self.assertAnswer(one.wordSpacing(), 0.0)
    self.assertAnswer(other.wordSpacing(), 0.0)

  def test_capitalization(self) -> None:
    """What 'capitalization' answers."""
    one, other = self.one, self.other
    #  Capitalization QFont::capitalization() const
    self.assertAnswer(one.capitalization(), QFont.Capitalization.MixedCase)
    self.assertAnswer(other.capitalization(), QFont.Capitalization.MixedCase)

  def test_hinting_preference(self) -> None:
    """What 'hintingPreference' answers."""
    one, other = self.one, self.other
    #  HintingPreference QFont::hintingPreference() const
    self.assertAnswer(
        one.hintingPreference(),
        QFont.HintingPreference.PreferDefaultHinting)
    self.assertAnswer(
        other.hintingPreference(),
        QFont.HintingPreference.PreferDefaultHinting)

  def test_feature_tags(self) -> None:
    """What 'featureTags' answers."""
    one, other = self.one, self.other
    #  QList<Tag> QFont::featureTags() const
    self.assertEqual(len(one.featureTags()), 0)
    self.assertEqual(len(other.featureTags()), 0)

  def test_variable_axis_tags(self) -> None:
    """What 'variableAxisTags' answers."""
    one, other = self.one, self.other
    #  QList<Tag> QFont::variableAxisTags() const
    self.assertEqual(len(one.variableAxisTags()), 0)
    self.assertEqual(len(other.variableAxisTags()), 0)

  def test_exact_match(self) -> None:
    """What 'exactMatch' answers."""
    one, other = self.one, self.other
    #  bool QFont::exactMatch() const
    self.assertAnswer(one.exactMatch(), False)
    self.assertAnswer(other.exactMatch(), False)

  def test_is_copy_of(self) -> None:
    """What 'isCopyOf' answers."""
    one, other = self.one, self.other
    #  bool QFont::isCopyOf(const QFont &a0) const
    self.assertAnswer(one.isCopyOf(other), False)
    self.assertAnswer(other.isCopyOf(one), False)
    self.assertAnswer(one.isCopyOf(one), True)
    self.assertAnswer(other.isCopyOf(QFont('Hello World', 12)), False)

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  QString QFont::key() const
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QFont::toString() const
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_resolve(self) -> None:
    """What 'resolve' answers."""
    one, other = self.one, self.other
    #  QFont QFont::resolve(const QFont &a0) const
    self.assertAnswer(
        one.resolve(other), QFont('Hello World', 12, 75, False))
    self.assertAnswer(other.resolve(one), QFont('abcdefgh', 9, 75, False))

  def test_resolve_mask(self) -> None:
    """What 'resolveMask' answers."""
    one, other = self.one, self.other
    #  uint QFont::resolveMask() const
    self.assertAnswer(one.resolveMask(), 131074)
    self.assertAnswer(other.resolveMask(), 131122)

  def test_legacy_weight(self) -> None:
    """What 'legacyWeight' answers."""
    one, other = self.one, self.other
    #  int QFont::legacyWeight() const
    self.assertAnswer(one.legacyWeight(), 50)
    self.assertAnswer(other.legacyWeight(), 0)

  def test_set_family(self) -> None:
    """What 'setFamily' answers."""
    one, other = self.one, self.other
    #  void QFont::setFamily(const QString &a0)
    one.setFamily('Hello World')
    other.setFamily('abcdefgh')

  def test_set_families(self) -> None:
    """What 'setFamilies' answers."""
    one, other = self.one, self.other
    #  void QFont::setFamilies(const QStringList &a0)
    one.setFamilies(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.family(), 'a')
    self.assertAnswer(
        one.families(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.key(), 'a,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'a,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    other.setFamilies(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.family(), 'x')
    self.assertAnswer(
        other.families(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.key(), 'x,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'x,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_set_style_name(self) -> None:
    """What 'setStyleName' answers."""
    one, other = self.one, self.other
    #  void QFont::setStyleName(const QString &a0)
    one.setStyleName('Hello World')
    self.assertAnswer(one.styleName(), 'Hello World')
    self.assertAnswer(
        one.key(),
        'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,Hello World,0,0')
    self.assertAnswer(
        one.toString(),
        'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,Hello World,0,0')
    self.assertAnswer(one.resolveMask(), 196610)
    other.setStyleName('abcdefgh')
    self.assertAnswer(other.styleName(), 'abcdefgh')
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,abcdefgh,0,0')
    self.assertAnswer(
        other.toString(),
        'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,abcdefgh,0,0')
    self.assertAnswer(other.resolveMask(), 196658)

  def test_set_point_size(self) -> None:
    """What 'setPointSize' answers."""
    one, other = self.one, self.other
    #  void QFont::setPointSize(int a0)
    one.setPointSize(2)
    self.assertAnswer(one.pointSize(), 2)
    self.assertAnswer(one.pointSizeF(), 2.0)
    self.assertAnswer(
        one.key(), 'Hello World,2,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,2,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    other.setPointSize(3)
    self.assertAnswer(other.pointSize(), 3)
    self.assertAnswer(other.pointSizeF(), 3.0)
    self.assertAnswer(
        other.key(), 'abcdefgh,3,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,3,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_set_point_size_f(self) -> None:
    """What 'setPointSizeF' answers."""
    one, other = self.one, self.other
    #  void QFont::setPointSizeF(qreal a0)
    one.setPointSizeF(1.5)
    self.assertAnswer(one.pointSize(), 2)
    self.assertAnswer(one.pointSizeF(), 1.5)
    self.assertAnswer(
        one.key(), 'Hello World,1.5,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(),
        'Hello World,1.5,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    other.setPointSizeF(0.25)
    self.assertAnswer(other.pointSize(), 0)
    self.assertAnswer(other.pointSizeF(), 0.25)
    self.assertAnswer(
        other.key(), 'abcdefgh,0.25,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,0.25,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_set_pixel_size(self) -> None:
    """What 'setPixelSize' answers."""
    one, other = self.one, self.other
    #  void QFont::setPixelSize(int a0)
    one.setPixelSize(2)
    self.assertAnswer(one.pointSize(), -1)
    self.assertAnswer(one.pointSizeF(), -1.0)
    self.assertAnswer(one.pixelSize(), 2)
    self.assertAnswer(
        one.key(), 'Hello World,-1,2,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,-1,2,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    other.setPixelSize(3)
    self.assertAnswer(other.pointSize(), -1)
    self.assertAnswer(other.pointSizeF(), -1.0)
    self.assertAnswer(other.pixelSize(), 3)
    self.assertAnswer(
        other.key(), 'abcdefgh,-1,3,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,-1,3,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_set_weight(self) -> None:
    """What 'setWeight' answers."""
    one, other = self.one, self.other
    #  void QFont::setWeight(Weight weight)
    one.setWeight(QFont.Weight.Thin)
    self.assertAnswer(one.weight(), QFont.Weight.Thin)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,100,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,100,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131090)
    self.assertAnswer(one.legacyWeight(), 0)
    other.setWeight(QFont.Weight.Black)
    self.assertAnswer(other.weight(), QFont.Weight.Black)
    self.assertAnswer(other.bold(), True)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,900,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,900,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(other.legacyWeight(), 87)

  def test_set_bold(self) -> None:
    """What 'setBold' answers."""
    one, other = self.one, self.other
    #  void QFont::setBold(bool a0)
    one.setBold(True)
    self.assertAnswer(one.weight(), QFont.Weight.Bold)
    self.assertAnswer(one.bold(), True)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131090)
    self.assertAnswer(one.legacyWeight(), 75)
    other.setBold(False)
    self.assertAnswer(other.weight(), QFont.Weight.Normal)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(other.legacyWeight(), 50)

  def test_set_style(self) -> None:
    """What 'setStyle' answers."""
    one, other = self.one, self.other
    #  void QFont::setStyle(Style style)
    one.setStyle(QFont.Style.StyleItalic)
    self.assertAnswer(one.style(), QFont.Style.StyleItalic)
    self.assertAnswer(one.italic(), True)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131106)
    other.setStyle(QFont.Style.StyleOblique)
    self.assertAnswer(other.style(), QFont.Style.StyleOblique)
    self.assertAnswer(other.italic(), True)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,2,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,75,2,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_set_italic(self) -> None:
    """What 'setItalic' answers."""
    one, other = self.one, self.other
    #  void QFont::setItalic(bool b)
    one.setItalic(True)
    self.assertAnswer(one.style(), QFont.Style.StyleItalic)
    self.assertAnswer(one.italic(), True)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131106)
    other.setItalic(False)

  def test_set_underline(self) -> None:
    """What 'setUnderline' answers."""
    one, other = self.one, self.other
    #  void QFont::setUnderline(bool a0)
    one.setUnderline(True)
    self.assertAnswer(one.underline(), True)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,1,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,0,1,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131138)
    other.setUnderline(False)
    self.assertAnswer(other.resolveMask(), 131186)

  def test_set_overline(self) -> None:
    """What 'setOverline' answers."""
    one, other = self.one, self.other
    #  void QFont::setOverline(bool a0)
    one.setOverline(True)
    self.assertAnswer(one.overline(), True)
    self.assertAnswer(one.resolveMask(), 131202)
    other.setOverline(False)
    self.assertAnswer(other.resolveMask(), 131250)

  def test_set_strike_out(self) -> None:
    """What 'setStrikeOut' answers."""
    one, other = self.one, self.other
    #  void QFont::setStrikeOut(bool a0)
    one.setStrikeOut(True)
    self.assertAnswer(one.strikeOut(), True)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,0,1,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,0,0,1,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131330)
    other.setStrikeOut(False)
    self.assertAnswer(other.resolveMask(), 131378)

  def test_set_fixed_pitch(self) -> None:
    """What 'setFixedPitch' answers."""
    one, other = self.one, self.other
    #  void QFont::setFixedPitch(bool a0)
    one.setFixedPitch(True)
    self.assertAnswer(one.fixedPitch(), True)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,0,0,1,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,0,0,0,1,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131586)
    other.setFixedPitch(False)
    self.assertAnswer(other.resolveMask(), 131634)

  def test_set_kerning(self) -> None:
    """What 'setKerning' answers."""
    one, other = self.one, self.other
    #  void QFont::setKerning(bool a0)
    one.setKerning(True)
    self.assertAnswer(one.resolveMask(), 133122)
    other.setKerning(False)
    self.assertAnswer(other.kerning(), False)
    self.assertAnswer(other.resolveMask(), 133170)

  def test_set_style_hint(self) -> None:
    """What 'setStyleHint' answers."""
    one, other = self.one, self.other
    #  void QFont::setStyleHint(StyleHint a0, StyleStrategy a1)
    one.setStyleHint(
        QFont.StyleHint.Times, QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(one.styleHint(), QFont.StyleHint.Times)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,1,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,1,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131086)
    other.setStyleHint(
        QFont.StyleHint.Fantasy, QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(other.styleHint(), QFont.StyleHint.Fantasy)
    self.assertAnswer(
        other.styleStrategy(), QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,8,75,0,0,0,0,0,0,0,0,0,0,32768,,0,0')
    self.assertAnswer(
        other.toString(),
        'abcdefgh,9,-1,8,75,0,0,0,0,0,0,0,0,0,0,32768,,0,0')
    self.assertAnswer(other.resolveMask(), 131134)
    one.setStyleHint(QFont.StyleHint.Times)

  def test_set_style_strategy(self) -> None:
    """What 'setStyleStrategy' answers."""
    one, other = self.one, self.other
    #  void QFont::setStyleStrategy(StyleStrategy s)
    one.setStyleStrategy(QFont.StyleStrategy.PreferDefault)
    self.assertAnswer(one.resolveMask(), 131082)
    other.setStyleStrategy(QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(
        other.styleStrategy(), QFont.StyleStrategy.NoFontMerging)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,32768,,0,0')
    self.assertAnswer(
        other.toString(),
        'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,32768,,0,0')
    self.assertAnswer(other.resolveMask(), 131130)

  def test_set_stretch(self) -> None:
    """What 'setStretch' answers."""
    one, other = self.one, self.other
    #  void QFont::setStretch(int a0)
    one.setStretch(2)
    self.assertAnswer(one.stretch(), 2)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,0,2,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,0,2,1,,0,0')
    self.assertAnswer(one.resolveMask(), 132098)
    other.setStretch(3)
    self.assertAnswer(other.stretch(), 3)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,3,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,3,1,,0,0')
    self.assertAnswer(other.resolveMask(), 132146)

  def test_set_letter_spacing(self) -> None:
    """What 'setLetterSpacing' answers."""
    one, other = self.one, self.other
    #  void QFont::setLetterSpacing(SpacingType type, qreal spacing)
    one.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, 1.5)
    self.assertAnswer(one.letterSpacing(), 1.5)
    self.assertAnswer(
        one.letterSpacingType(), QFont.SpacingType.AbsoluteSpacing)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,0,0,0,0,0,1,1.5,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(),
        'Hello World,12,-1,5,400,0,0,0,0,0,0,1,1.5,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 139266)
    other.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, 0.25)
    self.assertAnswer(other.letterSpacing(), 0.25)
    self.assertAnswer(
        other.letterSpacingType(), QFont.SpacingType.AbsoluteSpacing)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,1,0.25,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,1,0.25,0,0,1,,0,0')
    self.assertAnswer(other.resolveMask(), 139314)

  def test_set_word_spacing(self) -> None:
    """What 'setWordSpacing' answers."""
    one, other = self.one, self.other
    #  void QFont::setWordSpacing(qreal spacing)
    one.setWordSpacing(1.5)
    self.assertAnswer(one.wordSpacing(), 1.5)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,1.5,0,1,,0,0')
    self.assertAnswer(
        one.toString(),
        'Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,1.5,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 147458)
    other.setWordSpacing(0.25)
    self.assertAnswer(other.wordSpacing(), 0.25)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0.25,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0.25,0,1,,0,0')
    self.assertAnswer(other.resolveMask(), 147506)

  def test_set_capitalization(self) -> None:
    """What 'setCapitalization' answers."""
    one, other = self.one, self.other
    #  void QFont::setCapitalization(Capitalization a0)
    one.setCapitalization(QFont.Capitalization.AllUppercase)
    self.assertAnswer(
        one.capitalization(), QFont.Capitalization.AllUppercase)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,400,0,0,0,0,0,1,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,400,0,0,0,0,0,1,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 135170)
    other.setCapitalization(QFont.Capitalization.Capitalize)
    self.assertAnswer(
        other.capitalization(), QFont.Capitalization.Capitalize)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,4,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,4,0,0,0,0,1,,0,0')
    self.assertAnswer(other.resolveMask(), 135218)

  def test_set_hinting_preference(self) -> None:
    """What 'setHintingPreference' answers."""
    one, other = self.one, self.other
    #  void QFont::setHintingPreference(HintingPreference hintingPreference)
    one.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
    self.assertAnswer(
        one.hintingPreference(), QFont.HintingPreference.PreferNoHinting)
    self.assertAnswer(one.resolveMask(), 163842)
    other.setHintingPreference(QFont.HintingPreference.PreferFullHinting)
    self.assertAnswer(
        other.hintingPreference(), QFont.HintingPreference.PreferFullHinting)
    self.assertAnswer(other.resolveMask(), 163890)

  def test_set_resolve_mask(self) -> None:
    """What 'setResolveMask' answers."""
    one, other = self.one, self.other
    #  void QFont::setResolveMask(uint mask)
    one.setResolveMask(2)
    self.assertAnswer(one.resolveMask(), 2)
    other.setResolveMask(3)
    self.assertAnswer(other.resolveMask(), 3)

  def test_set_legacy_weight(self) -> None:
    """What 'setLegacyWeight' answers."""
    one, other = self.one, self.other
    #  void QFont::setLegacyWeight(int legacyWeight)
    one.setLegacyWeight(2)
    self.assertAnswer(one.weight(), QFont.Weight.Thin)
    self.assertAnswer(
        one.key(), 'Hello World,12,-1,5,100,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'Hello World,12,-1,5,100,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131090)
    self.assertAnswer(one.legacyWeight(), 0)
    other.setLegacyWeight(3)
    self.assertAnswer(other.weight(), QFont.Weight.Thin)
    self.assertAnswer(
        other.key(), 'abcdefgh,9,-1,5,100,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'abcdefgh,9,-1,5,100,0,0,0,0,0,0,0,0,0,0,1,,0,0')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QFont::operator==(const QFont &a0) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QFont('Hello World', 12), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QFont::operator!=(const QFont &a0) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QFont('Hello World', 12), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QFont::operator<(const QFont &a0) const
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QFont('Hello World', 12), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QFont &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x16\x00H\x00e\x00l\x00l\x00o\x00 \x00W\x00o\x00'
            b'r\x00l\x00d\xff\xff\xff\xff@(\x00\x00\x00\x00\x00\x00\xff'
            b'\xff\xff\xff\x05\x00\x01\x01\x90\x10\x00\x00\x01\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x16'
            b'\x00H\x00e\x00l\x00l\x00o\x00 \x00W\x00o\x00r\x00l\x00d\x00'
            b'\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x10\x00a\x00b\x00c\x00d\x00e\x00f\x00g\x00h\xff'
            b'\xff\xff\xff@"\x00\x00\x00\x00\x00\x00\xff\xff\xff\xff\x05'
            b'\x00\x01\x00K\x10\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x10\x00a\x00b\x00c'
            b'\x00d\x00e\x00f\x00g\x00h\x00\x00\x00\x00\x00\x00\x00\x00'))
    #  QDebug operator<<(QDebug a0, const QFont &a1)
    self.assertAnswer(
        self.debugged(one),
        'QFont(Hello World,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0) ')
    self.assertAnswer(
        self.debugged(other),
        'QFont(abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0) ')

  def test_made(self) -> None:
    """What a new QFont answers."""
    one, other = self.one, self.other
    #  QFont::QFont()
    made = QFont()
    self.assertAnswer(made.family(), 'Sans Serif')
    self.assertAnswer(made.families(), QStringList(['Sans Serif']))
    self.assertAnswer(made.pointSize(), 9)
    self.assertAnswer(made.pointSizeF(), 9.0)
    self.assertAnswer(
        made.key(), 'Sans Serif,9,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'Sans Serif,9,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 0)
    #  QFont::QFont(const QString &family, int pointSize, int weight, bool
    #      italic)
    made = QFont('Hello World', 2, 3, True)
    self.assertAnswer(made.pointSize(), 2)
    self.assertAnswer(made.pointSizeF(), 2.0)
    self.assertAnswer(made.weight(), QFont.Weight(3))
    self.assertAnswer(made.style(), QFont.Style.StyleItalic)
    self.assertAnswer(made.italic(), True)
    self.assertAnswer(
        made.key(), 'Hello World,2,-1,5,3,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'Hello World,2,-1,5,3,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    made = QFont('abcdefgh', 3, 5, False)
    self.assertAnswer(made.family(), 'abcdefgh')
    self.assertAnswer(made.families(), QStringList(['abcdefgh']))
    self.assertAnswer(made.pointSize(), 3)
    self.assertAnswer(made.pointSizeF(), 3.0)
    self.assertAnswer(made.weight(), QFont.Weight(5))
    self.assertAnswer(
        made.key(), 'abcdefgh,3,-1,5,5,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'abcdefgh,3,-1,5,5,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    made = QFont('Hello World')
    self.assertAnswer(made.resolveMask(), 131072)
    made = QFont('Hello World', 2)
    self.assertAnswer(made.pointSize(), 2)
    self.assertAnswer(made.pointSizeF(), 2.0)
    self.assertAnswer(
        made.key(), 'Hello World,2,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'Hello World,2,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    made = QFont('Hello World', 2, 3)
    self.assertAnswer(made.pointSize(), 2)
    self.assertAnswer(made.pointSizeF(), 2.0)
    self.assertAnswer(made.weight(), QFont.Weight(3))
    self.assertAnswer(
        made.key(), 'Hello World,2,-1,5,3,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'Hello World,2,-1,5,3,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    #  QFont::QFont(const QStringList &families, int pointSize, int weight,
    #      bool italic)
    made = QFont(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        2,
        3,
        True)
    self.assertAnswer(made.family(), 'a')
    self.assertAnswer(
        made.families(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.pointSize(), 2)
    self.assertAnswer(made.pointSizeF(), 2.0)
    self.assertAnswer(made.weight(), QFont.Weight(3))
    self.assertAnswer(made.style(), QFont.Style.StyleItalic)
    self.assertAnswer(made.italic(), True)
    self.assertAnswer(made.key(), 'a,2,-1,5,3,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'a,2,-1,5,3,1,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    made = QFont(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        3,
        5,
        False)
    self.assertAnswer(made.family(), 'x')
    self.assertAnswer(
        made.families(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.pointSize(), 3)
    self.assertAnswer(made.pointSizeF(), 3.0)
    self.assertAnswer(made.weight(), QFont.Weight(5))
    self.assertAnswer(made.key(), 'x,3,-1,5,5,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'x,3,-1,5,5,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    made = QFont(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.family(), 'a')
    self.assertAnswer(
        made.families(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.key(), 'a,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'a,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131072)
    made = QFont(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']), 2)
    self.assertAnswer(made.family(), 'a')
    self.assertAnswer(
        made.families(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.pointSize(), 2)
    self.assertAnswer(made.pointSizeF(), 2.0)
    self.assertAnswer(made.key(), 'a,2,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'a,2,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    made = QFont(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']), 2, 3)
    self.assertAnswer(made.family(), 'a')
    self.assertAnswer(
        made.families(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.pointSize(), 2)
    self.assertAnswer(made.pointSizeF(), 2.0)
    self.assertAnswer(made.weight(), QFont.Weight(3))
    self.assertAnswer(made.key(), 'a,2,-1,5,3,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'a,2,-1,5,3,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    #  QFont::QFont(const QFont &font, const QPaintDevice *pd)
    pd3 = QPicture()
    made = QFont(other, pd3)
    self.assertAnswer(made.family(), 'abcdefgh')
    self.assertAnswer(made.families(), QStringList(['abcdefgh']))
    self.assertAnswer(made.pointSize(), 9)
    self.assertAnswer(made.pointSizeF(), 9.0)
    self.assertAnswer(made.weight(), QFont.Weight(75))
    self.assertAnswer(
        made.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    pd4 = QPicture()
    made = QFont(one, pd4)
    #  QFont::QFont(const QFont &font)
    made = QFont(other)
    self.assertAnswer(made.family(), 'abcdefgh')
    self.assertAnswer(made.families(), QStringList(['abcdefgh']))
    self.assertAnswer(made.pointSize(), 9)
    self.assertAnswer(made.pointSizeF(), 9.0)
    self.assertAnswer(made.weight(), QFont.Weight(75))
    self.assertAnswer(
        made.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        made.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(made.resolveMask(), 131122)
    self.assertAnswer(made.legacyWeight(), 0)
    made = QFont(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFont::swap(QFont &other)
    one.swap(other)
    self.assertAnswer(one.family(), 'abcdefgh')
    self.assertAnswer(one.families(), QStringList(['abcdefgh']))
    self.assertAnswer(one.pointSize(), 9)
    self.assertAnswer(one.pointSizeF(), 9.0)
    self.assertAnswer(one.weight(), QFont.Weight(75))
    self.assertAnswer(
        one.key(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'abcdefgh,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(one.resolveMask(), 131122)
    self.assertAnswer(one.legacyWeight(), 0)
    other.swap(one)

  def test_clear_features(self) -> None:
    """What 'clearFeatures' answers."""
    one, other = self.one, self.other
    #  void QFont::clearFeatures()
    one.clearFeatures()
    other.clearFeatures()

  def test_clear_variable_axes(self) -> None:
    """What 'clearVariableAxes' answers."""
    one, other = self.one, self.other
    #  void QFont::clearVariableAxes()
    one.clearVariableAxes()
    other.clearVariableAxes()

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    one, other = self.one, self.other
    #  bool QFont::fromString(const QString &a0)
    self.assertAnswer(one.fromString('Hello World'), True)
    self.assertAnswer(other.fromString('abcdefgh'), True)
    self.assertAnswer(one.fromString('x=1; y=2'), True)
    self.assertAnswer(one.family(), 'x=1; y=2')
    self.assertAnswer(one.families(), QStringList(['x=1; y=2']))
    self.assertAnswer(
        one.key(), 'x=1; y=2,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        one.toString(), 'x=1; y=2,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(other.fromString('Hello World'), True)
    self.assertAnswer(other.family(), 'Hello World')
    self.assertAnswer(other.families(), QStringList(['Hello World']))
    self.assertAnswer(
        other.key(), 'Hello World,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        other.toString(), 'Hello World,9,-1,5,75,0,0,0,0,0,0,0,0,0,0,1,,0,0')
