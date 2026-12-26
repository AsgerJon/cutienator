"""
TestQGraphsTheme asks each function of QGraphsTheme what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QPointF
from cutienator.QtGraphs import QGraphsLine, QGraphsTheme
from cutienator.QtGui import QColor, QFont, QGuiApplication, QLinearGradient

from tests.charon_test import CharonTest


class TestQGraphsTheme(CharonTest):
  """The functions of QGraphsTheme."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphsTheme()
    self.other = QGraphsTheme()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphsTheme::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphsTheme.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QGraphsTheme.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphsTheme.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphsTheme.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphsTheme::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_theme_dirty(self) -> None:
    """What 'themeDirty' answers."""
    one, other = self.one, self.other
    #  bool QGraphsTheme::themeDirty() const
    self.assertAnswer(one.themeDirty(), True)
    self.assertAnswer(other.themeDirty(), True)

  def test_color_scheme(self) -> None:
    """What 'colorScheme' answers."""
    one, other = self.one, self.other
    #  ColorScheme QGraphsTheme::colorScheme() const
    self.assertAnswer(one.colorScheme(), QGraphsTheme.ColorScheme.Automatic)
    self.assertAnswer(
        other.colorScheme(), QGraphsTheme.ColorScheme.Automatic)

  def test_theme(self) -> None:
    """What 'theme' answers."""
    one, other = self.one, self.other
    #  Theme QGraphsTheme::theme() const
    self.assertAnswer(one.theme(), QGraphsTheme.Theme.QtGreen)
    self.assertAnswer(other.theme(), QGraphsTheme.Theme.QtGreen)

  def test_color_style(self) -> None:
    """What 'colorStyle' answers."""
    one, other = self.one, self.other
    #  ColorStyle QGraphsTheme::colorStyle() const
    self.assertAnswer(one.colorStyle(), QGraphsTheme.ColorStyle.Uniform)
    self.assertAnswer(other.colorStyle(), QGraphsTheme.ColorStyle.Uniform)

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsTheme::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor(242, 242, 242, 255))
    self.assertAnswer(other.backgroundColor(), QColor(242, 242, 242, 255))

  def test_is_background_visible(self) -> None:
    """What 'isBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QGraphsTheme::isBackgroundVisible() const
    self.assertAnswer(one.isBackgroundVisible(), True)
    self.assertAnswer(other.isBackgroundVisible(), True)

  def test_plot_area_background_color(self) -> None:
    """What 'plotAreaBackgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsTheme::plotAreaBackgroundColor() const
    self.assertAnswer(
        one.plotAreaBackgroundColor(), QColor(252, 252, 252, 255))
    self.assertAnswer(
        other.plotAreaBackgroundColor(), QColor(252, 252, 252, 255))

  def test_is_plot_area_background_visible(self) -> None:
    """What 'isPlotAreaBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QGraphsTheme::isPlotAreaBackgroundVisible() const
    self.assertAnswer(one.isPlotAreaBackgroundVisible(), True)
    self.assertAnswer(other.isPlotAreaBackgroundVisible(), True)

  def test_is_grid_visible(self) -> None:
    """What 'isGridVisible' answers."""
    one, other = self.one, self.other
    #  bool QGraphsTheme::isGridVisible() const
    self.assertAnswer(one.isGridVisible(), True)
    self.assertAnswer(other.isGridVisible(), True)

  def test_labels_visible(self) -> None:
    """What 'labelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QGraphsTheme::labelsVisible() const
    self.assertAnswer(one.labelsVisible(), True)
    self.assertAnswer(other.labelsVisible(), True)

  def test_label_background_color(self) -> None:
    """What 'labelBackgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsTheme::labelBackgroundColor() const
    self.assertAnswer(one.labelBackgroundColor(), QColor(231, 231, 231, 255))
    self.assertAnswer(
        other.labelBackgroundColor(), QColor(231, 231, 231, 255))

  def test_label_text_color(self) -> None:
    """What 'labelTextColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsTheme::labelTextColor() const
    self.assertAnswer(one.labelTextColor(), QColor(106, 106, 106, 255))
    self.assertAnswer(other.labelTextColor(), QColor(106, 106, 106, 255))

  def test_single_highlight_color(self) -> None:
    """What 'singleHighlightColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsTheme::singleHighlightColor() const
    self.assertAnswer(one.singleHighlightColor(), QColor(204, 220, 0, 255))
    self.assertAnswer(other.singleHighlightColor(), QColor(204, 220, 0, 255))

  def test_multi_highlight_color(self) -> None:
    """What 'multiHighlightColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsTheme::multiHighlightColor() const
    self.assertAnswer(one.multiHighlightColor(), QColor(34, 212, 123, 255))
    self.assertAnswer(other.multiHighlightColor(), QColor(34, 212, 123, 255))

  def test_single_highlight_gradient(self) -> None:
    """What 'singleHighlightGradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient QGraphsTheme::singleHighlightGradient() const
    given = one.singleHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))
    self.assertAnswer(
        given.stops(),
        [(0.0, QColor(102, 110, 0, 255)), (1.0, QColor(204, 220, 0, 255))])
    given = other.singleHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))
    self.assertAnswer(
        given.stops(),
        [(0.0, QColor(102, 110, 0, 255)), (1.0, QColor(204, 220, 0, 255))])

  def test_multi_highlight_gradient(self) -> None:
    """What 'multiHighlightGradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient QGraphsTheme::multiHighlightGradient() const
    given = one.multiHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))
    self.assertAnswer(
        given.stops(),
        [(0.0, QColor(17, 106, 61, 255)), (1.0, QColor(34, 212, 123, 255))])
    given = other.multiHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.finalStop(), QPointF(0.0, 0.0))
    self.assertAnswer(
        given.stops(),
        [(0.0, QColor(17, 106, 61, 255)), (1.0, QColor(34, 212, 123, 255))])

  def test_series_colors(self) -> None:
    """What 'seriesColors' answers."""
    one, other = self.one, self.other
    #  QList<QColor> QGraphsTheme::seriesColors() const
    self.assertAnswer(
        one.seriesColors(),
        QList[QColor](
            [
                QColor(213, 248, 231, 255),
                QColor(171, 242, 206, 255),
                QColor(123, 230, 177, 255),
                QColor(81, 224, 152, 255),
                QColor(34, 212, 120, 255)]))
    self.assertAnswer(
        other.seriesColors(),
        QList[QColor](
            [
                QColor(213, 248, 231, 255),
                QColor(171, 242, 206, 255),
                QColor(123, 230, 177, 255),
                QColor(81, 224, 152, 255),
                QColor(34, 212, 120, 255)]))

  def test_border_colors(self) -> None:
    """What 'borderColors' answers."""
    one, other = self.one, self.other
    #  QList<QColor> QGraphsTheme::borderColors() const
    self.assertAnswer(
        one.borderColors(),
        QList[QColor](
            [
                QColor(213, 248, 231, 255),
                QColor(171, 242, 206, 255),
                QColor(123, 230, 177, 255),
                QColor(81, 224, 152, 255),
                QColor(34, 212, 120, 255)]))
    self.assertAnswer(
        other.borderColors(),
        QList[QColor](
            [
                QColor(213, 248, 231, 255),
                QColor(171, 242, 206, 255),
                QColor(123, 230, 177, 255),
                QColor(81, 224, 152, 255),
                QColor(34, 212, 120, 255)]))

  def test_series_gradients(self) -> None:
    """What 'seriesGradients' answers."""
    one, other = self.one, self.other
    #  QList<QLinearGradient> QGraphsTheme::seriesGradients() const
    self.assertEqual(len(one.seriesGradients()), 5)
    self.assertEqual(len(other.seriesGradients()), 5)

  def test_is_label_background_visible(self) -> None:
    """What 'isLabelBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QGraphsTheme::isLabelBackgroundVisible() const
    self.assertAnswer(one.isLabelBackgroundVisible(), True)
    self.assertAnswer(other.isLabelBackgroundVisible(), True)

  def test_is_label_border_visible(self) -> None:
    """What 'isLabelBorderVisible' answers."""
    one, other = self.one, self.other
    #  bool QGraphsTheme::isLabelBorderVisible() const
    self.assertAnswer(one.isLabelBorderVisible(), True)
    self.assertAnswer(other.isLabelBorderVisible(), True)

  def test_border_width(self) -> None:
    """What 'borderWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphsTheme::borderWidth() const
    self.assertAnswer(one.borderWidth(), 1.0)
    self.assertAnswer(other.borderWidth(), 1.0)

  def test_grid(self) -> None:
    """What 'grid' answers."""
    one, other = self.one, self.other
    #  QGraphsLine QGraphsTheme::grid() const
    given = one.grid()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))
    given = other.grid()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))

  def test_axis_x(self) -> None:
    """What 'axisX' answers."""
    one, other = self.one, self.other
    #  QGraphsLine QGraphsTheme::axisX() const
    given = one.axisX()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))
    self.assertAnswer(given.labelTextColor(), QColor(106, 106, 106, 255))
    given = other.axisX()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))
    self.assertAnswer(given.labelTextColor(), QColor(106, 106, 106, 255))

  def test_axis_y(self) -> None:
    """What 'axisY' answers."""
    one, other = self.one, self.other
    #  QGraphsLine QGraphsTheme::axisY() const
    given = one.axisY()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))
    self.assertAnswer(given.labelTextColor(), QColor(106, 106, 106, 255))
    given = other.axisY()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))
    self.assertAnswer(given.labelTextColor(), QColor(106, 106, 106, 255))

  def test_axis_z(self) -> None:
    """What 'axisZ' answers."""
    one, other = self.one, self.other
    #  QGraphsLine QGraphsTheme::axisZ() const
    given = one.axisZ()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))
    self.assertAnswer(given.labelTextColor(), QColor(106, 106, 106, 255))
    given = other.axisZ()
    self.assertIs(type(given), QGraphsLine)
    self.assertAnswer(given.mainColor(), QColor(84, 81, 81, 255))
    self.assertAnswer(given.subColor(), QColor(175, 175, 175, 255))
    self.assertAnswer(given.labelTextColor(), QColor(106, 106, 106, 255))

  def test_set_color_scheme(self) -> None:
    """What 'setColorScheme' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setColorScheme(ColorScheme newColorScheme)
    one.setColorScheme(QGraphsTheme.ColorScheme.Light)
    self.assertAnswer(one.colorScheme(), QGraphsTheme.ColorScheme.Light)
    other.setColorScheme(QGraphsTheme.ColorScheme.Dark)
    self.assertAnswer(other.colorScheme(), QGraphsTheme.ColorScheme.Dark)
    self.assertAnswer(other.backgroundColor(), QColor(38, 38, 38, 255))
    self.assertAnswer(
        other.plotAreaBackgroundColor(), QColor(31, 31, 31, 255))
    self.assertAnswer(other.labelBackgroundColor(), QColor(46, 46, 46, 255))
    self.assertAnswer(other.labelTextColor(), QColor(174, 174, 174, 255))
    self.assertAnswer(other.singleHighlightColor(), QColor(219, 235, 0, 255))
    self.assertAnswer(other.multiHighlightColor(), QColor(34, 212, 137, 255))

  def test_set_theme(self) -> None:
    """What 'setTheme' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setTheme(Theme newTheme, ForceTheme force)
    one.setTheme(QGraphsTheme.Theme.QtGreenNeon, QGraphsTheme.ForceTheme.Yes)
    self.assertAnswer(one.theme(), QGraphsTheme.Theme.QtGreenNeon)
    self.assertAnswer(
        one.seriesColors(),
        QList[QColor](
            [
                QColor(34, 212, 120, 255),
                QColor(0, 175, 128, 255),
                QColor(0, 137, 123, 255),
                QColor(0, 100, 104, 255),
                QColor(0, 65, 74, 255)]))
    self.assertAnswer(
        one.borderColors(),
        QList[QColor](
            [
                QColor(34, 212, 120, 255),
                QColor(0, 175, 128, 255),
                QColor(0, 137, 123, 255),
                QColor(0, 100, 104, 255),
                QColor(0, 65, 74, 255)]))
    other.setTheme(
        QGraphsTheme.Theme.UserDefined, QGraphsTheme.ForceTheme.Yes)
    self.assertAnswer(other.theme(), QGraphsTheme.Theme.UserDefined)
    self.assertAnswer(
        other.seriesColors(), QList[QColor]([QColor(0, 0, 0, 255)]))
    self.assertAnswer(
        other.borderColors(), QList[QColor]([QColor(0, 0, 0, 255)]))
    self.assertEqual(len(other.seriesGradients()), 1)
    one.setTheme(QGraphsTheme.Theme.QtGreenNeon)

  def test_set_color_style(self) -> None:
    """What 'setColorStyle' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setColorStyle(ColorStyle newColorStyle)
    one.setColorStyle(QGraphsTheme.ColorStyle.ObjectGradient)
    self.assertAnswer(
        one.colorStyle(), QGraphsTheme.ColorStyle.ObjectGradient)
    other.setColorStyle(QGraphsTheme.ColorStyle.RangeGradient)
    self.assertAnswer(
        other.colorStyle(), QGraphsTheme.ColorStyle.RangeGradient)

  def test_set_background_color(self) -> None:
    """What 'setBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setBackgroundColor(QColor newBackgroundColor)
    one.setBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.backgroundColor(), QColor(12, 34, 56, 255))
    other.setBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.backgroundColor(), QColor(200, 100, 50, 128))

  def test_set_background_visible(self) -> None:
    """What 'setBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setBackgroundVisible(bool newBackgroundVisible)
    one.setBackgroundVisible(True)
    other.setBackgroundVisible(False)
    self.assertAnswer(other.isBackgroundVisible(), False)

  def test_set_plot_area_background_color(self) -> None:
    """What 'setPlotAreaBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setPlotAreaBackgroundColor(QColor
    #      newBackgroundColor)
    one.setPlotAreaBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.plotAreaBackgroundColor(), QColor(12, 34, 56, 255))
    other.setPlotAreaBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.plotAreaBackgroundColor(), QColor(200, 100, 50, 128))

  def test_set_plot_area_background_visible(self) -> None:
    """What 'setPlotAreaBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setPlotAreaBackgroundVisible(bool
    #      newBackgroundVisibility)
    one.setPlotAreaBackgroundVisible(True)
    other.setPlotAreaBackgroundVisible(False)
    self.assertAnswer(other.isPlotAreaBackgroundVisible(), False)

  def test_set_grid_visible(self) -> None:
    """What 'setGridVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setGridVisible(bool newGridVisibility)
    one.setGridVisible(True)
    other.setGridVisible(False)
    self.assertAnswer(other.isGridVisible(), False)

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setLabelsVisible(bool newLabelsVisibility)
    one.setLabelsVisible(True)
    other.setLabelsVisible(False)
    self.assertAnswer(other.labelsVisible(), False)

  def test_set_label_background_color(self) -> None:
    """What 'setLabelBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setLabelBackgroundColor(QColor
    #      newLabelBackgroundColor)
    one.setLabelBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.labelBackgroundColor(), QColor(12, 34, 56, 255))
    other.setLabelBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.labelBackgroundColor(), QColor(200, 100, 50, 128))

  def test_set_label_text_color(self) -> None:
    """What 'setLabelTextColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setLabelTextColor(QColor newLabelTextColor)
    one.setLabelTextColor(QColor(12, 34, 56))
    self.assertAnswer(one.labelTextColor(), QColor(12, 34, 56, 255))
    other.setLabelTextColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.labelTextColor(), QColor(200, 100, 50, 128))

  def test_set_single_highlight_color(self) -> None:
    """What 'setSingleHighlightColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setSingleHighlightColor(QColor
    #      newSingleHighlightColor)
    one.setSingleHighlightColor(QColor(12, 34, 56))
    self.assertAnswer(one.singleHighlightColor(), QColor(12, 34, 56, 255))
    other.setSingleHighlightColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.singleHighlightColor(), QColor(200, 100, 50, 128))

  def test_set_multi_highlight_color(self) -> None:
    """What 'setMultiHighlightColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setMultiHighlightColor(QColor
    #      newMultiHighlightColor)
    one.setMultiHighlightColor(QColor(12, 34, 56))
    self.assertAnswer(one.multiHighlightColor(), QColor(12, 34, 56, 255))
    other.setMultiHighlightColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.multiHighlightColor(), QColor(200, 100, 50, 128))

  def test_set_single_highlight_gradient(self) -> None:
    """What 'setSingleHighlightGradient' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setSingleHighlightGradient(const QLinearGradient
    #      &gradient)
    one.setSingleHighlightGradient(
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setSingleHighlightGradient(
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_multi_highlight_gradient(self) -> None:
    """What 'setMultiHighlightGradient' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setMultiHighlightGradient(const QLinearGradient
    #      &gradient)
    one.setMultiHighlightGradient(
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setMultiHighlightGradient(
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_label_font(self) -> None:
    """What 'setLabelFont' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setLabelFont(const QFont &newFont)
    one.setLabelFont(QFont('Hello World', 12))
    self.assertAnswer(one.labelFont(), QFont('Hello World', 12, 400, False))
    other.setLabelFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.labelFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_series_colors(self) -> None:
    """What 'setSeriesColors' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setSeriesColors(const QList<QColor>
    #      &newSeriesColors)
    one.setSeriesColors(
        QList[QColor](
            [
                QColor(12, 34, 56),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127)]))
    self.assertAnswer(
        one.seriesColors(),
        QList[QColor](
            [
                QColor(12, 34, 56, 255),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255)]))
    other.setSeriesColors(
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127),
                QColor(12, 34, 56)]))
    self.assertAnswer(
        other.seriesColors(),
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255),
                QColor(12, 34, 56, 255)]))

  def test_set_border_colors(self) -> None:
    """What 'setBorderColors' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setBorderColors(const QList<QColor>
    #      &newBorderColors)
    one.setBorderColors(
        QList[QColor](
            [
                QColor(12, 34, 56),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127)]))
    self.assertAnswer(
        one.borderColors(),
        QList[QColor](
            [
                QColor(12, 34, 56, 255),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255)]))
    other.setBorderColors(
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127),
                QColor(12, 34, 56)]))
    self.assertAnswer(
        other.borderColors(),
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255),
                QColor(12, 34, 56, 255)]))

  def test_set_series_gradients(self) -> None:
    """What 'setSeriesGradients' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setSeriesGradients(const QList<QLinearGradient>
    #      &newSeriesGradients)
    one.setSeriesGradients(
        QList[QLinearGradient](
            [
                QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)),
                QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)),
                QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5))]))
    self.assertEqual(len(one.seriesGradients()), 3)
    other.setSeriesGradients(
        QList[QLinearGradient](
            [
                QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)),
                QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)),
                QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0))]))
    self.assertEqual(len(other.seriesGradients()), 3)

  def test_set_label_background_visible(self) -> None:
    """What 'setLabelBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setLabelBackgroundVisible(bool
    #      newLabelBackgroundVisibility)
    one.setLabelBackgroundVisible(True)
    other.setLabelBackgroundVisible(False)
    self.assertAnswer(other.isLabelBackgroundVisible(), False)

  def test_set_label_border_visible(self) -> None:
    """What 'setLabelBorderVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setLabelBorderVisible(bool
    #      newLabelBorderVisibility)
    one.setLabelBorderVisible(True)
    other.setLabelBorderVisible(False)
    self.assertAnswer(other.isLabelBorderVisible(), False)

  def test_set_border_width(self) -> None:
    """What 'setBorderWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setBorderWidth(qreal newBorderWidth)
    one.setBorderWidth(1.5)
    self.assertAnswer(one.borderWidth(), 1.5)
    other.setBorderWidth(0.25)
    self.assertAnswer(other.borderWidth(), 0.25)

  def test_set_axis_xlabel_font(self) -> None:
    """What 'setAxisXLabelFont' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setAxisXLabelFont(const QFont &newAxisXLabelFont)
    one.setAxisXLabelFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.axisXLabelFont(), QFont('Hello World', 12, 400, False))
    other.setAxisXLabelFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(
        other.axisXLabelFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_axis_ylabel_font(self) -> None:
    """What 'setAxisYLabelFont' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setAxisYLabelFont(const QFont &newAxisYLabelFont)
    one.setAxisYLabelFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.axisYLabelFont(), QFont('Hello World', 12, 400, False))
    other.setAxisYLabelFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(
        other.axisYLabelFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_axis_zlabel_font(self) -> None:
    """What 'setAxisZLabelFont' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setAxisZLabelFont(const QFont &newAxisZLabelFont)
    one.setAxisZLabelFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.axisZLabelFont(), QFont('Hello World', 12, 400, False))
    other.setAxisZLabelFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(
        other.axisZLabelFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_grid(self) -> None:
    """What 'setGrid' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setGrid(const QGraphsLine &newGrid)
    one.setGrid(QGraphsLine())
    other.setGrid(QGraphsLine())

  def test_set_axis_x(self) -> None:
    """What 'setAxisX' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setAxisX(const QGraphsLine &newAxisX)
    one.setAxisX(QGraphsLine())
    other.setAxisX(QGraphsLine())

  def test_set_axis_y(self) -> None:
    """What 'setAxisY' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setAxisY(const QGraphsLine &newAxisY)
    one.setAxisY(QGraphsLine())
    other.setAxisY(QGraphsLine())

  def test_set_axis_z(self) -> None:
    """What 'setAxisZ' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::setAxisZ(const QGraphsLine &newAxisZ)
    one.setAxisZ(QGraphsLine())
    other.setAxisZ(QGraphsLine())

  def test_made(self) -> None:
    """What a new QGraphsTheme answers."""
    #  QGraphsTheme::QGraphsTheme(QObject *parent)
    parent = QObject()
    made = QGraphsTheme(parent)
    parent2 = QObject()
    made = QGraphsTheme(parent2)
    made = QGraphsTheme()

  def test_reset_theme_dirty(self) -> None:
    """What 'resetThemeDirty' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::resetThemeDirty()
    one.resetThemeDirty()
    self.assertAnswer(one.themeDirty(), False)
    other.resetThemeDirty()
    self.assertAnswer(other.themeDirty(), False)

  def test_reset_color_theme(self) -> None:
    """What 'resetColorTheme' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::resetColorTheme()
    one.resetColorTheme()
    other.resetColorTheme()

  def test_dirty_bits(self) -> None:
    """What 'dirtyBits' answers."""
    one, other = self.one, self.other
    #  QGraphsThemeDirtyBitField *QGraphsTheme::dirtyBits()
    self.assertIsNotNone(one.dirtyBits())
    self.assertIsNotNone(other.dirtyBits())

  def test_reset_dirty_bits(self) -> None:
    """What 'resetDirtyBits' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::resetDirtyBits()
    one.resetDirtyBits()
    other.resetDirtyBits()

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::update()
    self.assertEmits(one.update, (), ())
    self.assertEmits(other.update, (), ())

  def test_color_scheme_changed(self) -> None:
    """What 'colorSchemeChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::colorSchemeChanged()
    self.assertEmits(one.colorSchemeChanged, (), ())
    self.assertEmits(other.colorSchemeChanged, (), ())

  def test_theme_changed(self) -> None:
    """What 'themeChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::themeChanged(QGraphsTheme::Theme theme)
    self.assertEmits(
        one.themeChanged,
        (QGraphsTheme.Theme.QtGreenNeon,),
        (QGraphsTheme.Theme.QtGreenNeon,))
    self.assertEmits(
        other.themeChanged,
        (QGraphsTheme.Theme.UserDefined,),
        (QGraphsTheme.Theme.UserDefined,))

  def test_color_style_changed(self) -> None:
    """What 'colorStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::colorStyleChanged(QGraphsTheme::ColorStyle type)
    self.assertEmits(
        one.colorStyleChanged,
        (QGraphsTheme.ColorStyle.ObjectGradient,),
        (QGraphsTheme.ColorStyle.ObjectGradient,))
    self.assertEmits(
        other.colorStyleChanged,
        (QGraphsTheme.ColorStyle.RangeGradient,),
        (QGraphsTheme.ColorStyle.RangeGradient,))

  def test_background_color_changed(self) -> None:
    """What 'backgroundColorChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::backgroundColorChanged()
    self.assertEmits(one.backgroundColorChanged, (), ())
    self.assertEmits(other.backgroundColorChanged, (), ())

  def test_background_visible_changed(self) -> None:
    """What 'backgroundVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::backgroundVisibleChanged()
    self.assertEmits(one.backgroundVisibleChanged, (), ())
    self.assertEmits(other.backgroundVisibleChanged, (), ())

  def test_plot_area_background_color_changed(self) -> None:
    """What 'plotAreaBackgroundColorChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::plotAreaBackgroundColorChanged()
    self.assertEmits(one.plotAreaBackgroundColorChanged, (), ())
    self.assertEmits(other.plotAreaBackgroundColorChanged, (), ())

  def test_plot_area_background_visible_changed(self) -> None:
    """What 'plotAreaBackgroundVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::plotAreaBackgroundVisibleChanged()
    self.assertEmits(one.plotAreaBackgroundVisibleChanged, (), ())
    self.assertEmits(other.plotAreaBackgroundVisibleChanged, (), ())

  def test_grid_visible_changed(self) -> None:
    """What 'gridVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::gridVisibleChanged()
    self.assertEmits(one.gridVisibleChanged, (), ())
    self.assertEmits(other.gridVisibleChanged, (), ())

  def test_labels_visible_changed(self) -> None:
    """What 'labelsVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::labelsVisibleChanged()
    self.assertEmits(one.labelsVisibleChanged, (), ())
    self.assertEmits(other.labelsVisibleChanged, (), ())

  def test_label_background_color_changed(self) -> None:
    """What 'labelBackgroundColorChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::labelBackgroundColorChanged()
    self.assertEmits(one.labelBackgroundColorChanged, (), ())
    self.assertEmits(other.labelBackgroundColorChanged, (), ())

  def test_label_text_color_changed(self) -> None:
    """What 'labelTextColorChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::labelTextColorChanged()
    self.assertEmits(one.labelTextColorChanged, (), ())
    self.assertEmits(other.labelTextColorChanged, (), ())

  def test_single_highlight_color_changed(self) -> None:
    """What 'singleHighlightColorChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::singleHighlightColorChanged(QColor color)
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
    #  void QGraphsTheme::multiHighlightColorChanged(QColor color)
    self.assertEmits(
        one.multiHighlightColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.multiHighlightColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_label_font_changed(self) -> None:
    """What 'labelFontChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::labelFontChanged()
    self.assertEmits(one.labelFontChanged, (), ())
    self.assertEmits(other.labelFontChanged, (), ())

  def test_label_background_visible_changed(self) -> None:
    """What 'labelBackgroundVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::labelBackgroundVisibleChanged()
    self.assertEmits(one.labelBackgroundVisibleChanged, (), ())
    self.assertEmits(other.labelBackgroundVisibleChanged, (), ())

  def test_label_border_visible_changed(self) -> None:
    """What 'labelBorderVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::labelBorderVisibleChanged()
    self.assertEmits(one.labelBorderVisibleChanged, (), ())
    self.assertEmits(other.labelBorderVisibleChanged, (), ())

  def test_series_colors_changed(self) -> None:
    """What 'seriesColorsChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::seriesColorsChanged(const QList<QColor> &list)
    self.assertEmits(
        one.seriesColorsChanged,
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
        other.seriesColorsChanged,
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

  def test_border_colors_changed(self) -> None:
    """What 'borderColorsChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::borderColorsChanged()
    self.assertEmits(one.borderColorsChanged, (), ())
    self.assertEmits(other.borderColorsChanged, (), ())

  def test_border_width_changed(self) -> None:
    """What 'borderWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::borderWidthChanged()
    self.assertEmits(one.borderWidthChanged, (), ())
    self.assertEmits(other.borderWidthChanged, (), ())

  def test_single_highlight_gradient_qmlchanged(self) -> None:
    """What 'singleHighlightGradientQMLChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::singleHighlightGradientQMLChanged()
    self.assertEmits(one.singleHighlightGradientQMLChanged, (), ())
    self.assertEmits(other.singleHighlightGradientQMLChanged, (), ())

  def test_multi_highlight_gradient_qmlchanged(self) -> None:
    """What 'multiHighlightGradientQMLChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::multiHighlightGradientQMLChanged()
    self.assertEmits(one.multiHighlightGradientQMLChanged, (), ())
    self.assertEmits(other.multiHighlightGradientQMLChanged, (), ())

  def test_axis_xlabel_font_changed(self) -> None:
    """What 'axisXLabelFontChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::axisXLabelFontChanged()
    self.assertEmits(one.axisXLabelFontChanged, (), ())
    self.assertEmits(other.axisXLabelFontChanged, (), ())

  def test_axis_ylabel_font_changed(self) -> None:
    """What 'axisYLabelFontChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::axisYLabelFontChanged()
    self.assertEmits(one.axisYLabelFontChanged, (), ())
    self.assertEmits(other.axisYLabelFontChanged, (), ())

  def test_axis_zlabel_font_changed(self) -> None:
    """What 'axisZLabelFontChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::axisZLabelFontChanged()
    self.assertEmits(one.axisZLabelFontChanged, (), ())
    self.assertEmits(other.axisZLabelFontChanged, (), ())

  def test_grid_changed(self) -> None:
    """What 'gridChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::gridChanged()
    self.assertEmits(one.gridChanged, (), ())
    self.assertEmits(other.gridChanged, (), ())

  def test_axis_xchanged(self) -> None:
    """What 'axisXChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::axisXChanged()
    self.assertEmits(one.axisXChanged, (), ())
    self.assertEmits(other.axisXChanged, (), ())

  def test_axis_ychanged(self) -> None:
    """What 'axisYChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::axisYChanged()
    self.assertEmits(one.axisYChanged, (), ())
    self.assertEmits(other.axisYChanged, (), ())

  def test_axis_zchanged(self) -> None:
    """What 'axisZChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::axisZChanged()
    self.assertEmits(one.axisZChanged, (), ())
    self.assertEmits(other.axisZChanged, (), ())

  def test_class_begin(self) -> None:
    """What 'classBegin' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::classBegin()
    one.classBegin()
    other.classBegin()

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QGraphsTheme::componentComplete()
    one.componentComplete()
    other.componentComplete()

class TestQGraphsThemeOfQt(TestQGraphsTheme):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
