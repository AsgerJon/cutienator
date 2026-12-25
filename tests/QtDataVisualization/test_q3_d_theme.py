"""
TestQ3DTheme asks each function of Q3DTheme what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QPointF
from cutienator.QtDataVisualization import Q3DTheme
from cutienator.QtGui import QColor, QFont, QGuiApplication, QLinearGradient

from tests.charon_test import CharonTest


class TestQ3DTheme(CharonTest):
  """The functions of Q3DTheme."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DTheme()
    self.other = Q3DTheme()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DTheme::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DTheme.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(Q3DTheme.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DTheme.tr('Hello World'), 'Hello World')
    self.assertAnswer(Q3DTheme.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DTheme::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Theme Q3DTheme::type() const
    self.assertAnswer(one.type(), Q3DTheme.Theme.ThemeUserDefined)
    self.assertAnswer(other.type(), Q3DTheme.Theme.ThemeUserDefined)

  def test_base_colors(self) -> None:
    """What 'baseColors' answers."""
    one, other = self.one, self.other
    #  QList<QColor> Q3DTheme::baseColors() const
    self.assertAnswer(
        one.baseColors(), QList[QColor]([QColor(0, 0, 0, 255)]))
    self.assertAnswer(
        other.baseColors(), QList[QColor]([QColor(0, 0, 0, 255)]))

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.backgroundColor(), QColor(0, 0, 0, 255))

  def test_window_color(self) -> None:
    """What 'windowColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::windowColor() const
    self.assertAnswer(one.windowColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.windowColor(), QColor(0, 0, 0, 255))

  def test_label_text_color(self) -> None:
    """What 'labelTextColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::labelTextColor() const
    self.assertAnswer(one.labelTextColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.labelTextColor(), QColor(255, 255, 255, 255))

  def test_label_background_color(self) -> None:
    """What 'labelBackgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::labelBackgroundColor() const
    self.assertAnswer(one.labelBackgroundColor(), QColor(160, 160, 164, 255))
    self.assertAnswer(
        other.labelBackgroundColor(), QColor(160, 160, 164, 255))

  def test_grid_line_color(self) -> None:
    """What 'gridLineColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::gridLineColor() const
    self.assertAnswer(one.gridLineColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.gridLineColor(), QColor(255, 255, 255, 255))

  def test_single_highlight_color(self) -> None:
    """What 'singleHighlightColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::singleHighlightColor() const
    self.assertAnswer(one.singleHighlightColor(), QColor(255, 0, 0, 255))
    self.assertAnswer(other.singleHighlightColor(), QColor(255, 0, 0, 255))

  def test_multi_highlight_color(self) -> None:
    """What 'multiHighlightColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::multiHighlightColor() const
    self.assertAnswer(one.multiHighlightColor(), QColor(0, 0, 255, 255))
    self.assertAnswer(other.multiHighlightColor(), QColor(0, 0, 255, 255))

  def test_light_color(self) -> None:
    """What 'lightColor' answers."""
    one, other = self.one, self.other
    #  QColor Q3DTheme::lightColor() const
    self.assertAnswer(one.lightColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.lightColor(), QColor(255, 255, 255, 255))

  def test_base_gradients(self) -> None:
    """What 'baseGradients' answers."""
    one, other = self.one, self.other
    #  QList<QLinearGradient> Q3DTheme::baseGradients() const
    self.assertEqual(len(one.baseGradients()), 1)
    self.assertEqual(len(other.baseGradients()), 1)

  def test_single_highlight_gradient(self) -> None:
    """What 'singleHighlightGradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient Q3DTheme::singleHighlightGradient() const
    given = one.singleHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.start(), QPointF(2.0, 1024.0))
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))
    given = other.singleHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.start(), QPointF(2.0, 1024.0))
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))

  def test_multi_highlight_gradient(self) -> None:
    """What 'multiHighlightGradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient Q3DTheme::multiHighlightGradient() const
    given = one.multiHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.start(), QPointF(2.0, 1024.0))
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))
    given = other.multiHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.start(), QPointF(2.0, 1024.0))
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))

  def test_light_strength(self) -> None:
    """What 'lightStrength' answers."""
    one, other = self.one, self.other
    #  float Q3DTheme::lightStrength() const
    self.assertAnswer(one.lightStrength(), 5.0)
    self.assertAnswer(other.lightStrength(), 5.0)

  def test_ambient_light_strength(self) -> None:
    """What 'ambientLightStrength' answers."""
    one, other = self.one, self.other
    #  float Q3DTheme::ambientLightStrength() const
    self.assertAnswer(one.ambientLightStrength(), 0.25)
    self.assertAnswer(other.ambientLightStrength(), 0.25)

  def test_highlight_light_strength(self) -> None:
    """What 'highlightLightStrength' answers."""
    one, other = self.one, self.other
    #  float Q3DTheme::highlightLightStrength() const
    self.assertAnswer(one.highlightLightStrength(), 7.5)
    self.assertAnswer(other.highlightLightStrength(), 7.5)

  def test_is_label_border_enabled(self) -> None:
    """What 'isLabelBorderEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DTheme::isLabelBorderEnabled() const
    self.assertAnswer(one.isLabelBorderEnabled(), True)
    self.assertAnswer(other.isLabelBorderEnabled(), True)

  def test_is_background_enabled(self) -> None:
    """What 'isBackgroundEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DTheme::isBackgroundEnabled() const
    self.assertAnswer(one.isBackgroundEnabled(), True)
    self.assertAnswer(other.isBackgroundEnabled(), True)

  def test_is_grid_enabled(self) -> None:
    """What 'isGridEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DTheme::isGridEnabled() const
    self.assertAnswer(one.isGridEnabled(), True)
    self.assertAnswer(other.isGridEnabled(), True)

  def test_is_label_background_enabled(self) -> None:
    """What 'isLabelBackgroundEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DTheme::isLabelBackgroundEnabled() const
    self.assertAnswer(one.isLabelBackgroundEnabled(), True)
    self.assertAnswer(other.isLabelBackgroundEnabled(), True)

  def test_color_style(self) -> None:
    """What 'colorStyle' answers."""
    one, other = self.one, self.other
    #  ColorStyle Q3DTheme::colorStyle() const
    self.assertAnswer(
        one.colorStyle(), Q3DTheme.ColorStyle.ColorStyleUniform)
    self.assertAnswer(
        other.colorStyle(), Q3DTheme.ColorStyle.ColorStyleUniform)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setType(Theme themeType)
    one.setType(Q3DTheme.Theme.ThemePrimaryColors)
    self.assertAnswer(one.type(), Q3DTheme.Theme.ThemePrimaryColors)
    self.assertAnswer(
        one.baseColors(),
        QList[QColor](
            [
                QColor(255, 228, 0, 255),
                QColor(250, 161, 6, 255),
                QColor(244, 95, 13, 255),
                QColor(252, 186, 4, 255),
                QColor(247, 128, 10, 255)]))
    self.assertAnswer(one.backgroundColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(one.windowColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(one.labelTextColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(one.labelBackgroundColor(), QColor(255, 255, 255, 153))
    self.assertAnswer(one.gridLineColor(), QColor(215, 214, 213, 255))
    self.assertAnswer(one.singleHighlightColor(), QColor(39, 190, 238, 255))
    self.assertAnswer(one.multiHighlightColor(), QColor(238, 20, 20, 255))
    self.assertEqual(len(one.baseGradients()), 5)
    self.assertAnswer(one.ambientLightStrength(), 0.5)
    self.assertAnswer(one.highlightLightStrength(), 5.0)
    self.assertAnswer(one.isLabelBorderEnabled(), False)
    other.setType(Q3DTheme.Theme.ThemeUserDefined)

  def test_set_base_colors(self) -> None:
    """What 'setBaseColors' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setBaseColors(const QList<QColor> &colors)
    one.setBaseColors(
        QList[QColor](
            [
                QColor(12, 34, 56),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127)]))
    self.assertAnswer(
        one.baseColors(),
        QList[QColor](
            [
                QColor(12, 34, 56, 255),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255)]))
    other.setBaseColors(
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127),
                QColor(12, 34, 56)]))
    self.assertAnswer(
        other.baseColors(),
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255),
                QColor(12, 34, 56, 255)]))

  def test_set_background_color(self) -> None:
    """What 'setBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setBackgroundColor(const QColor &color)
    one.setBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.backgroundColor(), QColor(12, 34, 56, 255))
    other.setBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.backgroundColor(), QColor(200, 100, 50, 128))

  def test_set_window_color(self) -> None:
    """What 'setWindowColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setWindowColor(const QColor &color)
    one.setWindowColor(QColor(12, 34, 56))
    self.assertAnswer(one.windowColor(), QColor(12, 34, 56, 255))
    other.setWindowColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.windowColor(), QColor(200, 100, 50, 128))

  def test_set_label_text_color(self) -> None:
    """What 'setLabelTextColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setLabelTextColor(const QColor &color)
    one.setLabelTextColor(QColor(12, 34, 56))
    self.assertAnswer(one.labelTextColor(), QColor(12, 34, 56, 255))
    other.setLabelTextColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.labelTextColor(), QColor(200, 100, 50, 128))

  def test_set_label_background_color(self) -> None:
    """What 'setLabelBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setLabelBackgroundColor(const QColor &color)
    one.setLabelBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.labelBackgroundColor(), QColor(12, 34, 56, 255))
    other.setLabelBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.labelBackgroundColor(), QColor(200, 100, 50, 128))

  def test_set_grid_line_color(self) -> None:
    """What 'setGridLineColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setGridLineColor(const QColor &color)
    one.setGridLineColor(QColor(12, 34, 56))
    self.assertAnswer(one.gridLineColor(), QColor(12, 34, 56, 255))
    other.setGridLineColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.gridLineColor(), QColor(200, 100, 50, 128))

  def test_set_single_highlight_color(self) -> None:
    """What 'setSingleHighlightColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setSingleHighlightColor(const QColor &color)
    one.setSingleHighlightColor(QColor(12, 34, 56))
    self.assertAnswer(one.singleHighlightColor(), QColor(12, 34, 56, 255))
    other.setSingleHighlightColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.singleHighlightColor(), QColor(200, 100, 50, 128))

  def test_set_multi_highlight_color(self) -> None:
    """What 'setMultiHighlightColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setMultiHighlightColor(const QColor &color)
    one.setMultiHighlightColor(QColor(12, 34, 56))
    self.assertAnswer(one.multiHighlightColor(), QColor(12, 34, 56, 255))
    other.setMultiHighlightColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.multiHighlightColor(), QColor(200, 100, 50, 128))

  def test_set_light_color(self) -> None:
    """What 'setLightColor' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setLightColor(const QColor &color)
    one.setLightColor(QColor(12, 34, 56))
    self.assertAnswer(one.lightColor(), QColor(12, 34, 56, 255))
    other.setLightColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.lightColor(), QColor(200, 100, 50, 128))

  def test_set_base_gradients(self) -> None:
    """What 'setBaseGradients' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setBaseGradients(const QList<QLinearGradient>
    #      &gradients)
    one.setBaseGradients(
        QList[QLinearGradient](
            [
                QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)),
                QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)),
                QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5))]))
    self.assertEqual(len(one.baseGradients()), 3)
    other.setBaseGradients(
        QList[QLinearGradient](
            [
                QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)),
                QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)),
                QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0))]))
    self.assertEqual(len(other.baseGradients()), 3)

  def test_set_single_highlight_gradient(self) -> None:
    """What 'setSingleHighlightGradient' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setSingleHighlightGradient(const QLinearGradient
    #      &gradient)
    one.setSingleHighlightGradient(
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setSingleHighlightGradient(
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_multi_highlight_gradient(self) -> None:
    """What 'setMultiHighlightGradient' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setMultiHighlightGradient(const QLinearGradient
    #      &gradient)
    one.setMultiHighlightGradient(
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setMultiHighlightGradient(
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_light_strength(self) -> None:
    """What 'setLightStrength' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setLightStrength(float strength)
    one.setLightStrength(1.5)
    self.assertAnswer(one.lightStrength(), 1.5)
    other.setLightStrength(0.25)
    self.assertAnswer(other.lightStrength(), 0.25)

  def test_set_ambient_light_strength(self) -> None:
    """What 'setAmbientLightStrength' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setAmbientLightStrength(float strength)
    one.setAmbientLightStrength(1.5)
    other.setAmbientLightStrength(0.25)

  def test_set_highlight_light_strength(self) -> None:
    """What 'setHighlightLightStrength' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setHighlightLightStrength(float strength)
    one.setHighlightLightStrength(1.5)
    self.assertAnswer(one.highlightLightStrength(), 1.5)
    other.setHighlightLightStrength(0.25)
    self.assertAnswer(other.highlightLightStrength(), 0.25)

  def test_set_label_border_enabled(self) -> None:
    """What 'setLabelBorderEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setLabelBorderEnabled(bool enabled)
    one.setLabelBorderEnabled(True)
    other.setLabelBorderEnabled(False)
    self.assertAnswer(other.isLabelBorderEnabled(), False)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_background_enabled(self) -> None:
    """What 'setBackgroundEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setBackgroundEnabled(bool enabled)
    one.setBackgroundEnabled(True)
    other.setBackgroundEnabled(False)
    self.assertAnswer(other.isBackgroundEnabled(), False)

  def test_set_grid_enabled(self) -> None:
    """What 'setGridEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setGridEnabled(bool enabled)
    one.setGridEnabled(True)
    other.setGridEnabled(False)
    self.assertAnswer(other.isGridEnabled(), False)

  def test_set_label_background_enabled(self) -> None:
    """What 'setLabelBackgroundEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setLabelBackgroundEnabled(bool enabled)
    one.setLabelBackgroundEnabled(True)
    other.setLabelBackgroundEnabled(False)
    self.assertAnswer(other.isLabelBackgroundEnabled(), False)

  def test_set_color_style(self) -> None:
    """What 'setColorStyle' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::setColorStyle(ColorStyle style)
    one.setColorStyle(Q3DTheme.ColorStyle.ColorStyleObjectGradient)
    self.assertAnswer(
        one.colorStyle(), Q3DTheme.ColorStyle.ColorStyleObjectGradient)
    other.setColorStyle(Q3DTheme.ColorStyle.ColorStyleRangeGradient)
    self.assertAnswer(
        other.colorStyle(), Q3DTheme.ColorStyle.ColorStyleRangeGradient)

  def test_made(self) -> None:
    """What a new Q3DTheme answers."""
    #  Q3DTheme::Q3DTheme(QObject *parent)
    parent = QObject()
    made = Q3DTheme(parent)
    parent2 = QObject()
    made = Q3DTheme(parent2)
    made = Q3DTheme()
    #  Q3DTheme::Q3DTheme(Theme themeType, QObject *parent)
    parent3 = QObject()
    made = Q3DTheme(Q3DTheme.Theme.ThemePrimaryColors, parent3)
    self.assertAnswer(made.type(), Q3DTheme.Theme.ThemePrimaryColors)
    self.assertAnswer(
        made.baseColors(),
        QList[QColor](
            [
                QColor(255, 228, 0, 255),
                QColor(250, 161, 6, 255),
                QColor(244, 95, 13, 255),
                QColor(252, 186, 4, 255),
                QColor(247, 128, 10, 255)]))
    self.assertAnswer(made.backgroundColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(made.windowColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(made.labelTextColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(
        made.labelBackgroundColor(), QColor(255, 255, 255, 153))
    self.assertAnswer(made.gridLineColor(), QColor(215, 214, 213, 255))
    self.assertAnswer(made.singleHighlightColor(), QColor(39, 190, 238, 255))
    self.assertAnswer(made.multiHighlightColor(), QColor(238, 20, 20, 255))
    self.assertEqual(len(made.baseGradients()), 5)
    self.assertAnswer(made.ambientLightStrength(), 0.5)
    self.assertAnswer(made.highlightLightStrength(), 5.0)
    self.assertAnswer(made.isLabelBorderEnabled(), False)
    parent4 = QObject()
    made = Q3DTheme(Q3DTheme.Theme.ThemeUserDefined, parent4)
    made = Q3DTheme(Q3DTheme.Theme.ThemePrimaryColors)
    self.assertAnswer(made.type(), Q3DTheme.Theme.ThemePrimaryColors)
    self.assertAnswer(
        made.baseColors(),
        QList[QColor](
            [
                QColor(255, 228, 0, 255),
                QColor(250, 161, 6, 255),
                QColor(244, 95, 13, 255),
                QColor(252, 186, 4, 255),
                QColor(247, 128, 10, 255)]))
    self.assertAnswer(made.backgroundColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(made.windowColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(made.labelTextColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(
        made.labelBackgroundColor(), QColor(255, 255, 255, 153))
    self.assertAnswer(made.gridLineColor(), QColor(215, 214, 213, 255))
    self.assertAnswer(made.singleHighlightColor(), QColor(39, 190, 238, 255))
    self.assertAnswer(made.multiHighlightColor(), QColor(238, 20, 20, 255))
    self.assertEqual(len(made.baseGradients()), 5)
    self.assertAnswer(made.ambientLightStrength(), 0.5)
    self.assertAnswer(made.highlightLightStrength(), 5.0)
    self.assertAnswer(made.isLabelBorderEnabled(), False)

  def test_type_changed(self) -> None:
    """What 'typeChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::typeChanged(Q3DTheme::Theme themeType)
    self.assertEmits(
        one.typeChanged,
        (Q3DTheme.Theme.ThemePrimaryColors,),
        (Q3DTheme.Theme.ThemePrimaryColors,))
    self.assertEmits(
        other.typeChanged,
        (Q3DTheme.Theme.ThemeUserDefined,),
        (Q3DTheme.Theme.ThemeUserDefined,))

  def test_base_colors_changed(self) -> None:
    """What 'baseColorsChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::baseColorsChanged(const QList<QColor> &colors)
    self.assertEmits(
        one.baseColorsChanged,
        (
            QList[QColor](
                [
                    QColor(12, 34, 56),
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127)]),),
        (
            QList[QColor](
                [
                    QColor(12, 34, 56, 255),
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127, 255)]),))
    self.assertEmits(
        other.baseColorsChanged,
        (
            QList[QColor](
                [
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127),
                    QColor(12, 34, 56)]),),
        (
            QList[QColor](
                [
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127, 255),
                    QColor(12, 34, 56, 255)]),))

  def test_background_color_changed(self) -> None:
    """What 'backgroundColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::backgroundColorChanged(const QColor &color)
    self.assertEmits(
        one.backgroundColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.backgroundColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_window_color_changed(self) -> None:
    """What 'windowColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::windowColorChanged(const QColor &color)
    self.assertEmits(
        one.windowColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.windowColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_label_text_color_changed(self) -> None:
    """What 'labelTextColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::labelTextColorChanged(const QColor &color)
    self.assertEmits(
        one.labelTextColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.labelTextColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_label_background_color_changed(self) -> None:
    """What 'labelBackgroundColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::labelBackgroundColorChanged(const QColor &color)
    self.assertEmits(
        one.labelBackgroundColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.labelBackgroundColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_grid_line_color_changed(self) -> None:
    """What 'gridLineColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::gridLineColorChanged(const QColor &color)
    self.assertEmits(
        one.gridLineColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.gridLineColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_single_highlight_color_changed(self) -> None:
    """What 'singleHighlightColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::singleHighlightColorChanged(const QColor &color)
    self.assertEmits(
        one.singleHighlightColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.singleHighlightColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_multi_highlight_color_changed(self) -> None:
    """What 'multiHighlightColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::multiHighlightColorChanged(const QColor &color)
    self.assertEmits(
        one.multiHighlightColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.multiHighlightColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_light_color_changed(self) -> None:
    """What 'lightColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::lightColorChanged(const QColor &color)
    self.assertEmits(
        one.lightColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.lightColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_light_strength_changed(self) -> None:
    """What 'lightStrengthChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::lightStrengthChanged(float strength)
    self.assertEmits(one.lightStrengthChanged, (1.5,), (1.5,))
    self.assertEmits(other.lightStrengthChanged, (0.25,), (0.25,))

  def test_ambient_light_strength_changed(self) -> None:
    """What 'ambientLightStrengthChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::ambientLightStrengthChanged(float strength)
    self.assertEmits(one.ambientLightStrengthChanged, (1.5,), (1.5,))
    self.assertEmits(other.ambientLightStrengthChanged, (0.25,), (0.25,))

  def test_highlight_light_strength_changed(self) -> None:
    """What 'highlightLightStrengthChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::highlightLightStrengthChanged(float strength)
    self.assertEmits(one.highlightLightStrengthChanged, (1.5,), (1.5,))
    self.assertEmits(other.highlightLightStrengthChanged, (0.25,), (0.25,))

  def test_label_border_enabled_changed(self) -> None:
    """What 'labelBorderEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::labelBorderEnabledChanged(bool enabled)
    self.assertEmits(one.labelBorderEnabledChanged, (True,), (True,))
    self.assertEmits(other.labelBorderEnabledChanged, (False,), (False,))

  def test_font_changed(self) -> None:
    """What 'fontChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::fontChanged(const QFont &font)
    self.assertEmits(
        one.fontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.fontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_background_enabled_changed(self) -> None:
    """What 'backgroundEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::backgroundEnabledChanged(bool enabled)
    self.assertEmits(one.backgroundEnabledChanged, (True,), (True,))
    self.assertEmits(other.backgroundEnabledChanged, (False,), (False,))

  def test_grid_enabled_changed(self) -> None:
    """What 'gridEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::gridEnabledChanged(bool enabled)
    self.assertEmits(one.gridEnabledChanged, (True,), (True,))
    self.assertEmits(other.gridEnabledChanged, (False,), (False,))

  def test_label_background_enabled_changed(self) -> None:
    """What 'labelBackgroundEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::labelBackgroundEnabledChanged(bool enabled)
    self.assertEmits(one.labelBackgroundEnabledChanged, (True,), (True,))
    self.assertEmits(other.labelBackgroundEnabledChanged, (False,), (False,))

  def test_color_style_changed(self) -> None:
    """What 'colorStyleChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DTheme::colorStyleChanged(Q3DTheme::ColorStyle style)
    self.assertEmits(
        one.colorStyleChanged,
        (Q3DTheme.ColorStyle.ColorStyleObjectGradient,),
        (Q3DTheme.ColorStyle.ColorStyleObjectGradient,))
    self.assertEmits(
        other.colorStyleChanged,
        (Q3DTheme.ColorStyle.ColorStyleRangeGradient,),
        (Q3DTheme.ColorStyle.ColorStyleRangeGradient,))
