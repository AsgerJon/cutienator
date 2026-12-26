"""
TestQEventPoint asks each function of QEventPoint what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QSizeF
from cutienator.QtGui import QEventPoint, QGuiApplication, QPointingDevice
from cutienator.QtGui import QPointingDeviceUniqueId, QVector2D

from tests.charon_test import CharonTest


class TestQEventPoint(CharonTest):
  """The functions of QEventPoint."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEventPoint(
        2,
        QEventPoint.State.Stationary,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25))
    self.other = QEventPoint()

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::position() const
    self.assertAnswer(one.position(), QPointF(0.0, 0.0))
    self.assertAnswer(other.position(), QPointF(0.0, 0.0))

  def test_press_position(self) -> None:
    """What 'pressPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::pressPosition() const
    self.assertAnswer(one.pressPosition(), QPointF(0.75, -3.25))
    self.assertAnswer(other.pressPosition(), QPointF(0.0, 0.0))

  def test_grab_position(self) -> None:
    """What 'grabPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::grabPosition() const
    self.assertAnswer(one.grabPosition(), QPointF(0.75, -3.25))
    self.assertAnswer(other.grabPosition(), QPointF(0.0, 0.0))

  def test_last_position(self) -> None:
    """What 'lastPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::lastPosition() const
    self.assertAnswer(one.lastPosition(), QPointF(0.75, -3.25))
    self.assertAnswer(other.lastPosition(), QPointF(0.0, 0.0))

  def test_scene_position(self) -> None:
    """What 'scenePosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::scenePosition() const
    self.assertAnswer(one.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(other.scenePosition(), QPointF(0.0, 0.0))

  def test_scene_press_position(self) -> None:
    """What 'scenePressPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::scenePressPosition() const
    self.assertAnswer(one.scenePressPosition(), QPointF(2.25, -5.25))
    self.assertAnswer(other.scenePressPosition(), QPointF(0.0, 0.0))

  def test_scene_grab_position(self) -> None:
    """What 'sceneGrabPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::sceneGrabPosition() const
    self.assertAnswer(one.sceneGrabPosition(), QPointF(2.25, -5.25))
    self.assertAnswer(other.sceneGrabPosition(), QPointF(0.0, 0.0))

  def test_scene_last_position(self) -> None:
    """What 'sceneLastPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::sceneLastPosition() const
    self.assertAnswer(one.sceneLastPosition(), QPointF(2.25, -5.25))
    self.assertAnswer(other.sceneLastPosition(), QPointF(0.0, 0.0))

  def test_global_position(self) -> None:
    """What 'globalPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::globalPosition() const
    self.assertAnswer(one.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.globalPosition(), QPointF(0.0, 0.0))

  def test_global_press_position(self) -> None:
    """What 'globalPressPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::globalPressPosition() const
    self.assertAnswer(one.globalPressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.globalPressPosition(), QPointF(0.0, 0.0))

  def test_global_grab_position(self) -> None:
    """What 'globalGrabPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::globalGrabPosition() const
    self.assertAnswer(one.globalGrabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.globalGrabPosition(), QPointF(0.0, 0.0))

  def test_global_last_position(self) -> None:
    """What 'globalLastPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::globalLastPosition() const
    self.assertAnswer(one.globalLastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.globalLastPosition(), QPointF(0.0, 0.0))

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::pos() const
    self.assertAnswer(one.pos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.pos(), QPointF(0.0, 0.0))

  def test_start_pos(self) -> None:
    """What 'startPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::startPos() const
    self.assertAnswer(one.startPos(), QPointF(0.75, -3.25))
    self.assertAnswer(other.startPos(), QPointF(0.0, 0.0))

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_start_scene_pos(self) -> None:
    """What 'startScenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::startScenePos() const
    self.assertAnswer(one.startScenePos(), QPointF(2.25, -5.25))
    self.assertAnswer(other.startScenePos(), QPointF(0.0, 0.0))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::screenPos() const
    self.assertAnswer(one.screenPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.screenPos(), QPointF(0.0, 0.0))

  def test_start_screen_pos(self) -> None:
    """What 'startScreenPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::startScreenPos() const
    self.assertAnswer(one.startScreenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.startScreenPos(), QPointF(0.0, 0.0))

  def test_last_pos(self) -> None:
    """What 'lastPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::lastPos() const
    self.assertAnswer(one.lastPos(), QPointF(0.75, -3.25))
    self.assertAnswer(other.lastPos(), QPointF(0.0, 0.0))

  def test_last_scene_pos(self) -> None:
    """What 'lastScenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::lastScenePos() const
    self.assertAnswer(one.lastScenePos(), QPointF(2.25, -5.25))
    self.assertAnswer(other.lastScenePos(), QPointF(0.0, 0.0))

  def test_last_screen_pos(self) -> None:
    """What 'lastScreenPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEventPoint::lastScreenPos() const
    self.assertAnswer(one.lastScreenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.lastScreenPos(), QPointF(0.0, 0.0))

  def test_velocity(self) -> None:
    """What 'velocity' answers."""
    one, other = self.one, self.other
    #  QVector2D QEventPoint::velocity() const
    self.assertAnswer(one.velocity(), QVector2D(0.0, 0.0))
    self.assertAnswer(other.velocity(), QVector2D(0.0, 0.0))

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QEventPoint::state() const
    self.assertAnswer(one.state(), QEventPoint.State.Stationary)
    self.assertAnswer(other.state(), QEventPoint.State.Unknown)

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  const QPointingDevice *QEventPoint::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  int QEventPoint::id() const
    self.assertAnswer(one.id(), 2)
    self.assertAnswer(other.id(), -1)

  def test_unique_id(self) -> None:
    """What 'uniqueId' answers."""
    one, other = self.one, self.other
    #  QPointingDeviceUniqueId QEventPoint::uniqueId() const
    given = one.uniqueId()
    self.assertIs(type(given), QPointingDeviceUniqueId)
    given = other.uniqueId()
    self.assertIs(type(given), QPointingDeviceUniqueId)

  def test_timestamp(self) -> None:
    """What 'timestamp' answers."""
    one, other = self.one, self.other
    #  ulong QEventPoint::timestamp() const
    self.assertAnswer(one.timestamp(), 0)
    self.assertAnswer(other.timestamp(), 0)

  def test_last_timestamp(self) -> None:
    """What 'lastTimestamp' answers."""
    one, other = self.one, self.other
    #  ulong QEventPoint::lastTimestamp() const
    self.assertAnswer(one.lastTimestamp(), 0)
    self.assertAnswer(other.lastTimestamp(), 0)

  def test_press_timestamp(self) -> None:
    """What 'pressTimestamp' answers."""
    one, other = self.one, self.other
    #  ulong QEventPoint::pressTimestamp() const
    self.assertAnswer(one.pressTimestamp(), 0)
    self.assertAnswer(other.pressTimestamp(), 0)

  def test_time_held(self) -> None:
    """What 'timeHeld' answers."""
    one, other = self.one, self.other
    #  qreal QEventPoint::timeHeld() const
    self.assertAnswer(one.timeHeld(), 0.0)
    self.assertAnswer(other.timeHeld(), 0.0)

  def test_pressure(self) -> None:
    """What 'pressure' answers."""
    one, other = self.one, self.other
    #  qreal QEventPoint::pressure() const
    self.assertAnswer(one.pressure(), 1.0)
    self.assertAnswer(other.pressure(), 1.0)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  qreal QEventPoint::rotation() const
    self.assertAnswer(one.rotation(), 0.0)
    self.assertAnswer(other.rotation(), 0.0)

  def test_ellipse_diameters(self) -> None:
    """What 'ellipseDiameters' answers."""
    one, other = self.one, self.other
    #  QSizeF QEventPoint::ellipseDiameters() const
    self.assertAnswer(one.ellipseDiameters(), QSizeF(0.0, 0.0))
    self.assertAnswer(other.ellipseDiameters(), QSizeF(0.0, 0.0))

  def test_is_accepted(self) -> None:
    """What 'isAccepted' answers."""
    one, other = self.one, self.other
    #  bool QEventPoint::isAccepted() const
    self.assertAnswer(one.isAccepted(), False)
    self.assertAnswer(other.isAccepted(), False)

  def test_set_accepted(self) -> None:
    """What 'setAccepted' answers."""
    one, other = self.one, self.other
    #  void QEventPoint::setAccepted(bool accepted)
    one.setAccepted(True)
    self.assertAnswer(one.isAccepted(), True)
    other.setAccepted(False)
    one.setAccepted()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QEventPoint::operator==(const QEventPoint &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QEventPoint(
            2,
            QEventPoint.State.Stationary,
            QPointF(1.5, -2.0),
            QPointF(-0.75, 3.25)),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QEventPoint::operator!=(const QEventPoint &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QEventPoint(
            2,
            QEventPoint.State.Stationary,
            QPointF(1.5, -2.0),
            QPointF(-0.75, 3.25)),
        True)

  def test_made(self) -> None:
    """What a new QEventPoint answers."""
    one, other = self.one, self.other
    #  QEventPoint::QEventPoint(int id, const QPointingDevice *device)
    device = QPointingDevice()
    made = QEventPoint(2, device)
    self.assertAnswer(made.pressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.grabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneGrabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneLastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.globalPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.screenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.state(), QEventPoint.State.Unknown)
    device2 = QPointingDevice()
    made = QEventPoint(3, device2)
    self.assertAnswer(made.pressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.grabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneGrabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneLastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.globalPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.screenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.state(), QEventPoint.State.Unknown)
    self.assertAnswer(made.id(), 3)
    made = QEventPoint()
    self.assertAnswer(made.pressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.grabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneGrabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneLastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.globalPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.screenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.state(), QEventPoint.State.Unknown)
    self.assertAnswer(made.id(), -1)
    made = QEventPoint(2)
    self.assertAnswer(made.pressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.grabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneGrabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneLastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.globalPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.screenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.state(), QEventPoint.State.Unknown)
    #  QEventPoint::QEventPoint(int pointId, State state, const QPointF
    #      &scenePosition, const QPointF &globalPosition)
    made = QEventPoint(
        2,
        QEventPoint.State.Stationary,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25))
    made = QEventPoint(
        3,
        QEventPoint.State.Released,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5))
    self.assertAnswer(made.pressPosition(), QPointF(-4.0, -0.5))
    self.assertAnswer(made.grabPosition(), QPointF(-4.0, -0.5))
    self.assertAnswer(made.lastPosition(), QPointF(-4.0, -0.5))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePressPosition(), QPointF(-4.75, 2.75))
    self.assertAnswer(made.sceneGrabPosition(), QPointF(-4.75, 2.75))
    self.assertAnswer(made.sceneLastPosition(), QPointF(-4.75, 2.75))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.startPos(), QPointF(-4.0, -0.5))
    self.assertAnswer(made.scenePos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.startScenePos(), QPointF(-4.75, 2.75))
    self.assertAnswer(made.screenPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.lastPos(), QPointF(-4.0, -0.5))
    self.assertAnswer(made.lastScenePos(), QPointF(-4.75, 2.75))
    self.assertAnswer(made.state(), QEventPoint.State.Released)
    self.assertAnswer(made.id(), 3)
    self.assertAnswer(made.pressure(), 0.0)
    #  QEventPoint::QEventPoint(const QEventPoint &other)
    made = QEventPoint(other)
    self.assertAnswer(made.pressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.grabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneGrabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.sceneLastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.globalPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.screenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(made.state(), QEventPoint.State.Unknown)
    self.assertAnswer(made.id(), -1)
    made = QEventPoint(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QEventPoint::swap(QEventPoint &other)
    one.swap(other)
    self.assertAnswer(one.pressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.grabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.lastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.scenePosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.scenePressPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.sceneGrabPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.sceneLastPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.globalPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.startPos(), QPointF(0.0, 0.0))
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(one.startScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(one.screenPos(), QPointF(0.0, 0.0))
    self.assertAnswer(one.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(one.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(one.state(), QEventPoint.State.Unknown)
    self.assertAnswer(one.id(), -1)
    other.swap(one)
