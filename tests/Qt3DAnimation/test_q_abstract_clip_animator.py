"""
TestQAbstractClipAnimator asks each function of QAbstractClipAnimator what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractClipAnimator, QChannelMapper
from cutienator.Qt3DAnimation import QClock
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractClipAnimator(CharonTest):
  """The functions of QAbstractClipAnimator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractClipAnimator()
    self.other = QAbstractClipAnimator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAbstractClipAnimator::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractClipAnimator.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractClipAnimator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractClipAnimator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractClipAnimator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAbstractClipAnimator::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool Qt3DAnimation::QAbstractClipAnimator::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_channel_mapper(self) -> None:
    """What 'channelMapper' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QChannelMapper
    #      *Qt3DAnimation::QAbstractClipAnimator::channelMapper() const
    self.assertIsNone(one.channelMapper())
    self.assertIsNone(other.channelMapper())

  def test_loop_count(self) -> None:
    """What 'loopCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DAnimation::QAbstractClipAnimator::loopCount() const
    self.assertAnswer(one.loopCount(), 1)
    self.assertAnswer(other.loopCount(), 1)

  def test_clock(self) -> None:
    """What 'clock' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QClock *Qt3DAnimation::QAbstractClipAnimator::clock()
    #      const
    self.assertIsNone(one.clock())
    self.assertIsNone(other.clock())

  def test_normalized_time(self) -> None:
    """What 'normalizedTime' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAbstractClipAnimator::normalizedTime() const
    self.assertAnswer(one.normalizedTime(), 0.0)
    self.assertAnswer(other.normalizedTime(), 0.0)

  def test_set_running(self) -> None:
    """What 'setRunning' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::setRunning(bool running)
    one.setRunning(True)
    self.assertAnswer(one.isRunning(), True)
    other.setRunning(False)

  def test_set_channel_mapper(self) -> None:
    """What 'setChannelMapper' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::setChannelMapper(
    #      Qt3DAnimation::QChannelMapper *channelMapper)
    channelMapper = QChannelMapper()
    one.setChannelMapper(channelMapper)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    channelMapper2 = QChannelMapper()
    other.setChannelMapper(channelMapper2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_loop_count(self) -> None:
    """What 'setLoopCount' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::setLoopCount(int loops)
    one.setLoopCount(2)
    self.assertAnswer(one.loopCount(), 2)
    other.setLoopCount(3)
    self.assertAnswer(other.loopCount(), 3)

  def test_set_clock(self) -> None:
    """What 'setClock' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DAnimation::QAbstractClipAnimator::setClock(Qt3DAnimation::QClo
    #      ck *clock)
    clock = QClock()
    one.setClock(clock)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    clock2 = QClock()
    other.setClock(clock2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_normalized_time(self) -> None:
    """What 'setNormalizedTime' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::setNormalizedTime(float
    #      timeFraction)
    one.setNormalizedTime(1.5)
    other.setNormalizedTime(0.25)
    self.assertAnswer(other.normalizedTime(), 0.25)

  def test_made(self) -> None:
    """What a new QAbstractClipAnimator answers."""
    #  Qt3DAnimation::QAbstractClipAnimator::QAbstractClipAnimator(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAbstractClipAnimator(parent)
    parent2 = QNode()
    made = QAbstractClipAnimator(parent2)
    made = QAbstractClipAnimator()

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::start()
    one.start()
    self.assertAnswer(one.isRunning(), True)
    other.start()
    self.assertAnswer(other.isRunning(), True)

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::stop()
    one.stop()
    other.stop()

  def test_running_changed(self) -> None:
    """What 'runningChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::runningChanged(bool
    #      running)
    self.assertEmits(one.runningChanged, (True,), (True,))
    self.assertEmits(other.runningChanged, (False,), (False,))

  def test_channel_mapper_changed(self) -> None:
    """What 'channelMapperChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::channelMapperChanged(
    #      Qt3DAnimation::QChannelMapper *channelMapper)
    channelMapper = QChannelMapper()
    self.assertEmits(
        one.channelMapperChanged, (channelMapper,), (channelMapper,))
    channelMapper2 = QChannelMapper()
    self.assertEmits(
        other.channelMapperChanged, (channelMapper2,), (channelMapper2,))

  def test_loop_count_changed(self) -> None:
    """What 'loopCountChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::loopCountChanged(int loops)
    self.assertEmits(one.loopCountChanged, (2,), (2,))
    self.assertEmits(other.loopCountChanged, (3,), (3,))

  def test_clock_changed(self) -> None:
    """What 'clockChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::clockChanged(
    #      Qt3DAnimation::QClock *clock)
    clock = QClock()
    self.assertEmits(one.clockChanged, (clock,), (clock,))
    clock2 = QClock()
    self.assertEmits(other.clockChanged, (clock2,), (clock2,))

  def test_normalized_time_changed(self) -> None:
    """What 'normalizedTimeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractClipAnimator::normalizedTimeChanged(float
    #      index)
    self.assertEmits(one.normalizedTimeChanged, (1.5,), (1.5,))
    self.assertEmits(other.normalizedTimeChanged, (0.25,), (0.25,))
