"""
TestQLogValueAxis asks each function of QLogValueAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractAxis, QLogValueAxis
from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQLogValueAxis(CharonTest):
  """The functions of QLogValueAxis."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLogValueAxis()
    self.other = QLogValueAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLogValueAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLogValueAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QLogValueAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLogValueAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLogValueAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLogValueAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QLogValueAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.AxisTypeLogValue)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.AxisTypeLogValue)

  def test_min(self) -> None:
    """What 'min' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::min() const
    self.assertAnswer(one.min(), 1.0)
    self.assertAnswer(other.min(), 1.0)

  def test_max(self) -> None:
    """What 'max' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::max() const
    self.assertAnswer(one.max(), 1.0)
    self.assertAnswer(other.max(), 1.0)

  def test_label_format(self) -> None:
    """What 'labelFormat' answers."""
    one, other = self.one, self.other
    #  QString QLogValueAxis::labelFormat() const
    self.assertAnswer(one.labelFormat(), '')
    self.assertAnswer(other.labelFormat(), '')

  def test_base(self) -> None:
    """What 'base' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::base() const
    self.assertAnswer(one.base(), 10.0)
    self.assertAnswer(other.base(), 10.0)

  def test_tick_count(self) -> None:
    """What 'tickCount' answers."""
    one, other = self.one, self.other
    #  int QLogValueAxis::tickCount() const
    self.assertAnswer(one.tickCount(), 0)
    self.assertAnswer(other.tickCount(), 0)

  def test_minor_tick_count(self) -> None:
    """What 'minorTickCount' answers."""
    one, other = self.one, self.other
    #  int QLogValueAxis::minorTickCount() const
    self.assertAnswer(one.minorTickCount(), 0)
    self.assertAnswer(other.minorTickCount(), 0)

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setMin(qreal min)
    one.setMin(1.5)
    self.assertAnswer(one.min(), 1.5)
    self.assertAnswer(one.max(), 1.5)
    other.setMin(0.25)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.tickCount(), 1)

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setMax(qreal max)
    one.setMax(1.5)
    self.assertAnswer(one.max(), 1.5)
    self.assertAnswer(one.tickCount(), 1)
    other.setMax(0.25)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.max(), 0.25)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setRange(qreal min, qreal max)
    one.setRange(1.5, 0.25)
    other.setRange(0.25, 3.0)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.max(), 3.0)
    self.assertAnswer(other.tickCount(), 1)

  def test_set_label_format(self) -> None:
    """What 'setLabelFormat' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setLabelFormat(const QString &format)
    one.setLabelFormat('Hello World')
    self.assertAnswer(one.labelFormat(), 'Hello World')
    other.setLabelFormat('abcdefgh')
    self.assertAnswer(other.labelFormat(), 'abcdefgh')

  def test_set_base(self) -> None:
    """What 'setBase' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setBase(qreal base)
    one.setBase(1.5)
    self.assertAnswer(one.base(), 1.5)
    self.assertAnswer(one.tickCount(), 1)
    other.setBase(0.25)
    self.assertAnswer(other.base(), 0.25)
    self.assertAnswer(other.tickCount(), 1)

  def test_set_minor_tick_count(self) -> None:
    """What 'setMinorTickCount' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setMinorTickCount(int minorTickCount)
    one.setMinorTickCount(2)
    self.assertAnswer(one.minorTickCount(), 2)
    other.setMinorTickCount(3)
    self.assertAnswer(other.minorTickCount(), 3)

  def test_made(self) -> None:
    """What a new QLogValueAxis answers."""
    #  QLogValueAxis::QLogValueAxis(QObject *parent)
    parent = QObject()
    made = QLogValueAxis(parent)
    parent2 = QObject()
    made = QLogValueAxis(parent2)
    made = QLogValueAxis()

  def test_min_changed(self) -> None:
    """What 'minChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::minChanged(qreal min)
    self.assertEmits(one.minChanged, (1.5,), (1.5,))
    self.assertEmits(other.minChanged, (0.25,), (0.25,))

  def test_max_changed(self) -> None:
    """What 'maxChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::maxChanged(qreal max)
    self.assertEmits(one.maxChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxChanged, (0.25,), (0.25,))

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::rangeChanged(qreal min, qreal max)
    self.assertEmits(one.rangeChanged, (1.5, 0.25), (1.5, 0.25))
    self.assertEmits(other.rangeChanged, (0.25, 3.0), (0.25, 3.0))

  def test_label_format_changed(self) -> None:
    """What 'labelFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::labelFormatChanged(const QString &format)
    self.assertEmits(
        one.labelFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_base_changed(self) -> None:
    """What 'baseChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::baseChanged(qreal base)
    self.assertEmits(one.baseChanged, (1.5,), (1.5,))
    self.assertEmits(other.baseChanged, (0.25,), (0.25,))

  def test_tick_count_changed(self) -> None:
    """What 'tickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::tickCountChanged(int tickCount)
    self.assertEmits(one.tickCountChanged, (2,), (2,))
    self.assertEmits(other.tickCountChanged, (3,), (3,))

  def test_minor_tick_count_changed(self) -> None:
    """What 'minorTickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::minorTickCountChanged(int minorTickCount)
    self.assertEmits(one.minorTickCountChanged, (2,), (2,))
    self.assertEmits(other.minorTickCountChanged, (3,), (3,))

class TestQLogValueAxisOfQt(TestQLogValueAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
