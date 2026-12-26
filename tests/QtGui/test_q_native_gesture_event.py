"""
TestQNativeGestureEvent asks each function of QNativeGestureEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QNativeGestureEvent
from cutienator.QtGui import QPointingDevice

from tests.charon_test import CharonTest


class TestQNativeGestureEvent(CharonTest):
  """The functions of QNativeGestureEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNativeGestureEvent(
        Qt.NativeGestureType.EndNativeGesture,
        QPointingDevice(),
        2,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        1.5,
        QPointF(1.5, -2.0),
        2)
    self.other = QNativeGestureEvent(
        Qt.NativeGestureType.SwipeNativeGesture,
        QPointingDevice(),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        0.25,
        3,
        5)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QNativeGestureEvent *QNativeGestureEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_gesture_type(self) -> None:
    """What 'gestureType' answers."""
    one, other = self.one, self.other
    #  Qt::NativeGestureType QNativeGestureEvent::gestureType() const
    self.assertAnswer(
        one.gestureType(), Qt.NativeGestureType.EndNativeGesture)
    self.assertAnswer(
        other.gestureType(), Qt.NativeGestureType.SwipeNativeGesture)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  qreal QNativeGestureEvent::value() const
    self.assertAnswer(one.value(), 1.5)
    self.assertAnswer(other.value(), 0.25)

  def test_delta(self) -> None:
    """What 'delta' answers."""
    one, other = self.one, self.other
    #  QPointF QNativeGestureEvent::delta() const
    self.assertAnswer(one.delta(), QPointF(1.5, -2.0))
    self.assertAnswer(other.delta(), QPointF(0.0, 0.0))

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  const QPoint QNativeGestureEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(2, -2))
    self.assertAnswer(other.pos(), QPoint(-1, 3))

  def test_global_pos(self) -> None:
    """What 'globalPos' answers."""
    one, other = self.one, self.other
    #  const QPoint QNativeGestureEvent::globalPos() const
    self.assertAnswer(one.globalPos(), QPoint(4, 1))
    self.assertAnswer(other.globalPos(), QPoint(2, -2))

  def test_local_pos(self) -> None:
    """What 'localPos' answers."""
    one, other = self.one, self.other
    #  QPointF QNativeGestureEvent::localPos() const
    self.assertAnswer(one.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(other.localPos(), QPointF(-0.75, 3.25))

  def test_window_pos(self) -> None:
    """What 'windowPos' answers."""
    one, other = self.one, self.other
    #  QPointF QNativeGestureEvent::windowPos() const
    self.assertAnswer(one.windowPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.windowPos(), QPointF(4.0, 0.5))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPointF QNativeGestureEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPointF(4.0, 0.5))
    self.assertAnswer(other.screenPos(), QPointF(1.5, -2.0))

  def test_made(self) -> None:
    """What a new QNativeGestureEvent answers."""
    one, other = self.one, self.other
    #  QNativeGestureEvent::QNativeGestureEvent(const QNativeGestureEvent
    #      &a0)
    made = QNativeGestureEvent(other)
    self.assertAnswer(
        made.gestureType(), Qt.NativeGestureType.SwipeNativeGesture)
    self.assertAnswer(made.value(), 0.25)
    self.assertAnswer(made.delta(), QPointF(0.0, 0.0))
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(2, -2))
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.screenPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    made = QNativeGestureEvent(one)
    #  QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    #      const QPointingDevice *dev, const QPointF &localPos, const QPointF
    #      &scenePos, const QPointF &globalPos, qreal value, quint64
    #      sequenceId, quint64 intArgument)
    dev5 = QPointingDevice()
    made = QNativeGestureEvent(
        Qt.NativeGestureType.EndNativeGesture,
        dev5,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        1.5,
        2,
        3)
    self.assertAnswer(made.delta(), QPointF(0.0, 0.0))
    dev6 = QPointingDevice()
    made = QNativeGestureEvent(
        Qt.NativeGestureType.SwipeNativeGesture,
        dev6,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        0.25,
        3,
        5)
    self.assertAnswer(
        made.gestureType(), Qt.NativeGestureType.SwipeNativeGesture)
    self.assertAnswer(made.value(), 0.25)
    self.assertAnswer(made.delta(), QPointF(0.0, 0.0))
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(2, -2))
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.screenPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    #  QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    #      const QPointingDevice *dev, int fingerCount, const QPointF
    #      &localPos, const QPointF &scenePos, const QPointF &globalPos,
    #      qreal value, const QPointF &delta, quint64 sequenceId)
    dev7 = QPointingDevice()
    made = QNativeGestureEvent(
        Qt.NativeGestureType.EndNativeGesture,
        dev7,
        2,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        1.5,
        QPointF(1.5, -2.0),
        2)
    dev8 = QPointingDevice()
    made = QNativeGestureEvent(
        Qt.NativeGestureType.SwipeNativeGesture,
        dev8,
        3,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        0.25,
        QPointF(-0.75, 3.25),
        3)
    self.assertAnswer(
        made.gestureType(), Qt.NativeGestureType.SwipeNativeGesture)
    self.assertAnswer(made.value(), 0.25)
    self.assertAnswer(made.delta(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(2, -2))
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.screenPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    dev9 = QPointingDevice()
    made = QNativeGestureEvent(
        Qt.NativeGestureType.EndNativeGesture,
        dev9,
        2,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        1.5,
        QPointF(1.5, -2.0))

class TestQNativeGestureEventOfQt(TestQNativeGestureEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
