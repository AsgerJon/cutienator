"""
TestQAbstractAnimation asks each function of QAbstractAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractAnimation, QEvent, QPauseAnimation

from tests.charon_test import CharonTest


class TestQAbstractAnimation(CharonTest):
  """The functions of QAbstractAnimation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPauseAnimation(100)
    self.other = QPauseAnimation(250)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractAnimation::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractAnimation::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QAbstractAnimation::state() const
    self.assertAnswer(one.state(), QAbstractAnimation.State.Stopped)
    self.assertAnswer(other.state(), QAbstractAnimation.State.Stopped)

  def test_group(self) -> None:
    """What 'group' answers."""
    one, other = self.one, self.other
    #  QAnimationGroup *QAbstractAnimation::group() const
    self.assertIsNone(one.group())
    self.assertIsNone(other.group())

  def test_direction(self) -> None:
    """What 'direction' answers."""
    one, other = self.one, self.other
    #  Direction QAbstractAnimation::direction() const
    self.assertAnswer(one.direction(), QAbstractAnimation.Direction.Forward)
    self.assertAnswer(
        other.direction(), QAbstractAnimation.Direction.Forward)

  def test_current_time(self) -> None:
    """What 'currentTime' answers."""
    one, other = self.one, self.other
    #  int QAbstractAnimation::currentTime() const
    self.assertAnswer(one.currentTime(), 0)
    self.assertAnswer(other.currentTime(), 0)

  def test_current_loop_time(self) -> None:
    """What 'currentLoopTime' answers."""
    one, other = self.one, self.other
    #  int QAbstractAnimation::currentLoopTime() const
    self.assertAnswer(one.currentLoopTime(), 0)
    self.assertAnswer(other.currentLoopTime(), 0)

  def test_loop_count(self) -> None:
    """What 'loopCount' answers."""
    one, other = self.one, self.other
    #  int QAbstractAnimation::loopCount() const
    self.assertAnswer(one.loopCount(), 1)
    self.assertAnswer(other.loopCount(), 1)

  def test_current_loop(self) -> None:
    """What 'currentLoop' answers."""
    one, other = self.one, self.other
    #  int QAbstractAnimation::currentLoop() const
    self.assertAnswer(one.currentLoop(), 0)
    self.assertAnswer(other.currentLoop(), 0)

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  int QAbstractAnimation::duration() const
    self.assertAnswer(one.duration(), 100)
    self.assertAnswer(other.duration(), 250)

  def test_total_duration(self) -> None:
    """What 'totalDuration' answers."""
    one, other = self.one, self.other
    #  int QAbstractAnimation::totalDuration() const
    self.assertAnswer(one.totalDuration(), 100)
    self.assertAnswer(other.totalDuration(), 250)

  def test_set_direction(self) -> None:
    """What 'setDirection' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::setDirection(Direction direction)
    one.setDirection(QAbstractAnimation.Direction.Backward)
    self.assertAnswer(one.direction(), QAbstractAnimation.Direction.Backward)
    self.assertAnswer(one.currentLoopTime(), 100)
    other.setDirection(QAbstractAnimation.Direction.Backward)
    self.assertAnswer(
        other.direction(), QAbstractAnimation.Direction.Backward)
    self.assertAnswer(other.currentLoopTime(), 250)

  def test_set_loop_count(self) -> None:
    """What 'setLoopCount' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::setLoopCount(int loopCount)
    one.setLoopCount(2)
    self.assertAnswer(one.loopCount(), 2)
    self.assertAnswer(one.totalDuration(), 200)
    other.setLoopCount(3)
    self.assertAnswer(other.loopCount(), 3)
    self.assertAnswer(other.totalDuration(), 750)

  def test_set_paused(self) -> None:
    """What 'setPaused' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::setPaused(bool a0)
    one.setPaused(True)
    other.setPaused(False)

  def test_set_current_time(self) -> None:
    """What 'setCurrentTime' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::setCurrentTime(int msecs)
    one.setCurrentTime(2)
    self.assertAnswer(one.currentTime(), 2)
    self.assertAnswer(one.currentLoopTime(), 2)
    other.setCurrentTime(3)
    self.assertAnswer(other.currentTime(), 3)
    self.assertAnswer(other.currentLoopTime(), 3)

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::stateChanged(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    self.assertEmits(
        one.stateChanged,
        (QAbstractAnimation.State.Paused, QAbstractAnimation.State.Running),
        (QAbstractAnimation.State.Paused, QAbstractAnimation.State.Running))
    self.assertEmits(
        other.stateChanged,
        (QAbstractAnimation.State.Running, QAbstractAnimation.State.Paused),
        (QAbstractAnimation.State.Running, QAbstractAnimation.State.Paused))

  def test_current_loop_changed(self) -> None:
    """What 'currentLoopChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::currentLoopChanged(int currentLoop)
    self.assertEmits(one.currentLoopChanged, (2,), (2,))
    self.assertEmits(other.currentLoopChanged, (3,), (3,))

  def test_direction_changed(self) -> None:
    """What 'directionChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QAbstractAnimation::directionChanged(QAbstractAnimation::Direction
    #      a0)
    self.assertEmits(
        one.directionChanged,
        (QAbstractAnimation.Direction.Backward,),
        (QAbstractAnimation.Direction.Backward,))
    self.assertEmits(
        other.directionChanged,
        (QAbstractAnimation.Direction.Backward,),
        (QAbstractAnimation.Direction.Backward,))

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::start(QAbstractAnimation::DeletionPolicy
    #      policy)
    one.start(QAbstractAnimation.DeletionPolicy.DeleteWhenStopped)
    self.assertAnswer(one.state(), QAbstractAnimation.State.Running)
    other.start(QAbstractAnimation.DeletionPolicy.DeleteWhenStopped)
    self.assertAnswer(other.state(), QAbstractAnimation.State.Running)
    one.start()

  def test_pause(self) -> None:
    """What 'pause' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::pause()
    one.pause()
    other.pause()

  def test_resume(self) -> None:
    """What 'resume' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::resume()
    one.resume()
    other.resume()

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::stop()
    one.stop()
    other.stop()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAnimation::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_update_current_time(self) -> None:
    """What 'updateCurrentTime' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::updateCurrentTime(int currentTime)
    one.updateCurrentTime(2)
    other.updateCurrentTime(3)

  def test_update_state(self) -> None:
    """What 'updateState' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::updateState(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    one.updateState(
        QAbstractAnimation.State.Paused, QAbstractAnimation.State.Running)
    other.updateState(
        QAbstractAnimation.State.Running, QAbstractAnimation.State.Paused)

  def test_update_direction(self) -> None:
    """What 'updateDirection' answers."""
    one, other = self.one, self.other
    #  void QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
    #      direction)
    one.updateDirection(QAbstractAnimation.Direction.Backward)
    other.updateDirection(QAbstractAnimation.Direction.Backward)

class TestQAbstractAnimationOfQt(TestQAbstractAnimation):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
