"""
TestQScatterSeries asks each function of QScatterSeries what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QScatterSeries
from cutienator.QtCore import QObject, Qt
from cutienator.QtGui import QBrush, QColor, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQScatterSeries(CharonTest):
  """The functions of QScatterSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScatterSeries()
    self.other = QScatterSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScatterSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScatterSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScatterSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScatterSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScatterSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QScatterSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QScatterSeries::type() const
    self.assertAnswer(
        one.type(), QAbstractSeries.SeriesType.SeriesTypeScatter)
    self.assertAnswer(
        other.type(), QAbstractSeries.SeriesType.SeriesTypeScatter)

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  QBrush QScatterSeries::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QScatterSeries::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 255))

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QScatterSeries::borderColor() const
    self.assertAnswer(one.borderColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.borderColor(), QColor(0, 0, 0, 255))

  def test_marker_shape(self) -> None:
    """What 'markerShape' answers."""
    one, other = self.one, self.other
    #  MarkerShape QScatterSeries::markerShape() const
    self.assertAnswer(
        one.markerShape(), QScatterSeries.MarkerShape.MarkerShapeCircle)
    self.assertAnswer(
        other.markerShape(), QScatterSeries.MarkerShape.MarkerShapeCircle)

  def test_marker_size(self) -> None:
    """What 'markerSize' answers."""
    one, other = self.one, self.other
    #  qreal QScatterSeries::markerSize() const
    self.assertAnswer(one.markerSize(), 15.0)
    self.assertAnswer(other.markerSize(), 15.0)

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(one.borderColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(other.borderColor(), QColor(200, 100, 50, 255))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::setBrush(const QBrush &brush)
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
    #  void QScatterSeries::setColor(const QColor &color)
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
    #  void QScatterSeries::setBorderColor(const QColor &color)
    one.setBorderColor(QColor(12, 34, 56))
    self.assertAnswer(one.borderColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.borderColor(), QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_marker_shape(self) -> None:
    """What 'setMarkerShape' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::setMarkerShape(MarkerShape shape)
    one.setMarkerShape(QScatterSeries.MarkerShape.MarkerShapeRectangle)
    self.assertAnswer(
        one.markerShape(), QScatterSeries.MarkerShape.MarkerShapeRectangle)
    other.setMarkerShape(QScatterSeries.MarkerShape.MarkerShapePentagon)
    self.assertAnswer(
        other.markerShape(), QScatterSeries.MarkerShape.MarkerShapePentagon)

  def test_set_marker_size(self) -> None:
    """What 'setMarkerSize' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::setMarkerSize(qreal size)
    one.setMarkerSize(1.5)
    self.assertAnswer(one.markerSize(), 1.5)
    other.setMarkerSize(0.25)
    self.assertAnswer(other.markerSize(), 0.25)

  def test_made(self) -> None:
    """What a new QScatterSeries answers."""
    #  QScatterSeries::QScatterSeries(QObject *parent)
    parent = QObject()
    made = QScatterSeries(parent)
    parent2 = QObject()
    made = QScatterSeries(parent2)
    made = QScatterSeries()

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::colorChanged(QColor color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_border_color_changed(self) -> None:
    """What 'borderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::borderColorChanged(QColor color)
    self.assertEmits(
        one.borderColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.borderColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_marker_shape_changed(self) -> None:
    """What 'markerShapeChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::markerShapeChanged(MarkerShape shape)
    self.assertEmits(
        one.markerShapeChanged,
        (QScatterSeries.MarkerShape.MarkerShapeRectangle,),
        (QScatterSeries.MarkerShape.MarkerShapeRectangle,))
    self.assertEmits(
        other.markerShapeChanged,
        (QScatterSeries.MarkerShape.MarkerShapePentagon,),
        (QScatterSeries.MarkerShape.MarkerShapePentagon,))

  def test_marker_size_changed(self) -> None:
    """What 'markerSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::markerSizeChanged(qreal size)
    self.assertEmits(one.markerSizeChanged, (1.5,), (1.5,))
    self.assertEmits(other.markerSizeChanged, (0.25,), (0.25,))

class TestQScatterSeriesOfQt(TestQScatterSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
