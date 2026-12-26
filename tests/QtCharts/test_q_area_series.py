"""
TestQAreaSeries asks each function of QAreaSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QAreaSeries, QLineSeries
from cutienator.QtCore import QObject, QPointF, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQAreaSeries(CharonTest):
  """The functions of QAreaSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAreaSeries()
    self.other = QAreaSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAreaSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAreaSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAreaSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAreaSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAreaSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAreaSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QAreaSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.SeriesTypeArea)
    self.assertAnswer(
        other.type(), QAbstractSeries.SeriesType.SeriesTypeArea)

  def test_upper_series(self) -> None:
    """What 'upperSeries' answers."""
    one, other = self.one, self.other
    #  QLineSeries *QAreaSeries::upperSeries() const
    self.assertIsNone(one.upperSeries())
    self.assertIsNone(other.upperSeries())

  def test_lower_series(self) -> None:
    """What 'lowerSeries' answers."""
    one, other = self.one, self.other
    #  QLineSeries *QAreaSeries::lowerSeries() const
    self.assertIsNone(one.lowerSeries())
    self.assertIsNone(other.lowerSeries())

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QAreaSeries::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  QBrush QAreaSeries::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QAreaSeries::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 255))

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QAreaSeries::borderColor() const
    self.assertAnswer(one.borderColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.borderColor(), QColor(0, 0, 0, 255))

  def test_points_visible(self) -> None:
    """What 'pointsVisible' answers."""
    one, other = self.one, self.other
    #  bool QAreaSeries::pointsVisible() const
    self.assertAnswer(one.pointsVisible(), False)
    self.assertAnswer(other.pointsVisible(), False)

  def test_point_labels_format(self) -> None:
    """What 'pointLabelsFormat' answers."""
    one, other = self.one, self.other
    #  QString QAreaSeries::pointLabelsFormat() const
    self.assertAnswer(one.pointLabelsFormat(), '@xPoint, @yPoint')
    self.assertAnswer(other.pointLabelsFormat(), '@xPoint, @yPoint')

  def test_point_labels_visible(self) -> None:
    """What 'pointLabelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QAreaSeries::pointLabelsVisible() const
    self.assertAnswer(one.pointLabelsVisible(), False)
    self.assertAnswer(other.pointLabelsVisible(), False)

  def test_point_labels_color(self) -> None:
    """What 'pointLabelsColor' answers."""
    one, other = self.one, self.other
    #  QColor QAreaSeries::pointLabelsColor() const
    self.assertAnswer(one.pointLabelsColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.pointLabelsColor(), QColor(0, 0, 0, 255))

  def test_point_labels_clipping(self) -> None:
    """What 'pointLabelsClipping' answers."""
    one, other = self.one, self.other
    #  bool QAreaSeries::pointLabelsClipping() const
    self.assertAnswer(one.pointLabelsClipping(), True)
    self.assertAnswer(other.pointLabelsClipping(), True)

  def test_set_upper_series(self) -> None:
    """What 'setUpperSeries' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setUpperSeries(QLineSeries *series)
    series = QLineSeries()
    one.setUpperSeries(series)
    series2 = QLineSeries()
    other.setUpperSeries(series2)

  def test_set_lower_series(self) -> None:
    """What 'setLowerSeries' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setLowerSeries(QLineSeries *series)
    series = QLineSeries()
    one.setLowerSeries(series)
    series2 = QLineSeries()
    other.setLowerSeries(series2)

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.borderColor(), QColor(12, 34, 56, 255))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.borderColor(), QColor(200, 100, 50, 255))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 255))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_border_color(self) -> None:
    """What 'setBorderColor' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setBorderColor(const QColor &color)
    one.setBorderColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.borderColor(), QColor(12, 34, 56, 255))
    other.setBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.borderColor(), QColor(200, 100, 50, 128))

  def test_set_points_visible(self) -> None:
    """What 'setPointsVisible' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setPointsVisible(bool visible)
    one.setPointsVisible(True)
    self.assertAnswer(one.pointsVisible(), True)
    other.setPointsVisible(False)
    one.setPointsVisible()

  def test_set_point_labels_format(self) -> None:
    """What 'setPointLabelsFormat' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setPointLabelsFormat(const QString &format)
    one.setPointLabelsFormat('Hello World')
    self.assertAnswer(one.pointLabelsFormat(), 'Hello World')
    other.setPointLabelsFormat('abcdefgh')
    self.assertAnswer(other.pointLabelsFormat(), 'abcdefgh')

  def test_set_point_labels_visible(self) -> None:
    """What 'setPointLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setPointLabelsVisible(bool visible)
    one.setPointLabelsVisible(True)
    self.assertAnswer(one.pointLabelsVisible(), True)
    other.setPointLabelsVisible(False)
    one.setPointLabelsVisible()

  def test_set_point_labels_font(self) -> None:
    """What 'setPointLabelsFont' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setPointLabelsFont(const QFont &font)
    one.setPointLabelsFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.pointLabelsFont(), QFont('Hello World', 12, 400, False))
    other.setPointLabelsFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(
        other.pointLabelsFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_point_labels_color(self) -> None:
    """What 'setPointLabelsColor' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setPointLabelsColor(const QColor &color)
    one.setPointLabelsColor(QColor(12, 34, 56))
    self.assertAnswer(one.pointLabelsColor(), QColor(12, 34, 56, 255))
    other.setPointLabelsColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.pointLabelsColor(), QColor(200, 100, 50, 128))

  def test_set_point_labels_clipping(self) -> None:
    """What 'setPointLabelsClipping' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setPointLabelsClipping(bool enabled)
    one.setPointLabelsClipping(True)
    other.setPointLabelsClipping(False)
    self.assertAnswer(other.pointLabelsClipping(), False)
    one.setPointLabelsClipping()

  def test_made(self) -> None:
    """What a new QAreaSeries answers."""
    #  QAreaSeries::QAreaSeries(QLineSeries *upperSeries, QLineSeries
    #      *lowerSeries)
    upperSeries3 = QLineSeries()
    lowerSeries = QLineSeries()
    made = QAreaSeries(upperSeries3, lowerSeries)
    upperSeries4 = QLineSeries()
    lowerSeries2 = QLineSeries()
    made = QAreaSeries(upperSeries4, lowerSeries2)
    upperSeries5 = QLineSeries()
    made = QAreaSeries(upperSeries5)
    #  QAreaSeries::QAreaSeries(QObject *parent)
    parent = QObject()
    made = QAreaSeries(parent)
    parent2 = QObject()
    made = QAreaSeries(parent2)
    made = QAreaSeries()

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::clicked(const QPointF &point)
    self.assertEmits(
        one.clicked, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.clicked, (QPointF(-0.75, 3.25),), (QPointF(-0.75, 3.25),))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::hovered(const QPointF &point, bool state)
    self.assertEmits(
        one.hovered, (QPointF(1.5, -2.0), True), (QPointF(1.5, -2.0), True))
    self.assertEmits(
        other.hovered,
        (QPointF(-0.75, 3.25), False),
        (QPointF(-0.75, 3.25), False))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::pressed(const QPointF &point)
    self.assertEmits(
        one.pressed, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.pressed, (QPointF(-0.75, 3.25),), (QPointF(-0.75, 3.25),))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::released(const QPointF &point)
    self.assertEmits(
        one.released, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.released, (QPointF(-0.75, 3.25),), (QPointF(-0.75, 3.25),))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::doubleClicked(const QPointF &point)
    self.assertEmits(
        one.doubleClicked, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.doubleClicked,
        (QPointF(-0.75, 3.25),),
        (QPointF(-0.75, 3.25),))

  def test_selected(self) -> None:
    """What 'selected' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::selected()
    self.assertEmits(one.selected, (), ())
    self.assertEmits(other.selected, (), ())

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::colorChanged(QColor color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_border_color_changed(self) -> None:
    """What 'borderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::borderColorChanged(QColor color)
    self.assertEmits(
        one.borderColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.borderColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_point_labels_format_changed(self) -> None:
    """What 'pointLabelsFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::pointLabelsFormatChanged(const QString &format)
    self.assertEmits(
        one.pointLabelsFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.pointLabelsFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_point_labels_visibility_changed(self) -> None:
    """What 'pointLabelsVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::pointLabelsVisibilityChanged(bool visible)
    self.assertEmits(one.pointLabelsVisibilityChanged, (True,), (True,))
    self.assertEmits(other.pointLabelsVisibilityChanged, (False,), (False,))

  def test_point_labels_font_changed(self) -> None:
    """What 'pointLabelsFontChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::pointLabelsFontChanged(const QFont &font)
    self.assertEmits(
        one.pointLabelsFontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.pointLabelsFontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_point_labels_color_changed(self) -> None:
    """What 'pointLabelsColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::pointLabelsColorChanged(const QColor &color)
    self.assertEmits(
        one.pointLabelsColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.pointLabelsColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_point_labels_clipping_changed(self) -> None:
    """What 'pointLabelsClippingChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::pointLabelsClippingChanged(bool clipping)
    self.assertEmits(one.pointLabelsClippingChanged, (True,), (True,))
    self.assertEmits(other.pointLabelsClippingChanged, (False,), (False,))

class TestQAreaSeriesOfQt(TestQAreaSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
