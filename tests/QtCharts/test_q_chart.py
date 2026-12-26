"""
TestQChart asks each function of QChart what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAreaSeries, QBarCategoryAxis, QChart
from cutienator.QtCharts import QLegend
from cutienator.QtCore import QEasingCurve, QLocale, QMargins, QPointF
from cutienator.QtCore import QRectF, QSizeF, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QPen
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsRectItem

from tests.charon_test import CharonTest


class TestQChart(CharonTest):
  """The functions of QChart."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChart()
    self.other = QChart()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QChart::tr(const char *s, const char *c, int n)
    self.assertAnswer(QChart.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QChart.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QChart.tr('Hello World'), 'Hello World')
    self.assertAnswer(QChart.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QChart::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractSeries *> QChart::series() const
    self.assertEqual(len(one.series()), 0)
    self.assertEqual(len(other.series()), 0)

  def test_axis_x(self) -> None:
    """What 'axisX' answers."""
    one, other = self.one, self.other
    #  QAbstractAxis *QChart::axisX(QAbstractSeries *series) const
    series = QAreaSeries()
    self.assertIsNone(one.axisX(series))
    series2 = QAreaSeries()
    self.assertIsNone(other.axisX(series2))
    self.assertIsNone(one.axisX())

  def test_axis_y(self) -> None:
    """What 'axisY' answers."""
    one, other = self.one, self.other
    #  QAbstractAxis *QChart::axisY(QAbstractSeries *series) const
    series = QAreaSeries()
    self.assertIsNone(one.axisY(series))
    series2 = QAreaSeries()
    self.assertIsNone(other.axisY(series2))
    self.assertIsNone(one.axisY())

  def test_axes(self) -> None:
    """What 'axes' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractAxis *> QChart::axes(Qt::Orientations orientation,
    #      QAbstractSeries *series) const
    series = QAreaSeries()
    self.assertEqual(len(one.axes(Qt.Orientations.Horizontal, series)), 0)
    series2 = QAreaSeries()
    self.assertEqual(len(other.axes(Qt.Orientations.Vertical, series2)), 0)
    self.assertEqual(len(one.axes()), 0)
    self.assertEqual(len(one.axes(Qt.Orientations.Horizontal)), 0)

  def test_theme(self) -> None:
    """What 'theme' answers."""
    one, other = self.one, self.other
    #  QChart::ChartTheme QChart::theme() const
    self.assertAnswer(one.theme(), QChart.ChartTheme.ChartThemeLight)
    self.assertAnswer(other.theme(), QChart.ChartTheme.ChartThemeLight)

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QChart::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_title_brush(self) -> None:
    """What 'titleBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QChart::titleBrush() const
    self.assertAnswer(
        one.titleBrush(), QBrush(QColor(64, 64, 68, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.titleBrush(),
        QBrush(QColor(64, 64, 68, 255), Qt.BrushStyle(1)))

  def test_background_pen(self) -> None:
    """What 'backgroundPen' answers."""
    one, other = self.one, self.other
    #  QPen QChart::backgroundPen() const
    self.assertAnswer(
        one.backgroundPen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.backgroundPen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_is_background_visible(self) -> None:
    """What 'isBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QChart::isBackgroundVisible() const
    self.assertAnswer(one.isBackgroundVisible(), True)
    self.assertAnswer(other.isBackgroundVisible(), True)

  def test_is_drop_shadow_enabled(self) -> None:
    """What 'isDropShadowEnabled' answers."""
    one, other = self.one, self.other
    #  bool QChart::isDropShadowEnabled() const
    self.assertAnswer(one.isDropShadowEnabled(), False)
    self.assertAnswer(other.isDropShadowEnabled(), False)

  def test_background_roundness(self) -> None:
    """What 'backgroundRoundness' answers."""
    one, other = self.one, self.other
    #  qreal QChart::backgroundRoundness() const
    self.assertAnswer(one.backgroundRoundness(), 5.0)
    self.assertAnswer(other.backgroundRoundness(), 5.0)

  def test_animation_options(self) -> None:
    """What 'animationOptions' answers."""
    one, other = self.one, self.other
    #  AnimationOptions QChart::animationOptions() const
    self.assertAnswer(
        one.animationOptions(), QChart.AnimationOptions.NoAnimation)
    self.assertAnswer(
        other.animationOptions(), QChart.AnimationOptions.NoAnimation)

  def test_animation_duration(self) -> None:
    """What 'animationDuration' answers."""
    one, other = self.one, self.other
    #  int QChart::animationDuration() const
    self.assertAnswer(one.animationDuration(), 1000)
    self.assertAnswer(other.animationDuration(), 1000)

  def test_animation_easing_curve(self) -> None:
    """What 'animationEasingCurve' answers."""
    one, other = self.one, self.other
    #  QEasingCurve QChart::animationEasingCurve() const
    self.assertAnswer(
        one.animationEasingCurve(), QEasingCurve(QEasingCurve.Type(10)))
    self.assertAnswer(
        other.animationEasingCurve(), QEasingCurve(QEasingCurve.Type(10)))

  def test_legend(self) -> None:
    """What 'legend' answers."""
    one, other = self.one, self.other
    #  QLegend *QChart::legend() const
    self.assertIs(type(one.legend()), QLegend)
    self.assertIs(type(other.legend()), QLegend)

  def test_margins(self) -> None:
    """What 'margins' answers."""
    one, other = self.one, self.other
    #  QMargins QChart::margins() const
    self.assertAnswer(one.margins(), QMargins(20, 20, 20, 20))
    self.assertAnswer(other.margins(), QMargins(20, 20, 20, 20))

  def test_plot_area(self) -> None:
    """What 'plotArea' answers."""
    one, other = self.one, self.other
    #  QRectF QChart::plotArea() const
    self.assertAnswer(one.plotArea(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.plotArea(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_plot_area_background_brush(self) -> None:
    """What 'plotAreaBackgroundBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QChart::plotAreaBackgroundBrush() const
    self.assertAnswer(
        one.plotAreaBackgroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.plotAreaBackgroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_plot_area_background_pen(self) -> None:
    """What 'plotAreaBackgroundPen' answers."""
    one, other = self.one, self.other
    #  QPen QChart::plotAreaBackgroundPen() const
    self.assertAnswer(
        one.plotAreaBackgroundPen(),
        QPen(
            QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.plotAreaBackgroundPen(),
        QPen(
            QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_is_plot_area_background_visible(self) -> None:
    """What 'isPlotAreaBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QChart::isPlotAreaBackgroundVisible() const
    self.assertAnswer(one.isPlotAreaBackgroundVisible(), False)
    self.assertAnswer(other.isPlotAreaBackgroundVisible(), False)

  def test_localize_numbers(self) -> None:
    """What 'localizeNumbers' answers."""
    one, other = self.one, self.other
    #  bool QChart::localizeNumbers() const
    self.assertAnswer(one.localizeNumbers(), False)
    self.assertAnswer(other.localizeNumbers(), False)

  def test_chart_type(self) -> None:
    """What 'chartType' answers."""
    one, other = self.one, self.other
    #  ChartType QChart::chartType() const
    self.assertAnswer(one.chartType(), QChart.ChartType.ChartTypeCartesian)
    self.assertAnswer(other.chartType(), QChart.ChartType.ChartTypeCartesian)

  def test_set_axis_x(self) -> None:
    """What 'setAxisX' answers."""
    one, other = self.one, self.other
    #  void QChart::setAxisX(QAbstractAxis *axis, QAbstractSeries *series)
    axis = QBarCategoryAxis()
    series = QAreaSeries()
    one.setAxisX(axis, series)
    self.assertEqual(len(one.childItems()), 12)
    self.assertAnswer(one.minimumWidth(), 74.0)
    self.assertAnswer(one.preferredWidth(), 74.0)
    axis2 = QBarCategoryAxis()
    series2 = QAreaSeries()
    other.setAxisX(axis2, series2)
    self.assertEqual(len(other.childItems()), 12)
    self.assertAnswer(other.minimumWidth(), 74.0)
    self.assertAnswer(other.preferredWidth(), 74.0)
    axis3 = QBarCategoryAxis()
    one.setAxisX(axis3)
    self.assertEqual(len(one.childItems()), 20)

  def test_set_axis_y(self) -> None:
    """What 'setAxisY' answers."""
    one, other = self.one, self.other
    #  void QChart::setAxisY(QAbstractAxis *axis, QAbstractSeries *series)
    axis = QBarCategoryAxis()
    series = QAreaSeries()
    one.setAxisY(axis, series)
    self.assertEqual(len(one.childItems()), 12)
    self.assertAnswer(one.minimumHeight(), 74.0)
    self.assertAnswer(one.preferredHeight(), 74.0)
    axis2 = QBarCategoryAxis()
    series2 = QAreaSeries()
    other.setAxisY(axis2, series2)
    self.assertEqual(len(other.childItems()), 12)
    self.assertAnswer(other.minimumHeight(), 74.0)
    self.assertAnswer(other.preferredHeight(), 74.0)
    axis3 = QBarCategoryAxis()
    one.setAxisY(axis3)
    self.assertEqual(len(one.childItems()), 20)

  def test_set_theme(self) -> None:
    """What 'setTheme' answers."""
    one, other = self.one, self.other
    #  void QChart::setTheme(QChart::ChartTheme theme)
    one.setTheme(QChart.ChartTheme.ChartThemeBlueCerulean)
    self.assertAnswer(one.theme(), QChart.ChartTheme.ChartThemeBlueCerulean)
    self.assertAnswer(
        one.titleBrush(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    other.setTheme(QChart.ChartTheme.ChartThemeQt)
    self.assertAnswer(other.theme(), QChart.ChartTheme.ChartThemeQt)
    self.assertAnswer(
        other.titleBrush(),
        QBrush(QColor(53, 50, 47, 255), Qt.BrushStyle(1)))

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QChart::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_title_font(self) -> None:
    """What 'setTitleFont' answers."""
    one, other = self.one, self.other
    #  void QChart::setTitleFont(const QFont &font)
    one.setTitleFont(QFont('Hello World', 12))
    self.assertAnswer(one.titleFont(), QFont('Hello World', 12, 400, False))
    other.setTitleFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.titleFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_title_brush(self) -> None:
    """What 'setTitleBrush' answers."""
    one, other = self.one, self.other
    #  void QChart::setTitleBrush(const QBrush &brush)
    one.setTitleBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.titleBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setTitleBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.titleBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))

  def test_set_background_brush(self) -> None:
    """What 'setBackgroundBrush' answers."""
    one, other = self.one, self.other
    #  void QChart::setBackgroundBrush(const QBrush &brush)
    one.setBackgroundBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.backgroundBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBackgroundBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.backgroundBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_background_pen(self) -> None:
    """What 'setBackgroundPen' answers."""
    one, other = self.one, self.other
    #  void QChart::setBackgroundPen(const QPen &pen)
    one.setBackgroundPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.backgroundPen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setBackgroundPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.backgroundPen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_background_visible(self) -> None:
    """What 'setBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QChart::setBackgroundVisible(bool visible)
    one.setBackgroundVisible(True)
    other.setBackgroundVisible(False)
    self.assertAnswer(other.isBackgroundVisible(), False)
    one.setBackgroundVisible()

  def test_set_drop_shadow_enabled(self) -> None:
    """What 'setDropShadowEnabled' answers."""
    one, other = self.one, self.other
    #  void QChart::setDropShadowEnabled(bool enabled)
    one.setDropShadowEnabled(True)
    self.assertAnswer(one.isDropShadowEnabled(), True)
    other.setDropShadowEnabled(False)
    one.setDropShadowEnabled()

  def test_set_background_roundness(self) -> None:
    """What 'setBackgroundRoundness' answers."""
    one, other = self.one, self.other
    #  void QChart::setBackgroundRoundness(qreal diameter)
    one.setBackgroundRoundness(1.5)
    self.assertAnswer(one.backgroundRoundness(), 1.5)
    other.setBackgroundRoundness(0.25)
    self.assertAnswer(other.backgroundRoundness(), 0.25)

  def test_set_animation_options(self) -> None:
    """What 'setAnimationOptions' answers."""
    one, other = self.one, self.other
    #  void QChart::setAnimationOptions(AnimationOptions options)
    one.setAnimationOptions(QChart.AnimationOptions.GridAxisAnimations)
    self.assertAnswer(
        one.animationOptions(), QChart.AnimationOptions.GridAxisAnimations)
    other.setAnimationOptions(QChart.AnimationOptions.AllAnimations)
    self.assertAnswer(
        other.animationOptions(), QChart.AnimationOptions.AllAnimations)

  def test_set_animation_duration(self) -> None:
    """What 'setAnimationDuration' answers."""
    one, other = self.one, self.other
    #  void QChart::setAnimationDuration(int msecs)
    one.setAnimationDuration(2)
    self.assertAnswer(one.animationDuration(), 2)
    other.setAnimationDuration(3)
    self.assertAnswer(other.animationDuration(), 3)

  def test_set_animation_easing_curve(self) -> None:
    """What 'setAnimationEasingCurve' answers."""
    one, other = self.one, self.other
    #  void QChart::setAnimationEasingCurve(const QEasingCurve &curve)
    one.setAnimationEasingCurve(QEasingCurve(QEasingCurve.Type.InQuad))
    self.assertAnswer(
        one.animationEasingCurve(), QEasingCurve(QEasingCurve.Type(1)))
    other.setAnimationEasingCurve(QEasingCurve(QEasingCurve.Type.OutBounce))
    self.assertAnswer(
        other.animationEasingCurve(), QEasingCurve(QEasingCurve.Type(38)))

  def test_set_margins(self) -> None:
    """What 'setMargins' answers."""
    one, other = self.one, self.other
    #  void QChart::setMargins(const QMargins &margins)
    one.setMargins(QMargins(1, 2, 3, 4))
    self.assertAnswer(one.margins(), QMargins(1, 2, 3, 4))
    self.assertAnswer(one.minimumSize(), QSizeF(37.0, 39.0))
    self.assertAnswer(one.minimumWidth(), 37.0)
    self.assertAnswer(one.minimumHeight(), 39.0)
    self.assertAnswer(one.preferredSize(), QSizeF(37.0, 39.0))
    self.assertAnswer(one.preferredWidth(), 37.0)
    self.assertAnswer(one.preferredHeight(), 39.0)
    other.setMargins(QMargins(9, 7, 5, 6))
    self.assertAnswer(other.margins(), QMargins(9, 7, 5, 6))
    self.assertAnswer(other.minimumSize(), QSizeF(47.0, 46.0))
    self.assertAnswer(other.minimumWidth(), 47.0)
    self.assertAnswer(other.minimumHeight(), 46.0)
    self.assertAnswer(other.preferredSize(), QSizeF(47.0, 46.0))
    self.assertAnswer(other.preferredWidth(), 47.0)
    self.assertAnswer(other.preferredHeight(), 46.0)

  def test_set_plot_area(self) -> None:
    """What 'setPlotArea' answers."""
    one, other = self.one, self.other
    #  void QChart::setPlotArea(const QRectF &rect)
    one.setPlotArea(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.plotArea(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setPlotArea(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.plotArea(), QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_plot_area_background_brush(self) -> None:
    """What 'setPlotAreaBackgroundBrush' answers."""
    one, other = self.one, self.other
    #  void QChart::setPlotAreaBackgroundBrush(const QBrush &brush)
    one.setPlotAreaBackgroundBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.plotAreaBackgroundBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setPlotAreaBackgroundBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.plotAreaBackgroundBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_plot_area_background_pen(self) -> None:
    """What 'setPlotAreaBackgroundPen' answers."""
    one, other = self.one, self.other
    #  void QChart::setPlotAreaBackgroundPen(const QPen &pen)
    one.setPlotAreaBackgroundPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.plotAreaBackgroundPen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setPlotAreaBackgroundPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.plotAreaBackgroundPen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_plot_area_background_visible(self) -> None:
    """What 'setPlotAreaBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QChart::setPlotAreaBackgroundVisible(bool visible)
    one.setPlotAreaBackgroundVisible(True)
    self.assertAnswer(one.isPlotAreaBackgroundVisible(), True)
    other.setPlotAreaBackgroundVisible(False)
    one.setPlotAreaBackgroundVisible()

  def test_set_localize_numbers(self) -> None:
    """What 'setLocalizeNumbers' answers."""
    one, other = self.one, self.other
    #  void QChart::setLocalizeNumbers(bool localize)
    one.setLocalizeNumbers(True)
    self.assertAnswer(one.localizeNumbers(), True)
    other.setLocalizeNumbers(False)

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QChart::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.assertAnswer(one.locale(), QLocale('de_DE'))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(other.locale(), QLocale('en_US'))

  def test_made(self) -> None:
    """What a new QChart answers."""
    #  QChart::QChart(QGraphicsItem *parent, Qt::WindowFlags wFlags)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QChart(parent3, Qt.WindowFlags.Window)
    self.assertAnswer(
        made.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowMinimizeButtonHint |
        Qt.WindowFlags.WindowMaximizeButtonHint)
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    self.assertAnswer(made.isWindow(), True)
    self.assertAnswer(made.isPanel(), True)
    self.assertAnswer(
        made.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges |
        QGraphicsItem.GraphicsItemFlags.ItemIsPanel)
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QChart(parent4, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(
        made.windowFlags(), Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QChart()
    parent5 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QChart(parent5)
    #  QChart::QChart(QChart::ChartType type, QGraphicsItem *parent,
    #      Qt::WindowFlags wFlags)
    parent6 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QChart(
        QChart.ChartType.ChartTypeCartesian, parent6, Qt.WindowFlags.Window)
    self.assertAnswer(
        made.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowMinimizeButtonHint |
        Qt.WindowFlags.WindowMaximizeButtonHint)
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    self.assertAnswer(made.isWindow(), True)
    self.assertAnswer(made.isPanel(), True)
    self.assertAnswer(
        made.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges |
        QGraphicsItem.GraphicsItemFlags.ItemIsPanel)
    parent7 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QChart(
        QChart.ChartType.ChartTypePolar,
        parent7,
        Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.chartType(), QChart.ChartType.ChartTypePolar)
    self.assertAnswer(
        made.windowFlags(), Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.minimumSize(), QSizeF(76.0, 76.0))
    self.assertAnswer(made.minimumWidth(), 76.0)
    self.assertAnswer(made.minimumHeight(), 76.0)
    self.assertAnswer(made.preferredSize(), QSizeF(76.0, 76.0))
    self.assertAnswer(made.preferredWidth(), 76.0)
    self.assertAnswer(made.preferredHeight(), 76.0)

  def test_add_series(self) -> None:
    """What 'addSeries' answers."""
    one, other = self.one, self.other
    #  void QChart::addSeries(QAbstractSeries *series)
    series = QAreaSeries()
    one.addSeries(series)
    self.assertEqual(len(one.series()), 1)
    self.assertEqual(len(one.childItems()), 5)
    series2 = QAreaSeries()
    other.addSeries(series2)
    self.assertEqual(len(other.series()), 1)
    self.assertEqual(len(other.childItems()), 5)

  def test_remove_series(self) -> None:
    """What 'removeSeries' answers."""
    one, other = self.one, self.other
    #  void QChart::removeSeries(QAbstractSeries *series)
    series = QAreaSeries()
    one.removeSeries(series)
    series2 = QAreaSeries()
    other.removeSeries(series2)

  def test_remove_all_series(self) -> None:
    """What 'removeAllSeries' answers."""
    one, other = self.one, self.other
    #  void QChart::removeAllSeries()
    one.removeAllSeries()
    other.removeAllSeries()

  def test_add_axis(self) -> None:
    """What 'addAxis' answers."""
    one = self.one
    #  void QChart::addAxis(QAbstractAxis *axis, Qt::Alignment alignment)
    axis = QBarCategoryAxis()
    one.addAxis(axis, Qt.Alignment.AlignLeft)
    self.assertEqual(len(one.childItems()), 12)
    self.assertAnswer(one.minimumHeight(), 74.0)
    self.assertAnswer(one.preferredHeight(), 74.0)

  def test_remove_axis(self) -> None:
    """What 'removeAxis' answers."""
    one, other = self.one, self.other
    #  void QChart::removeAxis(QAbstractAxis *axis)
    axis = QBarCategoryAxis()
    one.removeAxis(axis)
    axis2 = QBarCategoryAxis()
    other.removeAxis(axis2)

  def test_create_default_axes(self) -> None:
    """What 'createDefaultAxes' answers."""
    one, other = self.one, self.other
    #  void QChart::createDefaultAxes()
    one.createDefaultAxes()
    other.createDefaultAxes()

  def test_zoom_in(self) -> None:
    """What 'zoomIn' answers."""
    one, other = self.one, self.other
    #  void QChart::zoomIn()
    one.zoomIn()
    other.zoomIn()
    #  void QChart::zoomIn(const QRectF &rect)
    one.zoomIn(QRectF(1.5, 2.0, 40.0, 30.5))
    other.zoomIn(QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_zoom_out(self) -> None:
    """What 'zoomOut' answers."""
    one, other = self.one, self.other
    #  void QChart::zoomOut()
    one.zoomOut()
    other.zoomOut()

  def test_zoom(self) -> None:
    """What 'zoom' answers."""
    one, other = self.one, self.other
    #  void QChart::zoom(qreal factor)
    one.zoom(1.5)
    other.zoom(0.25)

  def test_zoom_reset(self) -> None:
    """What 'zoomReset' answers."""
    one, other = self.one, self.other
    #  void QChart::zoomReset()
    one.zoomReset()
    other.zoomReset()

  def test_is_zoomed(self) -> None:
    """What 'isZoomed' answers."""
    one, other = self.one, self.other
    #  bool QChart::isZoomed()
    self.assertAnswer(one.isZoomed(), False)
    self.assertAnswer(other.isZoomed(), False)

  def test_scroll(self) -> None:
    """What 'scroll' answers."""
    one, other = self.one, self.other
    #  void QChart::scroll(qreal dx, qreal dy)
    one.scroll(1.5, 0.25)
    other.scroll(0.25, 3.0)

  def test_map_to_value(self) -> None:
    """What 'mapToValue' answers."""
    one, other = self.one, self.other
    #  QPointF QChart::mapToValue(const QPointF &position, QAbstractSeries
    #      *series)
    series = QAreaSeries()
    self.assertAnswer(
        one.mapToValue(QPointF(1.5, -2.0), series), QPointF(0.0, 0.0))
    series2 = QAreaSeries()
    self.assertAnswer(
        other.mapToValue(QPointF(-0.75, 3.25), series2), QPointF(0.0, 0.0))
    self.assertAnswer(one.mapToValue(QPointF(1.5, -2.0)), QPointF(0.0, 0.0))

  def test_map_to_position(self) -> None:
    """What 'mapToPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QChart::mapToPosition(const QPointF &value, QAbstractSeries
    #      *series)
    series = QAreaSeries()
    self.assertAnswer(
        one.mapToPosition(QPointF(1.5, -2.0), series), QPointF(0.0, 0.0))
    series2 = QAreaSeries()
    self.assertAnswer(
        other.mapToPosition(QPointF(-0.75, 3.25), series2),
        QPointF(0.0, 0.0))
    self.assertAnswer(
        one.mapToPosition(QPointF(1.5, -2.0)), QPointF(0.0, 0.0))

  def test_plot_area_changed(self) -> None:
    """What 'plotAreaChanged' answers."""
    one, other = self.one, self.other
    #  void QChart::plotAreaChanged(const QRectF &plotArea)
    self.assertEmits(
        one.plotAreaChanged,
        (QRectF(1.5, 2.0, 40.0, 30.5),),
        (QRectF(1.5, 2.0, 40.0, 30.5),))
    self.assertEmits(
        other.plotAreaChanged,
        (QRectF(-5.25, 10.0, 25.0, 15.0),),
        (QRectF(-5.25, 10.0, 25.0, 15.0),))
