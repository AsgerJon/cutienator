"""
TestQAccessibleTextSelectionEvent asks each function of
QAccessibleTextSelectionEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessibleTextSelectionEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleTextSelectionEvent(CharonTest):
  """The functions of QAccessibleTextSelectionEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAccessibleTextSelectionEvent answers."""
    #  QAccessibleTextSelectionEvent::QAccessibleTextSelectionEvent(QObject
    #      *obj, int start, int end)
    obj3 = QObject()
    QAccessibleTextSelectionEvent(obj3, 2, 3)
    obj4 = QObject()
    QAccessibleTextSelectionEvent(obj4, 3, 5)
