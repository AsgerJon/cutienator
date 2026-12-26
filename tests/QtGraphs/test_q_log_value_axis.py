"""
TestQLogValueAxis asks each function of QLogValueAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtGraphs import QAbstractAxis, QLogValueAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLogValueAxis(CharonTest):
  """The functions of QLogValueAxis."""

  __needed_application__ = QGuiApplication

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
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.LogValue)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.LogValue)

  def test_min(self) -> None:
    """What 'min' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::min() const
    self.assertAnswer(one.min(), 0.0)
    self.assertAnswer(other.min(), 0.0)

  def test_max(self) -> None:
    """What 'max' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::max() const
    self.assertAnswer(one.max(), 10.0)
    self.assertAnswer(other.max(), 10.0)

  def test_base(self) -> None:
    """What 'base' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::base() const
    self.assertAnswer(one.base(), 10.0)
    self.assertAnswer(other.base(), 10.0)

  def test_sub_tick_count(self) -> None:
    """What 'subTickCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QLogValueAxis::subTickCount() const
    self.assertAnswer(one.subTickCount(), -1)
    self.assertAnswer(other.subTickCount(), -1)

  def test_tick_count(self) -> None:
    """What 'tickCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QLogValueAxis::tickCount() const
    self.assertAnswer(one.tickCount(), -1)
    self.assertAnswer(other.tickCount(), -1)

  def test_label_format(self) -> None:
    """What 'labelFormat' answers."""
    one, other = self.one, self.other
    #  QString QLogValueAxis::labelFormat() const
    self.assertAnswer(one.labelFormat(), '')
    self.assertAnswer(other.labelFormat(), '')

  def test_label_post_format(self) -> None:
    """What 'labelPostFormat' answers."""
    one, other = self.one, self.other
    #  QString QLogValueAxis::labelPostFormat() const
    self.assertAnswer(one.labelPostFormat(), '%1')
    self.assertAnswer(other.labelPostFormat(), '%1')

  def test_label_precision(self) -> None:
    """What 'labelPrecision' answers."""
    one, other = self.one, self.other
    #  int QLogValueAxis::labelPrecision() const
    self.assertAnswer(one.labelPrecision(), 6)
    self.assertAnswer(other.labelPrecision(), 6)

  def test_zoom(self) -> None:
    """What 'zoom' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::zoom() const
    self.assertAnswer(one.zoom(), 1.0)
    self.assertAnswer(other.zoom(), 1.0)

  def test_pan(self) -> None:
    """What 'pan' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::pan() const
    self.assertAnswer(one.pan(), 0.0)
    self.assertAnswer(other.pan(), 0.0)

  def test_visual_min(self) -> None:
    """What 'visualMin' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::visualMin() const
    self.assertAnswer(one.visualMin(), 0.0)
    self.assertAnswer(other.visualMin(), 0.0)

  def test_visual_max(self) -> None:
    """What 'visualMax' answers."""
    one, other = self.one, self.other
    #  qreal QLogValueAxis::visualMax() const
    self.assertAnswer(one.visualMax(), 10.0)
    self.assertAnswer(other.visualMax(), 10.0)

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setMin(qreal min)
    one.setMin(1.5)
    self.assertAnswer(one.min(), 1.5)
    self.assertAnswer(one.tickCount(), 1)
    self.assertAnswer(one.visualMin(), 1.5000000000000002)
    other.setMin(0.25)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.tickCount(), 2)
    self.assertAnswer(other.visualMin(), 0.25000000000000006)

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setMax(qreal max)
    one.setMax(1.5)
    self.assertAnswer(one.max(), 1.5)
    other.setMax(0.25)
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
    self.assertAnswer(other.visualMin(), 0.25000000000000006)
    self.assertAnswer(other.visualMax(), 2.9999999999999996)

  def test_set_base(self) -> None:
    """What 'setBase' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setBase(qreal base)
    one.setBase(1.5)
    self.assertAnswer(one.base(), 1.5)
    other.setBase(0.25)
    self.assertAnswer(other.base(), 0.25)

  def test_set_sub_tick_count(self) -> None:
    """What 'setSubTickCount' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setSubTickCount(qsizetype count)
    one.setSubTickCount(2)
    self.assertAnswer(one.subTickCount(), 2)
    other.setSubTickCount(3)
    self.assertAnswer(other.subTickCount(), 3)

  def test_set_label_format(self) -> None:
    """What 'setLabelFormat' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setLabelFormat(const QString &format)
    one.setLabelFormat('Hello World')
    self.assertAnswer(one.labelFormat(), 'Hello World')
    other.setLabelFormat('abcdefgh')
    self.assertAnswer(other.labelFormat(), 'abcdefgh')

  def test_set_label_post_format(self) -> None:
    """What 'setLabelPostFormat' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setLabelPostFormat(const QString &format)
    one.setLabelPostFormat('Hello World')
    self.assertAnswer(one.labelPostFormat(), 'Hello World')
    other.setLabelPostFormat('abcdefgh')
    self.assertAnswer(other.labelPostFormat(), 'abcdefgh')

  def test_set_label_precision(self) -> None:
    """What 'setLabelPrecision' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setLabelPrecision(int decimals)
    one.setLabelPrecision(2)
    self.assertAnswer(one.labelPrecision(), 2)
    other.setLabelPrecision(3)
    self.assertAnswer(other.labelPrecision(), 3)

  def test_set_zoom(self) -> None:
    """What 'setZoom' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setZoom(qreal zoom)
    one.setZoom(1.5)
    self.assertAnswer(one.tickCount(), 1)
    self.assertAnswer(one.zoom(), 1.5)
    self.assertAnswer(one.visualMin(), float('nan'))
    self.assertAnswer(one.visualMax(), float('nan'))
    other.setZoom(0.25)
    self.assertAnswer(other.tickCount(), 1)
    self.assertAnswer(other.zoom(), 0.25)
    self.assertAnswer(other.visualMin(), float('nan'))
    self.assertAnswer(other.visualMax(), float('nan'))

  def test_set_pan(self) -> None:
    """What 'setPan' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::setPan(qreal pan)
    one.setPan(1.5)
    self.assertAnswer(one.tickCount(), 1)
    self.assertAnswer(one.pan(), 1.5)
    self.assertAnswer(one.visualMin(), float('nan'))
    self.assertAnswer(one.visualMax(), float('nan'))
    other.setPan(0.25)
    self.assertAnswer(other.tickCount(), 1)
    self.assertAnswer(other.pan(), 0.25)
    self.assertAnswer(other.visualMin(), float('nan'))
    self.assertAnswer(other.visualMax(), float('nan'))

  def test_made(self) -> None:
    """What a new QLogValueAxis answers."""
    #  QLogValueAxis::QLogValueAxis(QObject *parent)
    parent = QObject()
    made = QLogValueAxis(parent)
    parent2 = QObject()
    made = QLogValueAxis(parent2)
    made = QLogValueAxis()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QLogValueAxis::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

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

  def test_base_changed(self) -> None:
    """What 'baseChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::baseChanged(qreal base)
    self.assertEmits(one.baseChanged, (1.5,), (1.5,))
    self.assertEmits(other.baseChanged, (0.25,), (0.25,))

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::rangeChanged(qreal min, qreal max)
    self.assertEmits(one.rangeChanged, (1.5, 0.25), (1.5, 0.25))
    self.assertEmits(other.rangeChanged, (0.25, 3.0), (0.25, 3.0))

  def test_sub_tick_count_changed(self) -> None:
    """What 'subTickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::subTickCountChanged(qsizetype subTickCount)
    self.assertEmits(one.subTickCountChanged, (2,), (2,))
    self.assertEmits(other.subTickCountChanged, (3,), (3,))

  def test_label_format_changed(self) -> None:
    """What 'labelFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::labelFormatChanged(const QString &format)
    self.assertEmits(
        one.labelFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_label_post_format_changed(self) -> None:
    """What 'labelPostFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::labelPostFormatChanged(const QString &format)
    self.assertEmits(
        one.labelPostFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.labelPostFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_label_precision_changed(self) -> None:
    """What 'labelPrecisionChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::labelPrecisionChanged(int precision)
    self.assertEmits(one.labelPrecisionChanged, (2,), (2,))
    self.assertEmits(other.labelPrecisionChanged, (3,), (3,))

  def test_tick_count_changed(self) -> None:
    """What 'tickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::tickCountChanged(qsizetype tickCount)
    self.assertEmits(one.tickCountChanged, (2,), (2,))
    self.assertEmits(other.tickCountChanged, (3,), (3,))

  def test_zoom_changed(self) -> None:
    """What 'zoomChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::zoomChanged(qreal zoom)
    self.assertEmits(one.zoomChanged, (1.5,), (1.5,))
    self.assertEmits(other.zoomChanged, (0.25,), (0.25,))

  def test_pan_changed(self) -> None:
    """What 'panChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::panChanged(qreal pan)
    self.assertEmits(one.panChanged, (1.5,), (1.5,))
    self.assertEmits(other.panChanged, (0.25,), (0.25,))

  def test_visual_min_changed(self) -> None:
    """What 'visualMinChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::visualMinChanged(qreal visualMin)
    self.assertEmits(one.visualMinChanged, (1.5,), (1.5,))
    self.assertEmits(other.visualMinChanged, (0.25,), (0.25,))

  def test_visual_max_changed(self) -> None:
    """What 'visualMaxChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValueAxis::visualMaxChanged(qreal visualMax)
    self.assertEmits(one.visualMaxChanged, (1.5,), (1.5,))
    self.assertEmits(other.visualMaxChanged, (0.25,), (0.25,))

class TestQLogValueAxisOfQt(TestQLogValueAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
