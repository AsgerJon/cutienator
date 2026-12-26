"""
TestQTouchEvent asks each function of QTouchEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QPointF, Qt
from cutienator.QtGui import QEventPoint, QGuiApplication, QPointingDevice
from cutienator.QtGui import QTouchEvent

from tests.charon_test import CharonTest


class TestQTouchEvent(CharonTest):
  """The functions of QTouchEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTouchEvent(QEvent.Type.TouchBegin)
    self.other = QTouchEvent(QEvent.Type.TouchEnd)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QTouchEvent *QTouchEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QObject *QTouchEvent::target() const
    self.assertIsNone(one.target())
    self.assertIsNone(other.target())

  def test_touch_point_states(self) -> None:
    """What 'touchPointStates' answers."""
    one, other = self.one, self.other
    #  QEventPoint::States QTouchEvent::touchPointStates() const
    self.assertAnswer(one.touchPointStates(), QEventPoint.States.Unknown)
    self.assertAnswer(other.touchPointStates(), QEventPoint.States.Unknown)

  def test_touch_points(self) -> None:
    """What 'touchPoints' answers."""
    one, other = self.one, self.other
    #  const QList<QEventPoint> &QTouchEvent::touchPoints() const
    self.assertEqual(len(one.touchPoints()), 0)
    self.assertEqual(len(other.touchPoints()), 0)

  def test_is_begin_event(self) -> None:
    """What 'isBeginEvent' answers."""
    one, other = self.one, self.other
    #  bool QTouchEvent::isBeginEvent() const
    self.assertAnswer(one.isBeginEvent(), False)
    self.assertAnswer(other.isBeginEvent(), False)

  def test_is_update_event(self) -> None:
    """What 'isUpdateEvent' answers."""
    one, other = self.one, self.other
    #  bool QTouchEvent::isUpdateEvent() const
    self.assertAnswer(one.isUpdateEvent(), True)
    self.assertAnswer(other.isUpdateEvent(), True)

  def test_is_end_event(self) -> None:
    """What 'isEndEvent' answers."""
    one, other = self.one, self.other
    #  bool QTouchEvent::isEndEvent() const
    self.assertAnswer(one.isEndEvent(), False)
    self.assertAnswer(other.isEndEvent(), False)

  def test_made(self) -> None:
    """What a new QTouchEvent answers."""
    one, other = self.one, self.other
    #  QTouchEvent::QTouchEvent(const QTouchEvent &a0)
    made = QTouchEvent(other)
    self.assertAnswer(made.type(), QEvent.Type.TouchEnd)
    made = QTouchEvent(one)
    #  QTouchEvent::QTouchEvent(QEvent::Type eventType, const QPointingDevice
    #      *device, Qt::KeyboardModifiers modifiers, const QList<QEventPoint>
    #      &touchPoints)
    device3 = QPointingDevice()
    made = QTouchEvent(
        QEvent.Type.Timer,
        device3,
        Qt.KeyboardModifiers.ShiftModifier,
        QList[QEventPoint](
            [
                QEventPoint(
                    2,
                    QEventPoint.State.Stationary,
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25)),
                QEventPoint(),
                QEventPoint(
                    2,
                    QEventPoint.State.Stationary,
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25))]))
    self.assertAnswer(made.touchPointStates(), QEventPoint.States.Stationary)
    self.assertEqual(len(made.touchPoints()), 3)
    self.assertAnswer(made.pointCount(), 3)
    self.assertEqual(len(made.points()), 3)
    self.assertAnswer(made.allPointsGrabbed(), False)
    self.assertAnswer(made.allPointsAccepted(), False)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device4 = QPointingDevice()
    made = QTouchEvent(
        QEvent.Type.MaxUser,
        device4,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        QList[QEventPoint](
            [
                QEventPoint(),
                QEventPoint(
                    2,
                    QEventPoint.State.Stationary,
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25)),
                QEventPoint()]))
    self.assertAnswer(made.touchPointStates(), QEventPoint.States.Stationary)
    self.assertEqual(len(made.touchPoints()), 3)
    self.assertAnswer(made.pointCount(), 3)
    self.assertEqual(len(made.points()), 3)
    self.assertAnswer(made.allPointsGrabbed(), False)
    self.assertAnswer(made.allPointsAccepted(), False)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QTouchEvent(QEvent.Type.Timer)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device5 = QPointingDevice()
    made = QTouchEvent(QEvent.Type.Timer, device5)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device6 = QPointingDevice()
    made = QTouchEvent(
        QEvent.Type.Timer, device6, Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    #  QTouchEvent::QTouchEvent(QEvent::Type eventType, const QPointingDevice
    #      *device, Qt::KeyboardModifiers modifiers, QEventPoint::States
    #      touchPointStates, const QList<QEventPoint> &touchPoints)
    device7 = QPointingDevice()
    made = QTouchEvent(
        QEvent.Type.Timer,
        device7,
        Qt.KeyboardModifiers.ShiftModifier,
        QEventPoint.States.Stationary,
        QList[QEventPoint](
            [
                QEventPoint(
                    2,
                    QEventPoint.State.Stationary,
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25)),
                QEventPoint(),
                QEventPoint(
                    2,
                    QEventPoint.State.Stationary,
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25))]))
    self.assertAnswer(made.touchPointStates(), QEventPoint.States.Stationary)
    self.assertEqual(len(made.touchPoints()), 3)
    self.assertAnswer(made.pointCount(), 3)
    self.assertEqual(len(made.points()), 3)
    self.assertAnswer(made.allPointsGrabbed(), False)
    self.assertAnswer(made.allPointsAccepted(), False)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device8 = QPointingDevice()
    made = QTouchEvent(
        QEvent.Type.MaxUser,
        device8,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        QEventPoint.States.Released,
        QList[QEventPoint](
            [
                QEventPoint(),
                QEventPoint(
                    2,
                    QEventPoint.State.Stationary,
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25)),
                QEventPoint()]))
    self.assertAnswer(made.touchPointStates(), QEventPoint.States.Released)
    self.assertEqual(len(made.touchPoints()), 3)
    self.assertAnswer(made.isUpdateEvent(), False)
    self.assertAnswer(made.isEndEvent(), True)
    self.assertAnswer(made.pointCount(), 3)
    self.assertEqual(len(made.points()), 3)
    self.assertAnswer(made.allPointsGrabbed(), False)
    self.assertAnswer(made.allPointsAccepted(), False)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    device9 = QPointingDevice()
    made = QTouchEvent(
        QEvent.Type.Timer,
        device9,
        Qt.KeyboardModifiers.ShiftModifier,
        QEventPoint.States.Stationary)
    self.assertAnswer(made.touchPointStates(), QEventPoint.States.Stationary)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)

class TestQTouchEventOfQt(TestQTouchEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
