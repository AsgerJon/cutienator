"""
TestQAccessibleTextUpdateEvent asks each function of
QAccessibleTextUpdateEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessibleTextUpdateEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleTextUpdateEvent(CharonTest):
  """The functions of QAccessibleTextUpdateEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAccessibleTextUpdateEvent answers."""
    #  QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(QObject *obj,
    #      int position, const QString &oldText, const QString &text)
    obj3 = QObject()
    QAccessibleTextUpdateEvent(obj3, 2, 'Hello World', 'abcdefgh')
    obj4 = QObject()
    QAccessibleTextUpdateEvent(obj4, 3, 'abcdefgh', 'x=1; y=2')
