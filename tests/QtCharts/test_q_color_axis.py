"""
TestQColorAxis asks each function of QColorAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractAxis, QColorAxis
from cutienator.QtCore import QObject, QPointF
from cutienator.QtGui import QColor, QLinearGradient
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQColorAxis(CharonTest):
  """The functions of QColorAxis."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColorAxis()
    self.other = QColorAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QColorAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QColorAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QColorAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QColorAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QColorAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QColorAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QColorAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.AxisTypeColor)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.AxisTypeColor)

  def test_min(self) -> None:
    """What 'min' answers."""
    one, other = self.one, self.other
    #  qreal QColorAxis::min() const
    self.assertAnswer(one.min(), 0.0)
    self.assertAnswer(other.min(), 0.0)

  def test_max(self) -> None:
    """What 'max' answers."""
    one, other = self.one, self.other
    #  qreal QColorAxis::max() const
    self.assertAnswer(one.max(), 1.0)
    self.assertAnswer(other.max(), 1.0)

  def test_tick_count(self) -> None:
    """What 'tickCount' answers."""
    one, other = self.one, self.other
    #  int QColorAxis::tickCount() const
    self.assertAnswer(one.tickCount(), 5)
    self.assertAnswer(other.tickCount(), 5)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qreal QColorAxis::size() const
    self.assertAnswer(one.size(), 15.0)
    self.assertAnswer(other.size(), 15.0)

  def test_gradient(self) -> None:
    """What 'gradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient QColorAxis::gradient() const
    given = one.gradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.finalStop(), QPointF(0.0, 100.0))
    self.assertAnswer(
        given.stops(),
        [(0.0, QColor(255, 255, 255, 255)), (1.0, QColor(0, 0, 0, 255))])
    given = other.gradient()
    self.assertIs(type(given), QLinearGradient)
    self.assertAnswer(given.finalStop(), QPointF(0.0, 100.0))
    self.assertAnswer(
        given.stops(),
        [(0.0, QColor(255, 255, 255, 255)), (1.0, QColor(0, 0, 0, 255))])

  def test_auto_range(self) -> None:
    """What 'autoRange' answers."""
    one, other = self.one, self.other
    #  bool QColorAxis::autoRange() const
    self.assertAnswer(one.autoRange(), True)
    self.assertAnswer(other.autoRange(), True)

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::setMin(qreal min)
    one.setMin(1.5)
    self.assertAnswer(one.min(), 1.5)
    self.assertAnswer(one.max(), 1.5)
    other.setMin(0.25)
    self.assertAnswer(other.min(), 0.25)

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::setMax(qreal max)
    one.setMax(1.5)
    self.assertAnswer(one.max(), 1.5)
    other.setMax(0.25)
    self.assertAnswer(other.max(), 0.25)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::setRange(qreal min, qreal max)
    one.setRange(1.5, 0.25)
    other.setRange(0.25, 3.0)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.max(), 3.0)

  def test_set_tick_count(self) -> None:
    """What 'setTickCount' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::setTickCount(int count)
    one.setTickCount(2)
    self.assertAnswer(one.tickCount(), 2)
    other.setTickCount(3)
    self.assertAnswer(other.tickCount(), 3)

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::setSize(const qreal size)
    one.setSize(1.5)
    self.assertAnswer(one.size(), 1.5)
    other.setSize(0.25)
    self.assertAnswer(other.size(), 0.25)

  def test_set_gradient(self) -> None:
    """What 'setGradient' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::setGradient(const QLinearGradient &gradient)
    one.setGradient(QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setGradient(QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_auto_range(self) -> None:
    """What 'setAutoRange' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::setAutoRange(bool autoRange)
    one.setAutoRange(True)
    other.setAutoRange(False)
    self.assertAnswer(other.autoRange(), False)

  def test_made(self) -> None:
    """What a new QColorAxis answers."""
    #  QColorAxis::QColorAxis(QObject *parent)
    parent = QObject()
    made = QColorAxis(parent)
    parent2 = QObject()
    made = QColorAxis(parent2)
    made = QColorAxis()

  def test_min_changed(self) -> None:
    """What 'minChanged' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::minChanged(qreal min)
    self.assertEmits(one.minChanged, (1.5,), (1.5,))
    self.assertEmits(other.minChanged, (0.25,), (0.25,))

  def test_max_changed(self) -> None:
    """What 'maxChanged' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::maxChanged(qreal max)
    self.assertEmits(one.maxChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxChanged, (0.25,), (0.25,))

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::rangeChanged(qreal min, qreal max)
    self.assertEmits(one.rangeChanged, (1.5, 0.25), (1.5, 0.25))
    self.assertEmits(other.rangeChanged, (0.25, 3.0), (0.25, 3.0))

  def test_tick_count_changed(self) -> None:
    """What 'tickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::tickCountChanged(int tickCount)
    self.assertEmits(one.tickCountChanged, (2,), (2,))
    self.assertEmits(other.tickCountChanged, (3,), (3,))

  def test_size_changed(self) -> None:
    """What 'sizeChanged' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::sizeChanged(const qreal size)
    self.assertEmits(one.sizeChanged, (1.5,), (1.5,))
    self.assertEmits(other.sizeChanged, (0.25,), (0.25,))

  def test_auto_range_changed(self) -> None:
    """What 'autoRangeChanged' answers."""
    one, other = self.one, self.other
    #  void QColorAxis::autoRangeChanged(bool autoRange)
    self.assertEmits(one.autoRangeChanged, (True,), (True,))
    self.assertEmits(other.autoRangeChanged, (False,), (False,))

class TestQColorAxisOfQt(TestQColorAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
