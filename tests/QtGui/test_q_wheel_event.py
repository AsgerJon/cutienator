"""
TestQWheelEvent asks each function of QWheelEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QInputDevice, QPointingDevice
from cutienator.QtGui import QWheelEvent

from tests.charon_test import CharonTest


class TestQWheelEvent(CharonTest):
  """The functions of QWheelEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    self.other = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QWheelEvent *QWheelEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pixel_delta(self) -> None:
    """What 'pixelDelta' answers."""
    one, other = self.one, self.other
    #  QPoint QWheelEvent::pixelDelta() const
    self.assertAnswer(one.pixelDelta(), QPoint(0, 0))
    self.assertAnswer(other.pixelDelta(), QPoint(0, 0))

  def test_angle_delta(self) -> None:
    """What 'angleDelta' answers."""
    one, other = self.one, self.other
    #  QPoint QWheelEvent::angleDelta() const
    self.assertAnswer(one.angleDelta(), QPoint(0, 120))
    self.assertAnswer(other.angleDelta(), QPoint(0, -240))

  def test_phase(self) -> None:
    """What 'phase' answers."""
    one, other = self.one, self.other
    #  Qt::ScrollPhase QWheelEvent::phase() const
    self.assertAnswer(one.phase(), Qt.ScrollPhase.NoScrollPhase)
    self.assertAnswer(other.phase(), Qt.ScrollPhase.NoScrollPhase)

  def test_inverted(self) -> None:
    """What 'inverted' answers."""
    one, other = self.one, self.other
    #  bool QWheelEvent::inverted() const
    self.assertAnswer(one.inverted(), False)
    self.assertAnswer(other.inverted(), False)

  def test_is_inverted(self) -> None:
    """What 'isInverted' answers."""
    one, other = self.one, self.other
    #  bool QWheelEvent::isInverted() const
    self.assertAnswer(one.isInverted(), False)
    self.assertAnswer(other.isInverted(), False)

  def test_has_pixel_delta(self) -> None:
    """What 'hasPixelDelta' answers."""
    one, other = self.one, self.other
    #  bool QWheelEvent::hasPixelDelta() const
    self.assertAnswer(one.hasPixelDelta(), False)
    self.assertAnswer(other.hasPixelDelta(), False)

  def test_is_begin_event(self) -> None:
    """What 'isBeginEvent' answers."""
    one, other = self.one, self.other
    #  bool QWheelEvent::isBeginEvent() const
    self.assertAnswer(one.isBeginEvent(), False)
    self.assertAnswer(other.isBeginEvent(), False)

  def test_is_update_event(self) -> None:
    """What 'isUpdateEvent' answers."""
    one, other = self.one, self.other
    #  bool QWheelEvent::isUpdateEvent() const
    self.assertAnswer(one.isUpdateEvent(), False)
    self.assertAnswer(other.isUpdateEvent(), False)

  def test_is_end_event(self) -> None:
    """What 'isEndEvent' answers."""
    one, other = self.one, self.other
    #  bool QWheelEvent::isEndEvent() const
    self.assertAnswer(one.isEndEvent(), False)
    self.assertAnswer(other.isEndEvent(), False)

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  Qt::MouseEventSource QWheelEvent::source() const
    self.assertAnswer(
        one.source(), Qt.MouseEventSource.MouseEventNotSynthesized)
    self.assertAnswer(
        other.source(), Qt.MouseEventSource.MouseEventNotSynthesized)

  def test_made(self) -> None:
    """What a new QWheelEvent answers."""
    one, other = self.one, self.other
    #  QWheelEvent::QWheelEvent(const QWheelEvent &a0)
    made = QWheelEvent(other)
    self.assertAnswer(made.angleDelta(), QPoint(0, -240))
    self.assertAnswer(made.position(), QPointF(3.0, 4.5))
    self.assertAnswer(made.scenePosition(), QPointF(3.0, 4.5))
    self.assertAnswer(made.globalPosition(), QPointF(13.0, 14.5))
    made = QWheelEvent(one)
    #  QWheelEvent::QWheelEvent(const QPointF &pos, const QPointF &globalPos,
    #      QPoint pixelDelta, QPoint angleDelta, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Qt::ScrollPhase phase, bool
    #      inverted, Qt::MouseEventSource source, const QPointingDevice
    #      *device)
    device = QPointingDevice()
    made = QWheelEvent(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPoint(3, -4),
        QPoint(-7, 5),
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.ScrollPhase.ScrollBegin,
        True,
        Qt.MouseEventSource.MouseEventSynthesizedBySystem,
        device)
    self.assertAnswer(made.pixelDelta(), QPoint(3, -4))
    self.assertAnswer(made.angleDelta(), QPoint(-7, 5))
    self.assertAnswer(made.phase(), Qt.ScrollPhase.ScrollBegin)
    self.assertAnswer(made.inverted(), True)
    self.assertAnswer(made.isInverted(), True)
    self.assertAnswer(made.hasPixelDelta(), True)
    self.assertAnswer(made.isBeginEvent(), True)
    self.assertAnswer(
        made.source(), Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.LeftButton)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    device2 = QPointingDevice()
    made = QWheelEvent(
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPoint(-7, 5),
        QPoint(12, 9),
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        Qt.ScrollPhase.ScrollMomentum,
        False,
        Qt.MouseEventSource.MouseEventSynthesizedByApplication,
        device2)
    self.assertAnswer(made.pixelDelta(), QPoint(-7, 5))
    self.assertAnswer(made.angleDelta(), QPoint(12, 9))
    self.assertAnswer(made.phase(), Qt.ScrollPhase.ScrollMomentum)
    self.assertAnswer(made.hasPixelDelta(), True)
    self.assertAnswer(made.isUpdateEvent(), True)
    self.assertAnswer(
        made.source(),
        Qt.MouseEventSource.MouseEventSynthesizedByApplication)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    made = QWheelEvent(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPoint(3, -4),
        QPoint(-7, 5),
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.ScrollPhase.ScrollBegin,
        True)
    self.assertAnswer(made.pixelDelta(), QPoint(3, -4))
    self.assertAnswer(made.angleDelta(), QPoint(-7, 5))
    self.assertAnswer(made.phase(), Qt.ScrollPhase.ScrollBegin)
    self.assertAnswer(made.inverted(), True)
    self.assertAnswer(made.isInverted(), True)
    self.assertAnswer(made.hasPixelDelta(), True)
    self.assertAnswer(made.isBeginEvent(), True)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.LeftButton)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    made = QWheelEvent(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPoint(3, -4),
        QPoint(-7, 5),
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.ScrollPhase.ScrollBegin,
        True,
        Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    self.assertAnswer(made.pixelDelta(), QPoint(3, -4))
    self.assertAnswer(made.angleDelta(), QPoint(-7, 5))
    self.assertAnswer(made.phase(), Qt.ScrollPhase.ScrollBegin)
    self.assertAnswer(made.inverted(), True)
    self.assertAnswer(made.isInverted(), True)
    self.assertAnswer(made.hasPixelDelta(), True)
    self.assertAnswer(made.isBeginEvent(), True)
    self.assertAnswer(
        made.source(), Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    self.assertAnswer(made.buttons(), Qt.MouseButtons.LeftButton)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.scenePosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.globalPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)

class TestQWheelEventOfQt(TestQWheelEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
