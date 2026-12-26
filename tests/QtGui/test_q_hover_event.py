"""
TestQHoverEvent asks each function of QHoverEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QHoverEvent, QInputDevice
from cutienator.QtGui import QPointingDevice

from tests.charon_test import CharonTest


class TestQHoverEvent(CharonTest):
  """The functions of QHoverEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    self.other = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QHoverEvent *QHoverEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPoint QHoverEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(2, 2))
    self.assertAnswer(other.pos(), QPoint(2, 2))

  def test_pos_f(self) -> None:
    """What 'posF' answers."""
    one, other = self.one, self.other
    #  QPointF QHoverEvent::posF() const
    self.assertAnswer(one.posF(), QPointF(1.5, 2.0))
    self.assertAnswer(other.posF(), QPointF(1.5, 2.0))

  def test_is_update_event(self) -> None:
    """What 'isUpdateEvent' answers."""
    one, other = self.one, self.other
    #  bool QHoverEvent::isUpdateEvent() const
    self.assertAnswer(one.isUpdateEvent(), True)
    self.assertAnswer(other.isUpdateEvent(), True)

  def test_old_pos(self) -> None:
    """What 'oldPos' answers."""
    one, other = self.one, self.other
    #  QPoint QHoverEvent::oldPos() const
    self.assertAnswer(one.oldPos(), QPoint(3, 5))
    self.assertAnswer(other.oldPos(), QPoint(3, 5))

  def test_old_pos_f(self) -> None:
    """What 'oldPosF' answers."""
    one, other = self.one, self.other
    #  QPointF QHoverEvent::oldPosF() const
    self.assertAnswer(one.oldPosF(), QPointF(3.0, 4.5))
    self.assertAnswer(other.oldPosF(), QPointF(3.0, 4.5))

  def test_made(self) -> None:
    """What a new QHoverEvent answers."""
    one, other = self.one, self.other
    #  QHoverEvent::QHoverEvent(const QHoverEvent &a0)
    made = QHoverEvent(other)
    made = QHoverEvent(one)
    #  QHoverEvent::QHoverEvent(Type type, const QPointF &scenePos, const
    #      QPointF &globalPos, const QPointF &oldPos, Qt::KeyboardModifiers
    #      modifiers, const QPointingDevice *device)
    device = QPointingDevice()
    made = QHoverEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.KeyboardModifiers.ShiftModifier,
        device)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(made.oldPos(), QPoint(4, 1))
    self.assertAnswer(made.oldPosF(), QPointF(4.0, 0.5))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device2 = QPointingDevice()
    made = QHoverEvent(
        QEvent.Type.MaxUser,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        Qt.KeyboardModifiers.KeyboardModifierMask,
        device2)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.posF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.oldPos(), QPoint(2, -2))
    self.assertAnswer(made.oldPosF(), QPointF(1.5, -2.0))
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QHoverEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5))
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(made.oldPos(), QPoint(4, 1))
    self.assertAnswer(made.oldPosF(), QPointF(4.0, 0.5))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QHoverEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(made.oldPos(), QPoint(4, 1))
    self.assertAnswer(made.oldPosF(), QPointF(4.0, 0.5))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    #  QHoverEvent::QHoverEvent(Type type, const QPointF &pos, const QPointF
    #      &oldPos, Qt::KeyboardModifiers modifiers, const QPointingDevice
    #      *device)
    device3 = QPointingDevice()
    made = QHoverEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        Qt.KeyboardModifiers.ShiftModifier,
        device3)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(made.oldPos(), QPoint(-1, 3))
    self.assertAnswer(made.oldPosF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device4 = QPointingDevice()
    made = QHoverEvent(
        QEvent.Type.MaxUser,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.KeyboardModifiers.KeyboardModifierMask,
        device4)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.posF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.oldPos(), QPoint(4, 1))
    self.assertAnswer(made.oldPosF(), QPointF(4.0, 0.5))
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QHoverEvent(
        QEvent.Type.Timer, QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(made.oldPos(), QPoint(-1, 3))
    self.assertAnswer(made.oldPosF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QHoverEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(made.oldPos(), QPoint(-1, 3))
    self.assertAnswer(made.oldPosF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)

class TestQHoverEventOfQt(TestQHoverEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
