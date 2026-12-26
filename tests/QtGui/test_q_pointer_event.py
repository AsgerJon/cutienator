"""
TestQPointerEvent asks each function of QPointerEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QObject, QPointF, Qt
from cutienator.QtGui import QEventPoint, QGuiApplication, QPointerEvent
from cutienator.QtGui import QPointingDevice

from tests.charon_test import CharonTest


class TestQPointerEvent(CharonTest):
  """The functions of QPointerEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPointerEvent(
        QPointerEvent(QEvent.Type.MaxUser, QPointingDevice()))
    self.other = QPointerEvent(
        QPointerEvent(QEvent.Type.MaxUser, QPointingDevice()))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QPointerEvent *QPointerEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pointing_device(self) -> None:
    """What 'pointingDevice' answers."""
    one, other = self.one, self.other
    #  const QPointingDevice *QPointerEvent::pointingDevice() const
    self.assertIs(type(one.pointingDevice()), QPointingDevice)
    self.assertIs(type(other.pointingDevice()), QPointingDevice)

  def test_pointer_type(self) -> None:
    """What 'pointerType' answers."""
    one, other = self.one, self.other
    #  QPointingDevice::PointerType QPointerEvent::pointerType() const
    self.assertAnswer(one.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(
        other.pointerType(), QPointingDevice.PointerType.Unknown)

  def test_point_count(self) -> None:
    """What 'pointCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QPointerEvent::pointCount() const
    self.assertAnswer(one.pointCount(), 0)
    self.assertAnswer(other.pointCount(), 0)

  def test_points(self) -> None:
    """What 'points' answers."""
    one, other = self.one, self.other
    #  const QList<QEventPoint> &QPointerEvent::points() const
    self.assertEqual(len(one.points()), 0)
    self.assertEqual(len(other.points()), 0)

  def test_all_points_grabbed(self) -> None:
    """What 'allPointsGrabbed' answers."""
    one, other = self.one, self.other
    #  bool QPointerEvent::allPointsGrabbed() const
    self.assertAnswer(one.allPointsGrabbed(), True)
    self.assertAnswer(other.allPointsGrabbed(), True)

  def test_is_begin_event(self) -> None:
    """What 'isBeginEvent' answers."""
    one, other = self.one, self.other
    #  bool QPointerEvent::isBeginEvent() const
    self.assertAnswer(one.isBeginEvent(), False)
    self.assertAnswer(other.isBeginEvent(), False)

  def test_is_update_event(self) -> None:
    """What 'isUpdateEvent' answers."""
    one, other = self.one, self.other
    #  bool QPointerEvent::isUpdateEvent() const
    self.assertAnswer(one.isUpdateEvent(), False)
    self.assertAnswer(other.isUpdateEvent(), False)

  def test_is_end_event(self) -> None:
    """What 'isEndEvent' answers."""
    one, other = self.one, self.other
    #  bool QPointerEvent::isEndEvent() const
    self.assertAnswer(one.isEndEvent(), False)
    self.assertAnswer(other.isEndEvent(), False)

  def test_all_points_accepted(self) -> None:
    """What 'allPointsAccepted' answers."""
    one, other = self.one, self.other
    #  bool QPointerEvent::allPointsAccepted() const
    self.assertAnswer(one.allPointsAccepted(), True)
    self.assertAnswer(other.allPointsAccepted(), True)

  def test_exclusive_grabber(self) -> None:
    """What 'exclusiveGrabber' answers."""
    one, other = self.one, self.other
    #  QObject *QPointerEvent::exclusiveGrabber(const QEventPoint &point)
    #      const
    self.assertIsNone(
        one.exclusiveGrabber(
            QEventPoint(
                2,
                QEventPoint.State.Stationary,
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25))))
    self.assertIsNone(other.exclusiveGrabber(QEventPoint()))

  def test_set_timestamp(self) -> None:
    """What 'setTimestamp' answers."""
    one, other = self.one, self.other
    #  void QPointerEvent::setTimestamp(quint64 timestamp)
    one.setTimestamp(2)
    self.assertAnswer(one.timestamp(), 2)
    other.setTimestamp(3)
    self.assertAnswer(other.timestamp(), 3)

  def test_set_accepted(self) -> None:
    """What 'setAccepted' answers."""
    one, other = self.one, self.other
    #  void QPointerEvent::setAccepted(bool accepted)
    one.setAccepted(True)
    other.setAccepted(False)
    self.assertAnswer(other.isAccepted(), False)

  def test_set_exclusive_grabber(self) -> None:
    """What 'setExclusiveGrabber' answers."""
    one, other = self.one, self.other
    #  void QPointerEvent::setExclusiveGrabber(const QEventPoint &point,
    #      QObject *exclusiveGrabber)
    exclusiveGrabber = QObject()
    one.setExclusiveGrabber(
        QEventPoint(
            2,
            QEventPoint.State.Stationary,
            QPointF(1.5, -2.0),
            QPointF(-0.75, 3.25)),
        exclusiveGrabber)
    exclusiveGrabber2 = QObject()
    other.setExclusiveGrabber(QEventPoint(), exclusiveGrabber2)

  def test_made(self) -> None:
    """What a new QPointerEvent answers."""
    one, other = self.one, self.other
    #  QPointerEvent::QPointerEvent(const QPointerEvent &a0)
    made = QPointerEvent(other)
    made = QPointerEvent(one)
    #  QPointerEvent::QPointerEvent(Type type, const QPointingDevice *dev,
    #      Qt::KeyboardModifiers modifiers, const QList<QEventPoint> &points)
    dev3 = QPointingDevice()
    made = QPointerEvent(
        QEvent.Type.Timer,
        dev3,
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
    self.assertAnswer(made.pointCount(), 3)
    self.assertEqual(len(made.points()), 3)
    self.assertAnswer(made.allPointsGrabbed(), False)
    self.assertAnswer(made.allPointsAccepted(), False)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    dev4 = QPointingDevice()
    made = QPointerEvent(
        QEvent.Type.MaxUser,
        dev4,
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
    self.assertAnswer(made.pointCount(), 3)
    self.assertEqual(len(made.points()), 3)
    self.assertAnswer(made.allPointsGrabbed(), False)
    self.assertAnswer(made.allPointsAccepted(), False)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    dev5 = QPointingDevice()
    made = QPointerEvent(QEvent.Type.Timer, dev5)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    dev6 = QPointingDevice()
    made = QPointerEvent(
        QEvent.Type.Timer, dev6, Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)

  def test_point(self) -> None:
    """What 'point' answers."""
    one, other = self.one, self.other
    #  QEventPoint &QPointerEvent::point(qsizetype i)
    one.point(2)
    other.point(3)

  def test_point_by_id(self) -> None:
    """What 'pointById' answers."""
    one, other = self.one, self.other
    #  QEventPoint *QPointerEvent::pointById(int id)
    self.assertIsNone(one.pointById(2))
    self.assertIsNone(other.pointById(3))

  def test_clear_passive_grabbers(self) -> None:
    """What 'clearPassiveGrabbers' answers."""
    one, other = self.one, self.other
    #  void QPointerEvent::clearPassiveGrabbers(const QEventPoint &point)
    one.clearPassiveGrabbers(
        QEventPoint(
            2,
            QEventPoint.State.Stationary,
            QPointF(1.5, -2.0),
            QPointF(-0.75, 3.25)))
    other.clearPassiveGrabbers(QEventPoint())

  def test_add_passive_grabber(self) -> None:
    """What 'addPassiveGrabber' answers."""
    one, other = self.one, self.other
    #  bool QPointerEvent::addPassiveGrabber(const QEventPoint &point,
    #      QObject *grabber)
    grabber = QObject()
    self.assertAnswer(
        one.addPassiveGrabber(
            QEventPoint(
                2,
                QEventPoint.State.Stationary,
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25)),
            grabber),
        False)
    grabber2 = QObject()
    self.assertAnswer(
        other.addPassiveGrabber(QEventPoint(), grabber2), False)
    grabber3 = QObject()
    self.assertAnswer(
        one.addPassiveGrabber(
            QEventPoint(
                2,
                QEventPoint.State.Stationary,
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25)),
            grabber3),
        False)
    grabber4 = QObject()
    self.assertAnswer(
        other.addPassiveGrabber(QEventPoint(), grabber4), False)

  def test_remove_passive_grabber(self) -> None:
    """What 'removePassiveGrabber' answers."""
    one, other = self.one, self.other
    #  bool QPointerEvent::removePassiveGrabber(const QEventPoint &point,
    #      QObject *grabber)
    grabber = QObject()
    self.assertAnswer(
        one.removePassiveGrabber(
            QEventPoint(
                2,
                QEventPoint.State.Stationary,
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25)),
            grabber),
        False)
    grabber2 = QObject()
    self.assertAnswer(
        other.removePassiveGrabber(QEventPoint(), grabber2), False)
    grabber3 = QObject()
    self.assertAnswer(
        one.removePassiveGrabber(
            QEventPoint(
                2,
                QEventPoint.State.Stationary,
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25)),
            grabber3),
        False)
    grabber4 = QObject()
    self.assertAnswer(
        other.removePassiveGrabber(QEventPoint(), grabber4), False)

  def test_passive_grabbers(self) -> None:
    """What 'passiveGrabbers' answers."""
    one, other = self.one, self.other
    #  QList<QPointer<QObject>> QPointerEvent::passiveGrabbers(const
    #      QEventPoint &point) const
    self.assertEqual(
        len(
            one.passiveGrabbers(
                QEventPoint(
                    2,
                    QEventPoint.State.Stationary,
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25)))),
        0)
    self.assertEqual(len(other.passiveGrabbers(QEventPoint())), 0)

class TestQPointerEventOfQt(TestQPointerEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
