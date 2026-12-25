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

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleTextRemoveEvent(QObject(), 2, 'Hello World')
    self.other = QAccessibleTextRemoveEvent(QObject(), 3, 'abcdefgh')

  def test_text_removed(self) -> None:
    """What 'textRemoved' answers."""
    one, other = self.one, self.other
    #  QString QAccessibleTextRemoveEvent::textRemoved() const
    self.assertAnswer(one.textRemoved(), 'Hello World')
    self.assertAnswer(other.textRemoved(), 'abcdefgh')

  def test_change_position(self) -> None:
    """What 'changePosition' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTextRemoveEvent::changePosition() const
    self.assertAnswer(one.changePosition(), 2)
    self.assertAnswer(other.changePosition(), 3)

  def test_made(self) -> None:
    """What a new QAccessibleTextRemoveEvent answers."""
    #  QAccessibleTextRemoveEvent::QAccessibleTextRemoveEvent(QObject *obj,
    #      int position, const QString &text)
    obj3 = QObject()
    made = QAccessibleTextRemoveEvent(obj3, 2, 'Hello World')
    obj4 = QObject()
    made = QAccessibleTextRemoveEvent(obj4, 3, 'abcdefgh')
    self.assertAnswer(made.textRemoved(), 'abcdefgh')
    self.assertAnswer(made.changePosition(), 3)
    self.assertAnswer(made.cursorPosition(), 3)
