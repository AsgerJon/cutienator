"""
TestQValueAxis asks each function of QValueAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGraphs import QAbstractAxis, QValueAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQValueAxis(CharonTest):
  """The functions of QValueAxis."""

  __needed_application__ = QGuiApplication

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
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.Value)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.Value)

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
    self.assertAnswer(one.max(), 10.0)
    self.assertAnswer(other.max(), 10.0)

  def test_sub_tick_count(self) -> None:
    """What 'subTickCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QValueAxis::subTickCount() const
    self.assertAnswer(one.subTickCount(), 0)
    self.assertAnswer(other.subTickCount(), 0)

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

  def test_label_format(self) -> None:
    """What 'labelFormat' answers."""
    one, other = self.one, self.other
    #  QString QValueAxis::labelFormat() const
    self.assertAnswer(one.labelFormat(), '')
    self.assertAnswer(other.labelFormat(), '')

  def test_label_post_format(self) -> None:
    """What 'labelPostFormat' answers."""
    one, other = self.one, self.other
    #  QString QValueAxis::labelPostFormat() const
    self.assertAnswer(one.labelPostFormat(), '%1')
    self.assertAnswer(other.labelPostFormat(), '%1')

  def test_label_decimals(self) -> None:
    """What 'labelDecimals' answers."""
    one, other = self.one, self.other
    #  int QValueAxis::labelDecimals() const
    self.assertAnswer(one.labelDecimals(), -1)
    self.assertAnswer(other.labelDecimals(), -1)

  def test_zoom(self) -> None:
    """What 'zoom' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::zoom() const
    self.assertAnswer(one.zoom(), 1.0)
    self.assertAnswer(other.zoom(), 1.0)

  def test_pan(self) -> None:
    """What 'pan' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::pan() const
    self.assertAnswer(one.pan(), 0.0)
    self.assertAnswer(other.pan(), 0.0)

  def test_visual_min(self) -> None:
    """What 'visualMin' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::visualMin() const
    self.assertAnswer(one.visualMin(), 0.0)
    self.assertAnswer(other.visualMin(), 0.0)

  def test_visual_max(self) -> None:
    """What 'visualMax' answers."""
    one, other = self.one, self.other
    #  qreal QValueAxis::visualMax() const
    self.assertAnswer(one.visualMax(), 10.0)
    self.assertAnswer(other.visualMax(), 10.0)

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setMin(qreal min)
    one.setMin(1.5)
    self.assertAnswer(one.min(), 1.5)
    self.assertAnswer(one.visualMin(), 1.5)
    other.setMin(0.25)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.visualMin(), 0.25)

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setMax(qreal max)
    one.setMax(1.5)
    self.assertAnswer(one.max(), 1.5)
    self.assertAnswer(one.visualMax(), 1.5)
    other.setMax(0.25)
    self.assertAnswer(other.max(), 0.25)
    self.assertAnswer(other.visualMax(), 0.25)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setRange(qreal min, qreal max)
    one.setRange(1.5, 0.25)
    other.setRange(0.25, 3.0)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.max(), 3.0)
    self.assertAnswer(other.visualMin(), 0.25)
    self.assertAnswer(other.visualMax(), 3.0)

  def test_set_sub_tick_count(self) -> None:
    """What 'setSubTickCount' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setSubTickCount(qsizetype count)
    one.setSubTickCount(2)
    self.assertAnswer(one.subTickCount(), 2)
    other.setSubTickCount(3)
    self.assertAnswer(other.subTickCount(), 3)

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
    #  void QValueAxis::setTickInterval(qreal interval)
    one.setTickInterval(1.5)
    self.assertAnswer(one.tickInterval(), 1.5)
    other.setTickInterval(0.25)
    self.assertAnswer(other.tickInterval(), 0.25)

  def test_set_label_format(self) -> None:
    """What 'setLabelFormat' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setLabelFormat(const QString &format)
    one.setLabelFormat('Hello World')
    self.assertAnswer(one.labelFormat(), 'Hello World')
    other.setLabelFormat('abcdefgh')
    self.assertAnswer(other.labelFormat(), 'abcdefgh')

  def test_set_label_post_format(self) -> None:
    """What 'setLabelPostFormat' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setLabelPostFormat(const QString &format)
    one.setLabelPostFormat('Hello World')
    self.assertAnswer(one.labelPostFormat(), 'Hello World')
    other.setLabelPostFormat('abcdefgh')
    self.assertAnswer(other.labelPostFormat(), 'abcdefgh')

  def test_set_label_decimals(self) -> None:
    """What 'setLabelDecimals' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setLabelDecimals(int decimals)
    one.setLabelDecimals(2)
    self.assertAnswer(one.labelDecimals(), 2)
    other.setLabelDecimals(3)
    self.assertAnswer(other.labelDecimals(), 3)

  def test_set_zoom(self) -> None:
    """What 'setZoom' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setZoom(qreal zoom)
    one.setZoom(1.5)
    self.assertAnswer(one.zoom(), 1.5)
    self.assertAnswer(one.visualMin(), 1.6666666666666665)
    self.assertAnswer(one.visualMax(), 8.333333333333334)
    other.setZoom(0.25)
    self.assertAnswer(other.zoom(), 0.25)
    self.assertAnswer(other.visualMin(), -15.0)
    self.assertAnswer(other.visualMax(), 25.0)

  def test_set_pan(self) -> None:
    """What 'setPan' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::setPan(qreal pan)
    one.setPan(1.5)
    self.assertAnswer(one.pan(), 1.5)
    self.assertAnswer(one.visualMin(), 1.5)
    self.assertAnswer(one.visualMax(), 11.5)
    other.setPan(0.25)
    self.assertAnswer(other.pan(), 0.25)
    self.assertAnswer(other.visualMin(), 0.25)
    self.assertAnswer(other.visualMax(), 10.25)

  def test_made(self) -> None:
    """What a new QValueAxis answers."""
    #  QValueAxis::QValueAxis(QObject *parent)
    parent = QObject()
    made = QValueAxis(parent)
    parent2 = QObject()
    made = QValueAxis(parent2)
    made = QValueAxis()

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

  def test_sub_tick_count_changed(self) -> None:
    """What 'subTickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::subTickCountChanged(qsizetype subTickCount)
    self.assertEmits(one.subTickCountChanged, (2,), (2,))
    self.assertEmits(other.subTickCountChanged, (3,), (3,))

  def test_label_format_changed(self) -> None:
    """What 'labelFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::labelFormatChanged(const QString &format)
    self.assertEmits(
        one.labelFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_label_post_format_changed(self) -> None:
    """What 'labelPostFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::labelPostFormatChanged(const QString &format)
    self.assertEmits(
        one.labelPostFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.labelPostFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_label_decimals_changed(self) -> None:
    """What 'labelDecimalsChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::labelDecimalsChanged(int decimals)
    self.assertEmits(one.labelDecimalsChanged, (2,), (2,))
    self.assertEmits(other.labelDecimalsChanged, (3,), (3,))

  def test_tick_anchor_changed(self) -> None:
    """What 'tickAnchorChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::tickAnchorChanged(qreal tickAnchor)
    self.assertEmits(one.tickAnchorChanged, (1.5,), (1.5,))
    self.assertEmits(other.tickAnchorChanged, (0.25,), (0.25,))

  def test_tick_interval_changed(self) -> None:
    """What 'tickIntervalChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::tickIntervalChanged(qreal tickInterval)
    self.assertEmits(one.tickIntervalChanged, (1.5,), (1.5,))
    self.assertEmits(other.tickIntervalChanged, (0.25,), (0.25,))

  def test_zoom_changed(self) -> None:
    """What 'zoomChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::zoomChanged(qreal zoom)
    self.assertEmits(one.zoomChanged, (1.5,), (1.5,))
    self.assertEmits(other.zoomChanged, (0.25,), (0.25,))

  def test_pan_changed(self) -> None:
    """What 'panChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::panChanged(qreal pan)
    self.assertEmits(one.panChanged, (1.5,), (1.5,))
    self.assertEmits(other.panChanged, (0.25,), (0.25,))

  def test_visual_min_changed(self) -> None:
    """What 'visualMinChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::visualMinChanged(qreal newVisualMin)
    self.assertEmits(one.visualMinChanged, (1.5,), (1.5,))
    self.assertEmits(other.visualMinChanged, (0.25,), (0.25,))

  def test_visual_max_changed(self) -> None:
    """What 'visualMaxChanged' answers."""
    one, other = self.one, self.other
    #  void QValueAxis::visualMaxChanged(qreal newVisualMax)
    self.assertEmits(one.visualMaxChanged, (1.5,), (1.5,))
    self.assertEmits(other.visualMaxChanged, (0.25,), (0.25,))

class TestQValueAxisOfQt(TestQValueAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
