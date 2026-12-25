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

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleTextInsertEvent(QObject(), 2, 'Hello World')
    self.other = QAccessibleTextInsertEvent(QObject(), 3, 'abcdefgh')

  def test_text_inserted(self) -> None:
    """What 'textInserted' answers."""
    one, other = self.one, self.other
    #  QString QAccessibleTextInsertEvent::textInserted() const
    self.assertAnswer(one.textInserted(), 'Hello World')
    self.assertAnswer(other.textInserted(), 'abcdefgh')

  def test_change_position(self) -> None:
    """What 'changePosition' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTextInsertEvent::changePosition() const
    self.assertAnswer(one.changePosition(), 2)
    self.assertAnswer(other.changePosition(), 3)

  def test_made(self) -> None:
    """What a new QAccessibleTextInsertEvent answers."""
    #  QAccessibleTextInsertEvent::QAccessibleTextInsertEvent(QObject *obj,
    #      int position, const QString &text)
    obj3 = QObject()
    made = QAccessibleTextInsertEvent(obj3, 2, 'Hello World')
    obj4 = QObject()
    made = QAccessibleTextInsertEvent(obj4, 3, 'abcdefgh')
    self.assertAnswer(made.textInserted(), 'abcdefgh')
    self.assertAnswer(made.changePosition(), 3)
    self.assertAnswer(made.cursorPosition(), 11)
