"""
TestQValueAxis asks each function of QValueAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractAxis, QValueAxis
from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQValueAxis(CharonTest):
  """The functions of QValueAxis."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QValueAxis()
    self.other = QValueAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QValueAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QValueAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QValueAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QValueAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QValueAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QValueAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QValueAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.AxisTypeValue)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.AxisTypeValue)

  def test_min(self) -> None:
    """What 'min' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::min() const
    self.assertAnswer(one.min(), 0.0)
    self.assertAnswer(other.min(), 0.0)

  def test_max(self) -> None:
    """What 'max' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::max() const
    self.assertAnswer(one.max(), 0.0)
    self.assertAnswer(other.max(), 0.0)

  def test_tick_count(self) -> None:
    """What 'tickCount' answers."""
    one, other = self.one, self.other
    #  int QValueAxis::tickCount() const
    self.assertAnswer(one.tickCount(), 5)
    self.assertAnswer(other.tickCount(), 5)

  def test_minor_tick_count(self) -> None:
    """What 'minorTickCount' answers."""
    one, other = self.one, self.other
    #  int QValueAxis::minorTickCount() const
    self.assertAnswer(one.minorTickCount(), 0)
    self.assertAnswer(other.minorTickCount(), 0)

  def test_tick_anchor(self) -> None:
    """What 'tickAnchor' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::tickAnchor() const
    self.assertAnswer(one.tickAnchor(), 0.0)
    self.assertAnswer(other.tickAnchor(), 0.0)

  def test_tick_interval(self) -> None:
    """What 'tickInterval' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::tickInterval() const
    self.assertAnswer(one.tickInterval(), 0.0)
    self.assertAnswer(other.tickInterval(), 0.0)

  def test_tick_type(self) -> None:
    """What 'tickType' answers."""
    one, other = self.one, self.other
    #  QValueAxis::TickType QValueAxis::tickType() const
    self.assertAnswer(one.tickType(), QValueAxis.TickType.TicksFixed)
    self.assertAnswer(other.tickType(), QValueAxis.TickType.TicksFixed)

  def test_label_format(self) -> None:
    """What 'labelFormat' answers."""
    one, other = self.one, self.other
    #  QString QValueAxis::labelFormat() const
    self.assertAnswer(one.labelFormat(), '')
    self.assertAnswer(other.labelFormat(), '')

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setMin(qreal min)
    one.setMin(1.5)
    self.assertAnswer(one.min(), 1.5)
    self.assertAnswer(one.max(), 1.5)
    other.setMin(0.25)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.max(), 0.25)

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setMax(qreal max)
    one.setMax(1.5)
    self.assertAnswer(one.max(), 1.5)
    other.setMax(0.25)
    self.assertAnswer(other.max(), 0.25)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setRange(qreal min, qreal max)
    one.setRange(1.5, 0.25)
    other.setRange(0.25, 3.0)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.max(), 3.0)

  def test_set_tick_count(self) -> None:
    """What 'setTickCount' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setTickCount(int count)
    one.setTickCount(2)
    self.assertAnswer(one.tickCount(), 2)
    other.setTickCount(3)
    self.assertAnswer(other.tickCount(), 3)

  def test_set_minor_tick_count(self) -> None:
    """What 'setMinorTickCount' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setMinorTickCount(int count)
    one.setMinorTickCount(2)
    self.assertAnswer(one.minorTickCount(), 2)
    other.setMinorTickCount(3)
    self.assertAnswer(other.minorTickCount(), 3)

  def test_set_tick_anchor(self) -> None:
    """What 'setTickAnchor' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setTickAnchor(qreal anchor)
    one.setTickAnchor(1.5)
    self.assertAnswer(one.tickAnchor(), 1.5)
    other.setTickAnchor(0.25)
    self.assertAnswer(other.tickAnchor(), 0.25)

  def test_set_tick_interval(self) -> None:
    """What 'setTickInterval' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setTickInterval(qreal insterval)
    one.setTickInterval(1.5)
    self.assertAnswer(one.tickInterval(), 1.5)
    other.setTickInterval(0.25)
    self.assertAnswer(other.tickInterval(), 0.25)

  def test_set_tick_type(self) -> None:
    """What 'setTickType' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setTickType(QValueAxis::TickType type)
    one.setTickType(QValueAxis.TickType.TicksFixed)
    other.setTickType(QValueAxis.TickType.TicksFixed)

  def test_set_label_format(self) -> None:
    """What 'setLabelFormat' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setLabelFormat(const QString &format)
    one.setLabelFormat('Hello World')
    self.assertAnswer(one.labelFormat(), 'Hello World')
    other.setLabelFormat('abcdefgh')
    self.assertAnswer(other.labelFormat(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QValueAxis answers."""
    #  QValueAxis::QValueAxis(QObject *parent)
    parent = QObject()
    made = QValueAxis(parent)
    parent2 = QObject()
    made = QValueAxis(parent2)
    made = QValueAxis()

  def test_apply_nice_numbers(self) -> None:
    """What 'applyNiceNumbers' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::applyNiceNumbers()
    one.applyNiceNumbers()
    other.applyNiceNumbers()

  def test_min_changed(self) -> None:
    """What 'minChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::minChanged(qreal min)
    self.assertEmits(one.minChanged, (1.5,), (1.5,))
    self.assertEmits(other.minChanged, (0.25,), (0.25,))

  def test_max_changed(self) -> None:
    """What 'maxChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::maxChanged(qreal max)
    self.assertEmits(one.maxChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxChanged, (0.25,), (0.25,))

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::rangeChanged(qreal min, qreal max)
    self.assertEmits(one.rangeChanged, (1.5, 0.25), (1.5, 0.25))
    self.assertEmits(other.rangeChanged, (0.25, 3.0), (0.25, 3.0))

  def test_tick_count_changed(self) -> None:
    """What 'tickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::tickCountChanged(int tickCount)
    self.assertEmits(one.tickCountChanged, (2,), (2,))
    self.assertEmits(other.tickCountChanged, (3,), (3,))

  def test_minor_tick_count_changed(self) -> None:
    """What 'minorTickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::minorTickCountChanged(int tickCount)
    self.assertEmits(one.minorTickCountChanged, (2,), (2,))
    self.assertEmits(other.minorTickCountChanged, (3,), (3,))

  def test_label_format_changed(self) -> None:
    """What 'labelFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::labelFormatChanged(const QString &format)
    self.assertEmits(
        one.labelFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_tick_interval_changed(self) -> None:
    """What 'tickIntervalChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::tickIntervalChanged(qreal interval)
    self.assertEmits(one.tickIntervalChanged, (1.5,), (1.5,))
    self.assertEmits(other.tickIntervalChanged, (0.25,), (0.25,))

  def test_tick_anchor_changed(self) -> None:
    """What 'tickAnchorChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::tickAnchorChanged(qreal anchor)
    self.assertEmits(one.tickAnchorChanged, (1.5,), (1.5,))
    self.assertEmits(other.tickAnchorChanged, (0.25,), (0.25,))

  def test_tick_type_changed(self) -> None:
    """What 'tickTypeChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::tickTypeChanged(QValueAxis::TickType type)
    self.assertEmits(
        one.tickTypeChanged,
        (QValueAxis.TickType.TicksFixed,),
        (QValueAxis.TickType.TicksFixed,))
    self.assertEmits(
        other.tickTypeChanged,
        (QValueAxis.TickType.TicksFixed,),
        (QValueAxis.TickType.TicksFixed,))

class TestQValueAxisOfQt(TestQValueAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
