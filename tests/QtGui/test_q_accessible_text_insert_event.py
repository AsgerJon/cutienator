"""
TestQAccessibleTextInsertEvent asks each function of
QAccessibleTextInsertEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessibleTextInsertEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleTextInsertEvent(CharonTest):
  """The functions of QAccessibleTextInsertEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAccessibleTextInsertEvent answers."""
    #  QAccessibleTextInsertEvent::QAccessibleTextInsertEvent(QObject *obj,
    #      int position, const QString &text)
    obj3 = QObject()
    QAccessibleTextInsertEvent(obj3, 2, 'Hello World')
    obj4 = QObject()
    QAccessibleTextInsertEvent(obj4, 3, 'abcdefgh')
