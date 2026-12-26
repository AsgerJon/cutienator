"""
TestQScroller asks each function of QScroller what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QPointF, QRectF, Qt
from cutienator.QtWidgets import QApplication, QScroller, QScrollerProperties
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQScroller(CharonTest):
  """The functions of QScroller."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWidget()
    otherHolder = self.otherHolder = QWidget()
    self.one = QScroller.scroller(oneHolder)
    self.other = QScroller.scroller(otherHolder)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScroller::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScroller.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QScroller.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScroller.tr('Hello World'), 'Hello World')
    self.assertAnswer(QScroller.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_has_scroller(self) -> None:
    """What 'hasScroller' answers."""
    #  bool QScroller::hasScroller(QObject *target)
    target = QObject()
    self.assertAnswer(QScroller.hasScroller(target), False)
    target2 = QObject()
    self.assertAnswer(QScroller.hasScroller(target2), False)
    target3 = QObject()
    self.assertAnswer(QScroller.hasScroller(target3), False)
    target4 = QObject()
    self.assertAnswer(QScroller.hasScroller(target4), False)

  def test_scroller(self) -> None:
    """What 'scroller' answers."""
    #  QScroller *QScroller::scroller(QObject *target)
    target = QObject()
    self.assertIs(type(QScroller.scroller(target)), QScroller)
    target2 = QObject()
    self.assertIs(type(QScroller.scroller(target2)), QScroller)

  def test_grab_gesture(self) -> None:
    """What 'grabGesture' answers."""
    #  Qt::GestureType QScroller::grabGesture(QObject *target,
    #      ScrollerGestureType gestureType)
    target = QObject()
    self.assertAnswer(
        QScroller.grabGesture(
            target, QScroller.ScrollerGestureType.LeftMouseButtonGesture),
        Qt.GestureType(257))
    target2 = QObject()
    self.assertAnswer(
        QScroller.grabGesture(
            target2, QScroller.ScrollerGestureType.MiddleMouseButtonGesture),
        Qt.GestureType(258))
    target3 = QObject()
    self.assertAnswer(QScroller.grabGesture(target3), Qt.GestureType(259))

  def test_grabbed_gesture(self) -> None:
    """What 'grabbedGesture' answers."""
    #  Qt::GestureType QScroller::grabbedGesture(QObject *target)
    target = QObject()
    self.assertAnswer(
        QScroller.grabbedGesture(target), Qt.GestureType.CustomGesture)
    target2 = QObject()
    self.assertAnswer(
        QScroller.grabbedGesture(target2), Qt.GestureType.CustomGesture)

  def test_active_scrollers(self) -> None:
    """What 'activeScrollers' answers."""
    #  QList<QScroller *> QScroller::activeScrollers()
    self.assertEqual(len(QScroller.activeScrollers()), 0)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QScroller::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QObject *QScroller::target() const
    self.assertIs(type(one.target()), QWidget)
    self.assertIs(type(other.target()), QWidget)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QScroller::state() const
    self.assertAnswer(one.state(), QScroller.State.Inactive)
    self.assertAnswer(other.state(), QScroller.State.Inactive)

  def test_velocity(self) -> None:
    """What 'velocity' answers."""
    one, other = self.one, self.other
    #  QPointF QScroller::velocity() const
    self.assertAnswer(one.velocity(), QPointF(0.0, 0.0))
    self.assertAnswer(other.velocity(), QPointF(0.0, 0.0))

  def test_final_position(self) -> None:
    """What 'finalPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QScroller::finalPosition() const
    self.assertAnswer(one.finalPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.finalPosition(), QPointF(0.0, 0.0))

  def test_scroller_properties(self) -> None:
    """What 'scrollerProperties' answers."""
    one, other = self.one, self.other
    #  QScrollerProperties QScroller::scrollerProperties() const
    given = one.scrollerProperties()
    self.assertIs(type(given), QScrollerProperties)
    given = other.scrollerProperties()
    self.assertIs(type(given), QScrollerProperties)

  def test_set_snap_positions_x(self) -> None:
    """What 'setSnapPositionsX' answers."""
    one, other = self.one, self.other
    #  void QScroller::setSnapPositionsX(const QList<qreal> &positions)
    one.setSnapPositionsX(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setSnapPositionsX(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    #  void QScroller::setSnapPositionsX(qreal first, qreal interval)
    one.setSnapPositionsX(1.5, 0.25)
    other.setSnapPositionsX(0.25, 3.0)

  def test_set_snap_positions_y(self) -> None:
    """What 'setSnapPositionsY' answers."""
    one, other = self.one, self.other
    #  void QScroller::setSnapPositionsY(const QList<qreal> &positions)
    one.setSnapPositionsY(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setSnapPositionsY(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    #  void QScroller::setSnapPositionsY(qreal first, qreal interval)
    one.setSnapPositionsY(1.5, 0.25)
    other.setSnapPositionsY(0.25, 3.0)

  def test_set_scroller_properties(self) -> None:
    """What 'setScrollerProperties' answers."""
    one, other = self.one, self.other
    #  void QScroller::setScrollerProperties(const QScrollerProperties &prop)
    one.setScrollerProperties(QScrollerProperties())
    other.setScrollerProperties(QScrollerProperties())

  def test_handle_input(self) -> None:
    """What 'handleInput' answers."""
    one, other = self.one, self.other
    #  bool QScroller::handleInput(Input input, const QPointF &position,
    #      qint64 timestamp)
    self.assertAnswer(
        one.handleInput(QScroller.Input.InputPress, QPointF(1.5, -2.0), 2),
        False)
    self.assertAnswer(
        other.handleInput(
            QScroller.Input.InputRelease, QPointF(-0.75, 3.25), 3),
        False)
    self.assertAnswer(
        one.handleInput(QScroller.Input.InputMove, QPointF(4.0, 0.5), 5),
        False)
    self.assertAnswer(
        other.handleInput(QScroller.Input.InputPress, QPointF(1.5, -2.0), 7),
        False)
    self.assertAnswer(
        one.handleInput(QScroller.Input.InputPress, QPointF(1.5, -2.0)),
        False)

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QScroller::stop()
    one.stop()
    other.stop()

  def test_scroll_to(self) -> None:
    """What 'scrollTo' answers."""
    one, other = self.one, self.other
    #  void QScroller::scrollTo(const QPointF &pos)
    one.scrollTo(QPointF(1.5, -2.0))
    other.scrollTo(QPointF(-0.75, 3.25))
    #  void QScroller::scrollTo(const QPointF &pos, int scrollTime)
    one.scrollTo(QPointF(1.5, -2.0), 2)
    other.scrollTo(QPointF(-0.75, 3.25), 3)

  def test_ensure_visible(self) -> None:
    """What 'ensureVisible' answers."""
    one, other = self.one, self.other
    #  void QScroller::ensureVisible(const QRectF &rect, qreal xmargin, qreal
    #      ymargin)
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25)
    other.ensureVisible(QRectF(-5.25, 10.0, 25.0, 15.0), 0.25, 3.0)
    #  void QScroller::ensureVisible(const QRectF &rect, qreal xmargin, qreal
    #      ymargin, int scrollTime)
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25, 2)
    other.ensureVisible(QRectF(-5.25, 10.0, 25.0, 15.0), 0.25, 3.0, 3)

  def test_resend_prepare_event(self) -> None:
    """What 'resendPrepareEvent' answers."""
    one, other = self.one, self.other
    #  void QScroller::resendPrepareEvent()
    one.resendPrepareEvent()
    other.resendPrepareEvent()

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QScroller::stateChanged(QScroller::State newstate)
    self.assertEmits(
        one.stateChanged,
        (QScroller.State.Pressed,),
        (QScroller.State.Pressed,))
    self.assertEmits(
        other.stateChanged,
        (QScroller.State.Scrolling,),
        (QScroller.State.Scrolling,))
