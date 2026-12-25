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
        QContextMenuEvent.Reason.Keyboard,
        QPoint(3, -4),
        QPoint(-7, 5),
        Qt.KeyboardModifiers.ShiftModifier)
    self.other = QContextMenuEvent(
        QContextMenuEvent.Reason.Other, QPoint(-7, 5))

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
    self.assertAnswer(one.x(), 3)
    self.assertAnswer(other.x(), -7)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QContextMenuEvent::y() const
    self.assertAnswer(one.y(), -4)
    self.assertAnswer(other.y(), 5)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  const QPoint &QContextMenuEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(3, -4))
    self.assertAnswer(other.pos(), QPoint(-7, 5))

  def test_reason(self) -> None:
    """What 'reason' answers."""
    one, other = self.one, self.other
    #  Reason QContextMenuEvent::reason() const
    self.assertAnswer(one.reason(), QContextMenuEvent.Reason.Keyboard)
    self.assertAnswer(other.reason(), QContextMenuEvent.Reason.Other)

  def test_made(self) -> None:
    """What a new QContextMenuEvent answers."""
    #  QContextMenuEvent::QContextMenuEvent(Reason reason, const QPoint &pos,
    #      const QPoint &globalPos, Qt::KeyboardModifiers modifiers)
    made = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard,
        QPoint(3, -4),
        QPoint(-7, 5),
        Qt.KeyboardModifiers.ShiftModifier)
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
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.NoModifier)
    #  QContextMenuEvent::QContextMenuEvent(Reason reason, const QPoint &pos)
    made = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(3, -4))
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Keyboard)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.NoModifier)
    made = QContextMenuEvent(QContextMenuEvent.Reason.Other, QPoint(-7, 5))
    self.assertAnswer(made.x(), -7)
    self.assertAnswer(made.y(), 5)
    self.assertAnswer(made.pos(), QPoint(-7, 5))
    self.assertAnswer(made.reason(), QContextMenuEvent.Reason.Other)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Keyboard)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.NoModifier)
