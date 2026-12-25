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


  def test_made(self) -> None:
    """What a new QAccessibleTextCursorEvent answers."""
    #  QAccessibleTextCursorEvent::QAccessibleTextCursorEvent(QObject *obj,
    #      int cursorPos)
    obj3 = QObject()
    QAccessibleTextCursorEvent(obj3, 2)
    obj4 = QObject()
    QAccessibleTextCursorEvent(obj4, 3)
