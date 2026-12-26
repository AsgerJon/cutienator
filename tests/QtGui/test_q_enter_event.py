"""
TestQEnterEvent asks each function of QEnterEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF
from cutienator.QtGui import QEnterEvent, QGuiApplication, QInputDevice
from cutienator.QtGui import QPointingDevice

from tests.charon_test import CharonTest


class TestQEnterEvent(CharonTest):
  """The functions of QEnterEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEnterEvent(
        QPointF(1.5, 2.0), QPointF(1.5, 2.0), QPointF(11.5, 12.0))
    self.other = QEnterEvent(
        QPointF(3.0, 4.5), QPointF(3.0, 4.5), QPointF(13.0, 14.5))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QEnterEvent *QEnterEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPoint QEnterEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(2, 2))
    self.assertAnswer(other.pos(), QPoint(3, 5))

  def test_global_pos(self) -> None:
    """What 'globalPos' answers."""
    one, other = self.one, self.other
    #  QPoint QEnterEvent::globalPos() const
    self.assertAnswer(one.globalPos(), QPoint(12, 12))
    self.assertAnswer(other.globalPos(), QPoint(13, 15))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int QEnterEvent::x() const
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(other.x(), 3)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QEnterEvent::y() const
    self.assertAnswer(one.y(), 2)
    self.assertAnswer(other.y(), 5)

  def test_global_x(self) -> None:
    """What 'globalX' answers."""
    one, other = self.one, self.other
    #  int QEnterEvent::globalX() const
    self.assertAnswer(one.globalX(), 12)
    self.assertAnswer(other.globalX(), 13)

  def test_global_y(self) -> None:
    """What 'globalY' answers."""
    one, other = self.one, self.other
    #  int QEnterEvent::globalY() const
    self.assertAnswer(one.globalY(), 12)
    self.assertAnswer(other.globalY(), 15)

  def test_local_pos(self) -> None:
    """What 'localPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEnterEvent::localPos() const
    self.assertAnswer(one.localPos(), QPointF(1.5, 2.0))
    self.assertAnswer(other.localPos(), QPointF(3.0, 4.5))

  def test_window_pos(self) -> None:
    """What 'windowPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEnterEvent::windowPos() const
    self.assertAnswer(one.windowPos(), QPointF(1.5, 2.0))
    self.assertAnswer(other.windowPos(), QPointF(3.0, 4.5))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPointF QEnterEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPointF(11.5, 12.0))
    self.assertAnswer(other.screenPos(), QPointF(13.0, 14.5))

  def test_made(self) -> None:
    """What a new QEnterEvent answers."""
    one, other = self.one, self.other
    #  QEnterEvent::QEnterEvent(const QEnterEvent &a0)
    made = QEnterEvent(other)
    self.assertAnswer(made.pos(), QPoint(3, 5))
    self.assertAnswer(made.globalPos(), QPoint(13, 15))
    self.assertAnswer(made.x(), 3)
    self.assertAnswer(made.y(), 5)
    self.assertAnswer(made.globalX(), 13)
    self.assertAnswer(made.globalY(), 15)
    self.assertAnswer(made.localPos(), QPointF(3.0, 4.5))
    self.assertAnswer(made.windowPos(), QPointF(3.0, 4.5))
    self.assertAnswer(made.screenPos(), QPointF(13.0, 14.5))
    self.assertAnswer(made.position(), QPointF(3.0, 4.5))
    self.assertAnswer(made.scenePosition(), QPointF(3.0, 4.5))
    self.assertAnswer(made.globalPosition(), QPointF(13.0, 14.5))
    made = QEnterEvent(one)
    #  QEnterEvent::QEnterEvent(const QPointF &localPos, const QPointF
    #      &scenePos, const QPointF &globalPos, const QPointingDevice
    #      *device)
    device = QPointingDevice()
    made = QEnterEvent(
        QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5), device)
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
    device2 = QPointingDevice()
    made = QEnterEvent(
        QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0), device2)
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.globalPos(), QPoint(2, -2))
    self.assertAnswer(made.x(), -1)
    self.assertAnswer(made.y(), 3)
    self.assertAnswer(made.globalX(), 2)
    self.assertAnswer(made.globalY(), -2)
    self.assertAnswer(made.localPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.windowPos(), QPointF(4.0, 0.5))
    self.assertAnswer(made.screenPos(), QPointF(1.5, -2.0))
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.scenePosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.globalPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    made = QEnterEvent(
        QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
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

class TestQEnterEventOfQt(TestQEnterEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
