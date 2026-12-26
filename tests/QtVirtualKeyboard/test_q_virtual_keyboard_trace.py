"""
TestQVirtualKeyboardTrace asks each function of QVirtualKeyboardTrace what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QPointF, QStringList
from cutienator.QtCore import QTimerEvent, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtVirtualKeyboard import QVirtualKeyboardTrace

from tests.charon_test import CharonTest


class TestQVirtualKeyboardTrace(CharonTest):
  """The functions of QVirtualKeyboardTrace."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVirtualKeyboardTrace()
    self.other = QVirtualKeyboardTrace()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVirtualKeyboardTrace::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVirtualKeyboardTrace.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVirtualKeyboardTrace.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVirtualKeyboardTrace.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVirtualKeyboardTrace.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVirtualKeyboardTrace::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_trace_id(self) -> None:
    """What 'traceId' answers."""
    one, other = self.one, self.other
    #  int QVirtualKeyboardTrace::traceId() const
    self.assertAnswer(one.traceId(), 0)
    self.assertAnswer(other.traceId(), 0)

  def test_channels(self) -> None:
    """What 'channels' answers."""
    one, other = self.one, self.other
    #  QStringList QVirtualKeyboardTrace::channels() const
    self.assertAnswer(one.channels(), QStringList([]))
    self.assertAnswer(other.channels(), QStringList([]))

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QVirtualKeyboardTrace::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_points(self) -> None:
    """What 'points' answers."""
    one, other = self.one, self.other
    #  QVariantList QVirtualKeyboardTrace::points(int pos, int count) const
    self.assertAnswer(one.points(2, 3), QList[QVariant]([]))
    self.assertAnswer(other.points(3, 5), QList[QVariant]([]))
    self.assertAnswer(one.points(), QList[QVariant]([]))
    self.assertAnswer(one.points(2), QList[QVariant]([]))

  def test_channel_data(self) -> None:
    """What 'channelData' answers."""
    one, other = self.one, self.other
    #  QVariantList QVirtualKeyboardTrace::channelData(const QString
    #      &channel, int pos, int count) const
    self.assertAnswer(
        one.channelData('Hello World', 2, 3), QList[QVariant]([]))
    self.assertAnswer(
        other.channelData('abcdefgh', 3, 5), QList[QVariant]([]))
    self.assertAnswer(one.channelData('Hello World'), QList[QVariant]([]))
    self.assertAnswer(one.channelData('Hello World', 2), QList[QVariant]([]))

  def test_is_final(self) -> None:
    """What 'isFinal' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardTrace::isFinal() const
    self.assertAnswer(one.isFinal(), False)
    self.assertAnswer(other.isFinal(), False)

  def test_is_canceled(self) -> None:
    """What 'isCanceled' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardTrace::isCanceled() const
    self.assertAnswer(one.isCanceled(), False)
    self.assertAnswer(other.isCanceled(), False)

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QVirtualKeyboardTrace::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_set_trace_id(self) -> None:
    """What 'setTraceId' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::setTraceId(int id)
    one.setTraceId(2)
    self.assertAnswer(one.traceId(), 2)
    other.setTraceId(3)
    self.assertAnswer(other.traceId(), 3)

  def test_set_channels(self) -> None:
    """What 'setChannels' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::setChannels(const QStringList &channels)
    one.setChannels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.channels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setChannels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.channels(),
        QStringList(['a', 'bb', 'ccc', 'd', 'e', 'gh', 'x', 'yz']))

  def test_set_channel_data(self) -> None:
    """What 'setChannelData' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::setChannelData(const QString &channel, int
    #      index, const QVariant &data)
    one.setChannelData('Hello World', 2, QVariant(5))
    other.setChannelData('abcdefgh', 3, QVariant('12'))

  def test_set_final(self) -> None:
    """What 'setFinal' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::setFinal(bool final)
    one.setFinal(True)
    self.assertAnswer(one.isFinal(), True)
    other.setFinal(False)

  def test_set_canceled(self) -> None:
    """What 'setCanceled' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::setCanceled(bool canceled)
    one.setCanceled(True)
    self.assertAnswer(one.isCanceled(), True)
    other.setCanceled(False)

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::setOpacity(qreal opacity)
    one.setOpacity(1.5)
    self.assertAnswer(one.opacity(), 1.5)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)

  def test_made(self) -> None:
    """What a new QVirtualKeyboardTrace answers."""
    #  QVirtualKeyboardTrace::QVirtualKeyboardTrace(QObject *parent)
    parent = QObject()
    made = QVirtualKeyboardTrace(parent)
    parent2 = QObject()
    made = QVirtualKeyboardTrace(parent2)
    made = QVirtualKeyboardTrace()

  def test_add_point(self) -> None:
    """What 'addPoint' answers."""
    one, other = self.one, self.other
    #  int QVirtualKeyboardTrace::addPoint(const QPointF &point)
    self.assertAnswer(one.addPoint(QPointF(1.5, -2.0)), 0)
    self.assertAnswer(one.length(), 1)
    self.assertAnswer(other.addPoint(QPointF(-0.75, 3.25)), 0)
    self.assertAnswer(other.length(), 1)

  def test_start_hide_timer(self) -> None:
    """What 'startHideTimer' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::startHideTimer(int delayMs)
    one.startHideTimer(2)
    other.startHideTimer(3)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    self.assertAnswer(one.opacity(), 0.0)
    event = QTimerEvent(5)
    other.timerEvent(event)
    self.assertAnswer(other.opacity(), 0.0)

  def test_trace_id_changed(self) -> None:
    """What 'traceIdChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::traceIdChanged(int traceId)
    self.assertEmits(one.traceIdChanged, (2,), (2,))
    self.assertEmits(other.traceIdChanged, (3,), (3,))

  def test_channels_changed(self) -> None:
    """What 'channelsChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::channelsChanged()
    self.assertEmits(one.channelsChanged, (), ())
    self.assertEmits(other.channelsChanged, (), ())

  def test_length_changed(self) -> None:
    """What 'lengthChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::lengthChanged(int length)
    self.assertEmits(one.lengthChanged, (2,), (2,))
    self.assertEmits(other.lengthChanged, (3,), (3,))

  def test_final_changed(self) -> None:
    """What 'finalChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::finalChanged(bool isFinal)
    self.assertEmits(one.finalChanged, (True,), (True,))
    self.assertEmits(other.finalChanged, (False,), (False,))

  def test_canceled_changed(self) -> None:
    """What 'canceledChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::canceledChanged(bool isCanceled)
    self.assertEmits(one.canceledChanged, (True,), (True,))
    self.assertEmits(other.canceledChanged, (False,), (False,))

  def test_opacity_changed(self) -> None:
    """What 'opacityChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardTrace::opacityChanged(qreal opacity)
    self.assertEmits(one.opacityChanged, (1.5,), (1.5,))
    self.assertEmits(other.opacityChanged, (0.25,), (0.25,))

class TestQVirtualKeyboardTraceOfQt(TestQVirtualKeyboardTrace):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
