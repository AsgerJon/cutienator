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

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleTextUpdateEvent(
        QObject(), 2, 'Hello World', 'abcdefgh')
    self.other = QAccessibleTextUpdateEvent(
        QObject(), 3, 'abcdefgh', 'x=1; y=2')

  def test_text_removed(self) -> None:
    """What 'textRemoved' answers."""
    one, other = self.one, self.other
    #  QString QAccessibleTextUpdateEvent::textRemoved() const
    self.assertAnswer(one.textRemoved(), 'Hello World')
    self.assertAnswer(other.textRemoved(), 'abcdefgh')

  def test_text_inserted(self) -> None:
    """What 'textInserted' answers."""
    one, other = self.one, self.other
    #  QString QAccessibleTextUpdateEvent::textInserted() const
    self.assertAnswer(one.textInserted(), 'abcdefgh')
    self.assertAnswer(other.textInserted(), 'x=1; y=2')

  def test_change_position(self) -> None:
    """What 'changePosition' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTextUpdateEvent::changePosition() const
    self.assertAnswer(one.changePosition(), 2)
    self.assertAnswer(other.changePosition(), 3)

  def test_made(self) -> None:
    """What a new QAccessibleTextUpdateEvent answers."""
    #  QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(QObject *obj,
    #      int position, const QString &oldText, const QString &text)
    obj3 = QObject()
    made = QAccessibleTextUpdateEvent(obj3, 2, 'Hello World', 'abcdefgh')
    obj4 = QObject()
    made = QAccessibleTextUpdateEvent(obj4, 3, 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.textRemoved(), 'abcdefgh')
    self.assertAnswer(made.textInserted(), 'x=1; y=2')
    self.assertAnswer(made.changePosition(), 3)
    self.assertAnswer(made.cursorPosition(), 11)
