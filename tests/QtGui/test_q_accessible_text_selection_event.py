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

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleTextSelectionEvent(QObject(), 2, 3)
    self.other = QAccessibleTextSelectionEvent(QObject(), 3, 5)

  def test_selection_start(self) -> None:
    """What 'selectionStart' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTextSelectionEvent::selectionStart() const
    self.assertAnswer(one.selectionStart(), 2)
    self.assertAnswer(other.selectionStart(), 3)

  def test_selection_end(self) -> None:
    """What 'selectionEnd' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTextSelectionEvent::selectionEnd() const
    self.assertAnswer(one.selectionEnd(), 3)
    self.assertAnswer(other.selectionEnd(), 5)

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QAccessibleTextSelectionEvent::setSelection(int start, int end)
    one.setSelection(2, 3)
    other.setSelection(3, 5)

  def test_made(self) -> None:
    """What a new QAccessibleTextSelectionEvent answers."""
    #  QAccessibleTextSelectionEvent::QAccessibleTextSelectionEvent(QObject
    #      *obj, int start, int end)
    obj3 = QObject()
    made = QAccessibleTextSelectionEvent(obj3, 2, 3)
    obj4 = QObject()
    made = QAccessibleTextSelectionEvent(obj4, 3, 5)
    self.assertAnswer(made.selectionStart(), 3)
    self.assertAnswer(made.selectionEnd(), 5)
    self.assertAnswer(made.cursorPosition(), 5)
