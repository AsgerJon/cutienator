"""
TestQAccessibleTextRemoveEvent asks each function of
QAccessibleTextRemoveEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessibleTextRemoveEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleTextRemoveEvent(CharonTest):
  """The functions of QAccessibleTextRemoveEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAccessibleTextRemoveEvent answers."""
    #  QAccessibleTextRemoveEvent::QAccessibleTextRemoveEvent(QObject *obj,
    #      int position, const QString &text)
    obj3 = QObject()
    QAccessibleTextRemoveEvent(obj3, 2, 'Hello World')
    obj4 = QObject()
    QAccessibleTextRemoveEvent(obj4, 3, 'abcdefgh')
