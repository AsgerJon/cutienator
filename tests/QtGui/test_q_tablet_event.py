"""
TestQTabletEvent asks each function of QTabletEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QPointingDevice, QTabletEvent

from tests.charon_test import CharonTest


class TestQTabletEvent(CharonTest):
  """The functions of QTabletEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTabletEvent(
        QEvent.Type.Timer,
        QPointingDevice(),
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        1.5,
        1.5,
        0.25,
        3.0,
        0.25,
        -2.5,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton)
    self.other = QTabletEvent(
        QEvent.Type.MaxUser,
        QPointingDevice(),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        0.25,
        0.25,
        3.0,
        -2.5,
        3.0,
        1.5,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        Qt.MouseButton.MouseButtonMask,
        Qt.MouseButtons.MouseButtonMask)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QTabletEvent *QTabletEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPoint QTabletEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(2, -2))
    self.assertAnswer(other.pos(), QPoint(-1, 3))

  def test_global_pos(self) -> None:
    """What 'globalPos' answers."""
    one, other = self.one, self.other
    #  QPoint QTabletEvent::globalPos() const
    self.assertAnswer(one.globalPos(), QPoint(-1, 3))
    self.assertAnswer(other.globalPos(), QPoint(4, 1))

  def test_pos_f(self) -> None:
    """What 'posF' answers."""
    one, other = self.one, self.other
    #  const QPointF QTabletEvent::posF() const
    self.assertAnswer(one.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(other.posF(), QPointF(-0.75, 3.25))

  def test_global_pos_f(self) -> None:
    """What 'globalPosF' answers."""
    one, other = self.one, self.other
    #  const QPointF QTabletEvent::globalPosF() const
    self.assertAnswer(one.globalPosF(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.globalPosF(), QPointF(4.0, 0.5))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int QTabletEvent::x() const
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(other.x(), -1)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QTabletEvent::y() const
    self.assertAnswer(one.y(), -2)
    self.assertAnswer(other.y(), 3)

  def test_global_x(self) -> None:
    """What 'globalX' answers."""
    one, other = self.one, self.other
    #  int QTabletEvent::globalX() const
    self.assertAnswer(one.globalX(), -1)
    self.assertAnswer(other.globalX(), 4)

  def test_global_y(self) -> None:
    """What 'globalY' answers."""
    one, other = self.one, self.other
    #  int QTabletEvent::globalY() const
    self.assertAnswer(one.globalY(), 3)
    self.assertAnswer(other.globalY(), 1)

  def test_hi_res_global_x(self) -> None:
    """What 'hiResGlobalX' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::hiResGlobalX() const
    self.assertAnswer(one.hiResGlobalX(), -0.75)
    self.assertAnswer(other.hiResGlobalX(), 4.0)

  def test_hi_res_global_y(self) -> None:
    """What 'hiResGlobalY' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::hiResGlobalY() const
    self.assertAnswer(one.hiResGlobalY(), 3.25)
    self.assertAnswer(other.hiResGlobalY(), 0.5)

  def test_unique_id(self) -> None:
    """What 'uniqueId' answers."""
    one, other = self.one, self.other
    #  qint64 QTabletEvent::uniqueId() const
    self.assertAnswer(one.uniqueId(), -1)
    self.assertAnswer(other.uniqueId(), -1)

  def test_pressure(self) -> None:
    """What 'pressure' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::pressure() const
    self.assertAnswer(one.pressure(), 1.5)
    self.assertAnswer(other.pressure(), 0.25)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::rotation() const
    self.assertAnswer(one.rotation(), 0.25)
    self.assertAnswer(other.rotation(), 3.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::z() const
    self.assertAnswer(one.z(), -2.5)
    self.assertAnswer(other.z(), 1.5)

  def test_tangential_pressure(self) -> None:
    """What 'tangentialPressure' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::tangentialPressure() const
    self.assertAnswer(one.tangentialPressure(), 3.0)
    self.assertAnswer(other.tangentialPressure(), -2.5)

  def test_x_tilt(self) -> None:
    """What 'xTilt' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::xTilt() const
    self.assertAnswer(one.xTilt(), 1.5)
    self.assertAnswer(other.xTilt(), 0.25)

  def test_y_tilt(self) -> None:
    """What 'yTilt' answers."""
    one, other = self.one, self.other
    #  qreal QTabletEvent::yTilt() const
    self.assertAnswer(one.yTilt(), 0.25)
    self.assertAnswer(other.yTilt(), 3.0)

  def test_made(self) -> None:
    """What a new QTabletEvent answers."""
    one, other = self.one, self.other
    #  QTabletEvent::QTabletEvent(const QTabletEvent &a0)
    made = QTabletEvent(other)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(4, 1))
    self.assertAnswer(made.posF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosF(), QPointF(4.0, 0.5))
    self.assertAnswer(made.x(), -1)
    self.assertAnswer(made.y(), 3)
    self.assertAnswer(made.globalX(), 4)
    self.assertAnswer(made.globalY(), 1)
    self.assertAnswer(made.hiResGlobalX(), 4.0)
    self.assertAnswer(made.hiResGlobalY(), 0.5)
    self.assertAnswer(made.pressure(), 0.25)
    self.assertAnswer(made.rotation(), 3.0)
    self.assertAnswer(made.z(), 1.5)
    self.assertAnswer(made.tangentialPressure(), -2.5)
    self.assertAnswer(made.xTilt(), 0.25)
    self.assertAnswer(made.yTilt(), 3.0)
    self.assertAnswer(made.button(), Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QTabletEvent(one)
    #  QTabletEvent::QTabletEvent(Type t, const QPointingDevice *device,
    #      const QPointF &pos, const QPointF &globalPos, qreal pressure,
    #      float xTilt, float yTilt, float tangentialPressure, qreal
    #      rotation, float z, Qt::KeyboardModifiers keyState, Qt::MouseButton
    #      button, Qt::MouseButtons buttons)
    device3 = QPointingDevice()
    made = QTabletEvent(
        QEvent.Type.Timer,
        device3,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        1.5,
        1.5,
        0.25,
        3.0,
        0.25,
        -2.5,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton)
    device4 = QPointingDevice()
    made = QTabletEvent(
        QEvent.Type.MaxUser,
        device4,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        0.25,
        0.25,
        3.0,
        -2.5,
        3.0,
        1.5,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        Qt.MouseButton.MouseButtonMask,
        Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(4, 1))
    self.assertAnswer(made.posF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosF(), QPointF(4.0, 0.5))
    self.assertAnswer(made.x(), -1)
    self.assertAnswer(made.y(), 3)
    self.assertAnswer(made.globalX(), 4)
    self.assertAnswer(made.globalY(), 1)
    self.assertAnswer(made.hiResGlobalX(), 4.0)
    self.assertAnswer(made.hiResGlobalY(), 0.5)
    self.assertAnswer(made.pressure(), 0.25)
    self.assertAnswer(made.rotation(), 3.0)
    self.assertAnswer(made.z(), 1.5)
    self.assertAnswer(made.tangentialPressure(), -2.5)
    self.assertAnswer(made.xTilt(), 0.25)
    self.assertAnswer(made.yTilt(), 3.0)
    self.assertAnswer(made.button(), Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)

class TestQTabletEventOfQt(TestQTabletEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
