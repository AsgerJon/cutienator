"""
TestQContextMenuEvent asks each function of QContextMenuEvent what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, Qt
from cutienator.QtGui import QContextMenuEvent, QGuiApplication, QInputDevice

from tests.charon_test import CharonTest


class TestQContextMenuEvent(CharonTest):
  """The functions of QContextMenuEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    self.other = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QContextMenuEvent *QContextMenuEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int QContextMenuEvent::x() const
    self.assertAnswer(one.x(), 4)
    self.assertAnswer(other.x(), 4)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QContextMenuEvent::y() const
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(other.y(), 3)

  def test_global_x(self) -> None:
    """What 'globalX' answers."""
    one, other = self.one, self.other
    #  int QContextMenuEvent::globalX() const
    self.assertAnswer(one.globalX(), 14)
    self.assertAnswer(other.globalX(), 14)

  def test_global_y(self) -> None:
    """What 'globalY' answers."""
    one, other = self.one, self.other
    #  int QContextMenuEvent::globalY() const
    self.assertAnswer(one.globalY(), 13)
    self.assertAnswer(other.globalY(), 13)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  const QPoint &QContextMenuEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(4, 3))
    self.assertAnswer(other.pos(), QPoint(4, 3))

  def test_global_pos(self) -> None:
    """What 'globalPos' answers."""
    one, other = self.one, self.other
    #  const QPoint &QContextMenuEvent::globalPos() const
    self.assertAnswer(one.globalPos(), QPoint(14, 13))
    self.assertAnswer(other.globalPos(), QPoint(14, 13))

  def test_reason(self) -> None:
    """What 'reason' answers."""
    one, other = self.one, self.other
    #  Reason QContextMenuEvent::reason() const
    self.assertAnswer(one.reason(), QContextMenuEvent.Reason.Keyboard)
    self.assertAnswer(other.reason(), QContextMenuEvent.Reason.Keyboard)

  def test_made(self) -> None:
    """What a new QContextMenuEvent answers."""
    one, other = self.one, self.other
    #  QContextMenuEvent::QContextMenuEvent(const QContextMenuEvent &a0)
    made = QContextMenuEvent(other)
    made = QContextMenuEvent(one)
    #  QContextMenuEvent::QContextMenuEvent(Reason reason, const QPoint &pos,
    #      const QPoint &globalPos, Qt::KeyboardModifiers modifiers)
    made = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard,
        QPoint(3, -4),
        QPoint(-7, 5),
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.x(), 3)
    self.assertAnswer(made.y(), -4)
    self.assertAnswer(made.globalX(), -7)
    self.assertAnswer(made.globalY(), 5)
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.globalPos(), QPoint(-7, 5))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    made = QContextMenuEvent(
        QContextMenuEvent.Reason.Other,
        QPoint(-7, 5),
        QPoint(12, 9),
        Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.x(), -7)
    self.assertAnswer(made.y(), 5)
    self.assertAnswer(made.globalX(), 12)
    self.assertAnswer(made.globalY(), 9)
    self.assertAnswer(made.pos(), QPoint(-7, 5))
    self.assertAnswer(made.globalPos(), QPoint(12, 9))
    self.assertAnswer(made.reason(), QContextMenuEvent.Reason.Other)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    made = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(3, -4), QPoint(-7, 5))
    self.assertAnswer(made.x(), 3)
    self.assertAnswer(made.y(), -4)
    self.assertAnswer(made.globalX(), -7)
    self.assertAnswer(made.globalY(), 5)
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.globalPos(), QPoint(-7, 5))
    #  QContextMenuEvent::QContextMenuEvent(Reason reason, const QPoint &pos)
    made = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(3, -4))
    self.assertAnswer(made.x(), 3)
    self.assertAnswer(made.y(), -4)
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Keyboard)
    made = QContextMenuEvent(QContextMenuEvent.Reason.Other, QPoint(-7, 5))
    self.assertAnswer(made.x(), -7)
    self.assertAnswer(made.y(), 5)
    self.assertAnswer(made.pos(), QPoint(-7, 5))
    self.assertAnswer(made.reason(), QContextMenuEvent.Reason.Other)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Keyboard)

class TestQContextMenuEventOfQt(TestQContextMenuEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
