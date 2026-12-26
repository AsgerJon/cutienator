"""
TestQMouseEvent asks each function of QMouseEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QInputDevice, QMouseEvent
from cutienator.QtGui import QPointingDevice

from tests.charon_test import CharonTest


class TestQMouseEvent(CharonTest):
  """The functions of QMouseEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    self.other = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QMouseEvent *QMouseEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPoint QMouseEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(2, 2))
    self.assertAnswer(other.pos(), QPoint(3, 5))

  def test_global_pos(self) -> None:
    """What 'globalPos' answers."""
    one, other = self.one, self.other
    #  QPoint QMouseEvent::globalPos() const
    self.assertAnswer(one.globalPos(), QPoint(12, 12))
    self.assertAnswer(other.globalPos(), QPoint(13, 15))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int QMouseEvent::x() const
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(other.x(), 3)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QMouseEvent::y() const
    self.assertAnswer(one.y(), 2)
    self.assertAnswer(other.y(), 5)

  def test_global_x(self) -> None:
    """What 'globalX' answers."""
    one, other = self.one, self.other
    #  int QMouseEvent::globalX() const
    self.assertAnswer(one.globalX(), 12)
    self.assertAnswer(other.globalX(), 13)

  def test_global_y(self) -> None:
    """What 'globalY' answers."""
    one, other = self.one, self.other
    #  int QMouseEvent::globalY() const
    self.assertAnswer(one.globalY(), 12)
    self.assertAnswer(other.globalY(), 15)

  def test_local_pos(self) -> None:
    """What 'localPos' answers."""
    one, other = self.one, self.other
    #  QPointF QMouseEvent::localPos() const
    self.assertAnswer(one.localPos(), QPointF(1.5, 2.0))
    self.assertAnswer(other.localPos(), QPointF(3.0, 4.5))

  def test_window_pos(self) -> None:
    """What 'windowPos' answers."""
    one, other = self.one, self.other
    #  QPointF QMouseEvent::windowPos() const
    self.assertAnswer(one.windowPos(), QPointF(1.5, 2.0))
    self.assertAnswer(other.windowPos(), QPointF(3.0, 4.5))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPointF QMouseEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPointF(11.5, 12.0))
    self.assertAnswer(other.screenPos(), QPointF(13.0, 14.5))

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  Qt::MouseEventSource QMouseEvent::source() const
    self.assertAnswer(
        one.source(), Qt.MouseEventSource.MouseEventNotSynthesized)
    self.assertAnswer(
        other.source(), Qt.MouseEventSource.MouseEventNotSynthesized)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::MouseEventFlags QMouseEvent::flags() const
    self.assertAnswer(one.flags(), Qt.MouseEventFlags.NoMouseEventFlag)
    self.assertAnswer(other.flags(), Qt.MouseEventFlags.NoMouseEventFlag)

  def test_made(self) -> None:
    """What a new QMouseEvent answers."""
    one, other = self.one, self.other
    #  QMouseEvent::QMouseEvent(const QMouseEvent &a0)
    made = QMouseEvent(other)
    self.assertAnswer(made.pos(), QPoint(3, 5))
    self.assertAnswer(made.globalPos(), QPoint(13, 15))
    self.assertAnswer(made.x(), 3)
    self.assertAnswer(made.y(), 5)
    self.assertAnswer(made.globalX(), 13)
    self.assertAnswer(made.globalY(), 15)
    self.assertAnswer(made.localPos(), QPointF(3.0, 4.5))
    self.assertAnswer(made.windowPos(), QPointF(3.0, 4.5))
    self.assertAnswer(made.screenPos(), QPointF(13.0, 14.5))
    self.assertAnswer(made.buttons(), Qt.MouseButtons.NoButton)
    self.assertAnswer(made.position(), QPointF(3.0, 4.5))
    self.assertAnswer(made.scenePosition(), QPointF(3.0, 4.5))
    self.assertAnswer(made.globalPosition(), QPointF(13.0, 14.5))
    self.assertAnswer(made.isBeginEvent(), False)
    self.assertAnswer(made.isEndEvent(), True)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.MouseButtonRelease)
    made = QMouseEvent(one)
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos,
    #      Qt::MouseButton button, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, const QPointingDevice *device)
    device = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        device)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device2 = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.MaxUser,
        QPointF(-0.75, 3.25),
        Qt.MouseButton.MouseButtonMask,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        device2)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.x(), -1)
    self.assertAnswer(made.y(), 3)
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.button(), Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos, const
    #      QPointF &globalPos, Qt::MouseButton button, Qt::MouseButtons
    #      buttons, Qt::KeyboardModifiers modifiers, const QPointingDevice
    #      *device)
    device3 = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        device3)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.globalPos(), QPoint(-1, 3))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.globalX(), -1)
    self.assertAnswer(made.globalY(), 3)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.screenPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device4 = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.MaxUser,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.MouseButton.MouseButtonMask,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        device4)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(4, 1))
    self.assertAnswer(made.x(), -1)
    self.assertAnswer(made.y(), 3)
    self.assertAnswer(made.globalX(), 4)
    self.assertAnswer(made.globalY(), 1)
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.screenPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.button(), Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.globalPos(), QPoint(-1, 3))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.globalX(), -1)
    self.assertAnswer(made.globalY(), 3)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.screenPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos, const
    #      QPointF &scenePos, const QPointF &globalPos, Qt::MouseButton
    #      button, Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers,
    #      const QPointingDevice *device)
    device5 = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        device5)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.globalPos(), QPoint(4, 1))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.globalX(), 4)
    self.assertAnswer(made.globalY(), 1)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.screenPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device6 = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.MaxUser,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        Qt.MouseButton.MouseButtonMask,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        device6)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(2, -2))
    self.assertAnswer(made.x(), -1)
    self.assertAnswer(made.y(), 3)
    self.assertAnswer(made.globalX(), 2)
    self.assertAnswer(made.globalY(), -2)
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.screenPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.button(), Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.globalPos(), QPoint(4, 1))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.globalX(), 4)
    self.assertAnswer(made.globalY(), 1)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.screenPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos, const
    #      QPointF &scenePos, const QPointF &globalPos, Qt::MouseButton
    #      button, Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers,
    #      Qt::MouseEventSource source, const QPointingDevice *device)
    device7 = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.MouseEventSource.MouseEventSynthesizedBySystem,
        device7)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.globalPos(), QPoint(4, 1))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.globalX(), 4)
    self.assertAnswer(made.globalY(), 1)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.screenPos(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.source(), Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device8 = QPointingDevice()
    made = QMouseEvent(
        QEvent.Type.MaxUser,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        Qt.MouseButton.MouseButtonMask,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        Qt.MouseEventSource.MouseEventSynthesizedByApplication,
        device8)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(2, -2))
    self.assertAnswer(made.x(), -1)
    self.assertAnswer(made.y(), 3)
    self.assertAnswer(made.globalX(), 2)
    self.assertAnswer(made.globalY(), -2)
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.screenPos(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.source(),
        Qt.MouseEventSource.MouseEventSynthesizedByApplication)
    self.assertAnswer(made.button(), Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QMouseEvent(
        QEvent.Type.Timer,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.globalPos(), QPoint(4, 1))
    self.assertAnswer(made.y(), -2)
    self.assertAnswer(made.globalX(), 4)
    self.assertAnswer(made.globalY(), 1)
    self.assertAnswer(made.localPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.windowPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.screenPos(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.source(), Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)

class TestQMouseEventOfQt(TestQMouseEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
