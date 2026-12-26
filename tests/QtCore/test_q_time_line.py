"""
TestQTimeLine asks each function of QTimeLine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEasingCurve, QObject, QTimeLine, QTimerEvent

from tests.charon_test import CharonTest


class TestQTimeLine(CharonTest):
  """The functions of QTimeLine."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTimeLine()
    self.other = QTimeLine()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTimeLine::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTimeLine.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTimeLine.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTimeLine.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTimeLine.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTimeLine::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QTimeLine::state() const
    self.assertAnswer(one.state(), QTimeLine.State.NotRunning)
    self.assertAnswer(other.state(), QTimeLine.State.NotRunning)

  def test_loop_count(self) -> None:
    """What 'loopCount' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::loopCount() const
    self.assertAnswer(one.loopCount(), 1)
    self.assertAnswer(other.loopCount(), 1)

  def test_direction(self) -> None:
    """What 'direction' answers."""
    one, other = self.one, self.other
    #  Direction QTimeLine::direction() const
    self.assertAnswer(one.direction(), QTimeLine.Direction.Forward)
    self.assertAnswer(other.direction(), QTimeLine.Direction.Forward)

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::duration() const
    self.assertAnswer(one.duration(), 1000)
    self.assertAnswer(other.duration(), 1000)

  def test_start_frame(self) -> None:
    """What 'startFrame' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::startFrame() const
    self.assertAnswer(one.startFrame(), 0)
    self.assertAnswer(other.startFrame(), 0)

  def test_end_frame(self) -> None:
    """What 'endFrame' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::endFrame() const
    self.assertAnswer(one.endFrame(), 0)
    self.assertAnswer(other.endFrame(), 0)

  def test_update_interval(self) -> None:
    """What 'updateInterval' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::updateInterval() const
    self.assertAnswer(one.updateInterval(), 40)
    self.assertAnswer(other.updateInterval(), 40)

  def test_easing_curve(self) -> None:
    """What 'easingCurve' answers."""
    one, other = self.one, self.other
    #  QEasingCurve QTimeLine::easingCurve() const
    self.assertAnswer(one.easingCurve(), QEasingCurve(QEasingCurve.Type(19)))
    self.assertAnswer(
        other.easingCurve(), QEasingCurve(QEasingCurve.Type(19)))

  def test_current_time(self) -> None:
    """What 'currentTime' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::currentTime() const
    self.assertAnswer(one.currentTime(), 0)
    self.assertAnswer(other.currentTime(), 0)

  def test_current_frame(self) -> None:
    """What 'currentFrame' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::currentFrame() const
    self.assertAnswer(one.currentFrame(), 0)
    self.assertAnswer(other.currentFrame(), 0)

  def test_current_value(self) -> None:
    """What 'currentValue' answers."""
    one, other = self.one, self.other
    #  qreal QTimeLine::currentValue() const
    self.assertAnswer(one.currentValue(), -0.0)
    self.assertAnswer(other.currentValue(), -0.0)

  def test_frame_for_time(self) -> None:
    """What 'frameForTime' answers."""
    one, other = self.one, self.other
    #  int QTimeLine::frameForTime(int msec) const
    self.assertAnswer(one.frameForTime(2), 0)
    self.assertAnswer(other.frameForTime(3), 0)

  def test_value_for_time(self) -> None:
    """What 'valueForTime' answers."""
    one, other = self.one, self.other
    #  qreal QTimeLine::valueForTime(int msec) const
    self.assertAnswer(one.valueForTime(2), 9.869571931442334e-06)
    self.assertAnswer(other.valueForTime(3), 2.2206445525085883e-05)

  def test_set_loop_count(self) -> None:
    """What 'setLoopCount' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setLoopCount(int count)
    one.setLoopCount(2)
    self.assertAnswer(one.loopCount(), 2)
    other.setLoopCount(3)
    self.assertAnswer(other.loopCount(), 3)

  def test_set_direction(self) -> None:
    """What 'setDirection' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setDirection(Direction direction)
    one.setDirection(QTimeLine.Direction.Backward)
    self.assertAnswer(one.direction(), QTimeLine.Direction.Backward)
    other.setDirection(QTimeLine.Direction.Backward)
    self.assertAnswer(other.direction(), QTimeLine.Direction.Backward)

  def test_set_duration(self) -> None:
    """What 'setDuration' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setDuration(int duration)
    one.setDuration(2)
    self.assertAnswer(one.duration(), 2)
    other.setDuration(3)
    self.assertAnswer(other.duration(), 3)

  def test_set_start_frame(self) -> None:
    """What 'setStartFrame' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setStartFrame(int frame)
    one.setStartFrame(2)
    self.assertAnswer(one.startFrame(), 2)
    self.assertAnswer(one.currentFrame(), 2)
    other.setStartFrame(3)
    self.assertAnswer(other.startFrame(), 3)
    self.assertAnswer(other.currentFrame(), 3)

  def test_set_end_frame(self) -> None:
    """What 'setEndFrame' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setEndFrame(int frame)
    one.setEndFrame(2)
    self.assertAnswer(one.endFrame(), 2)
    other.setEndFrame(3)
    self.assertAnswer(other.endFrame(), 3)

  def test_set_frame_range(self) -> None:
    """What 'setFrameRange' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setFrameRange(int startFrame, int endFrame)
    one.setFrameRange(2, 3)
    self.assertAnswer(one.startFrame(), 2)
    self.assertAnswer(one.endFrame(), 3)
    self.assertAnswer(one.currentFrame(), 2)
    other.setFrameRange(3, 5)
    self.assertAnswer(other.startFrame(), 3)
    self.assertAnswer(other.endFrame(), 5)
    self.assertAnswer(other.currentFrame(), 3)

  def test_set_update_interval(self) -> None:
    """What 'setUpdateInterval' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setUpdateInterval(int interval)
    one.setUpdateInterval(2)
    self.assertAnswer(one.updateInterval(), 2)
    other.setUpdateInterval(3)
    self.assertAnswer(other.updateInterval(), 3)

  def test_set_easing_curve(self) -> None:
    """What 'setEasingCurve' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setEasingCurve(const QEasingCurve &curve)
    one.setEasingCurve(QEasingCurve(QEasingCurve.Type.InQuad))
    self.assertAnswer(one.easingCurve(), QEasingCurve(QEasingCurve.Type(1)))
    self.assertAnswer(one.currentValue(), 0.0)
    other.setEasingCurve(QEasingCurve(QEasingCurve.Type.OutBounce))
    self.assertAnswer(
        other.easingCurve(), QEasingCurve(QEasingCurve.Type(38)))
    self.assertAnswer(other.currentValue(), 0.0)

  def test_set_paused(self) -> None:
    """What 'setPaused' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setPaused(bool paused)
    one.setPaused(True)
    other.setPaused(False)

  def test_set_current_time(self) -> None:
    """What 'setCurrentTime' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::setCurrentTime(int msec)
    one.setCurrentTime(2)
    self.assertAnswer(one.currentTime(), 2)
    self.assertAnswer(one.currentValue(), 9.869571931442334e-06)
    other.setCurrentTime(3)
    self.assertAnswer(other.currentTime(), 3)
    self.assertAnswer(other.currentValue(), 2.2206445525085883e-05)

  def test_made(self) -> None:
    """What a new QTimeLine answers."""
    #  QTimeLine::QTimeLine(int duration, QObject *parent)
    parent = QObject()
    made = QTimeLine(2, parent)
    self.assertAnswer(made.duration(), 2)
    parent2 = QObject()
    made = QTimeLine(3, parent2)
    self.assertAnswer(made.duration(), 3)
    made = QTimeLine()
    made = QTimeLine(2)
    self.assertAnswer(made.duration(), 2)

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::start()
    one.start()
    self.assertAnswer(one.state(), QTimeLine.State.Running)
    other.start()
    self.assertAnswer(other.state(), QTimeLine.State.Running)

  def test_resume(self) -> None:
    """What 'resume' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::resume()
    one.resume()
    self.assertAnswer(one.state(), QTimeLine.State.Running)
    other.resume()
    self.assertAnswer(other.state(), QTimeLine.State.Running)

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::stop()
    one.stop()
    other.stop()

  def test_toggle_direction(self) -> None:
    """What 'toggleDirection' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::toggleDirection()
    one.toggleDirection()
    self.assertAnswer(one.direction(), QTimeLine.Direction.Backward)
    other.toggleDirection()
    self.assertAnswer(other.direction(), QTimeLine.Direction.Backward)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QTimeLine::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

class TestQTimeLineOfQt(TestQTimeLine):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
