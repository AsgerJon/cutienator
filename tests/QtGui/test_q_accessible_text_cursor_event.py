"""
TestQAccessibleTextCursorEvent asks each function of
QAccessibleTextCursorEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessibleTextCursorEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleTextCursorEvent(CharonTest):
  """The functions of QAccessibleTextCursorEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleTextCursorEvent(QObject(), 2)
    self.other = QAccessibleTextCursorEvent(QObject(), 3)

  def test_cursor_position(self) -> None:
    """What 'cursorPosition' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTextCursorEvent::cursorPosition() const
    self.assertAnswer(one.cursorPosition(), 2)
    self.assertAnswer(other.cursorPosition(), 3)

  def test_set_cursor_position(self) -> None:
    """What 'setCursorPosition' answers."""
    one, other = self.one, self.other
    #  void QAccessibleTextCursorEvent::setCursorPosition(int position)
    one.setCursorPosition(2)
    other.setCursorPosition(3)

  def test_made(self) -> None:
    """What a new QAccessibleTextCursorEvent answers."""
    #  QAccessibleTextCursorEvent::QAccessibleTextCursorEvent(QObject *obj,
    #      int cursorPos)
    obj3 = QObject()
    made = QAccessibleTextCursorEvent(obj3, 2)
    obj4 = QObject()
    made = QAccessibleTextCursorEvent(obj4, 3)
    self.assertAnswer(made.cursorPosition(), 3)
