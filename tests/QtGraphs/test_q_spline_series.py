"""
TestQSplineSeries asks each function of QSplineSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QPointF, Qt
from cutienator.QtGraphs import QAbstractSeries, QSplineSeries
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSplineSeries(CharonTest):
  """The functions of QSplineSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSplineSeries()
    self.other = QSplineSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSplineSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSplineSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSplineSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSplineSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSplineSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSplineSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QSplineSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Spline)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Spline)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  qreal QSplineSeries::width() const
    self.assertAnswer(one.width(), 1.0)
    self.assertAnswer(other.width(), 1.0)

  def test_cap_style(self) -> None:
    """What 'capStyle' answers."""
    one, other = self.one, self.other
    #  Qt::PenCapStyle QSplineSeries::capStyle() const
    self.assertAnswer(one.capStyle(), Qt.PenCapStyle.SquareCap)
    self.assertAnswer(other.capStyle(), Qt.PenCapStyle.SquareCap)

  def test_is_optimized(self) -> None:
    """What 'isOptimized' answers."""
    one, other = self.one, self.other
    #  bool QSplineSeries::isOptimized() const
    self.assertAnswer(one.isOptimized(), False)
    self.assertAnswer(other.isOptimized(), False)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QSplineSeries::setWidth(qreal newWidth)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)

  def test_set_cap_style(self) -> None:
    """What 'setCapStyle' answers."""
    one, other = self.one, self.other
    #  void QSplineSeries::setCapStyle(Qt::PenCapStyle newCapStyle)
    one.setCapStyle(Qt.PenCapStyle.SquareCap)
    other.setCapStyle(Qt.PenCapStyle.MPenCapStyle)
    self.assertAnswer(other.capStyle(), Qt.PenCapStyle.MPenCapStyle)

  def test_set_optimized(self) -> None:
    """What 'setOptimized' answers."""
    one, other = self.one, self.other
    #  void QSplineSeries::setOptimized(bool optimized)
    one.setOptimized(True)
    self.assertAnswer(one.isOptimized(), True)
    other.setOptimized(False)

  def test_made(self) -> None:
    """What a new QSplineSeries answers."""
    #  QSplineSeries::QSplineSeries(QObject *parent)
    parent = QObject()
    made = QSplineSeries(parent)
    parent2 = QObject()
    made = QSplineSeries(parent2)
    made = QSplineSeries()

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void QSplineSeries::widthChanged()
    self.assertEmits(one.widthChanged, (), ())
    self.assertEmits(other.widthChanged, (), ())

  def test_cap_style_changed(self) -> None:
    """What 'capStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QSplineSeries::capStyleChanged()
    self.assertEmits(one.capStyleChanged, (), ())
    self.assertEmits(other.capStyleChanged, (), ())

  def test_optimized_changed(self) -> None:
    """What 'optimizedChanged' answers."""
    one, other = self.one, self.other
    #  void QSplineSeries::optimizedChanged(bool newOptimized)
    self.assertEmits(one.optimizedChanged, (True,), (True,))
    self.assertEmits(other.optimizedChanged, (False,), (False,))

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QSplineSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

  def test_get_control_points(self) -> None:
    """What 'getControlPoints' answers."""
    one, other = self.one, self.other
    #  QList<QPointF> &QSplineSeries::getControlPoints()
    self.assertAnswer(one.getControlPoints(), QList[QPointF]([]))
    self.assertAnswer(other.getControlPoints(), QList[QPointF]([]))

class TestQSplineSeriesOfQt(TestQSplineSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
