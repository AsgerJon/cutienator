"""
TestQActionEvent asks each function of QActionEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QAction, QActionEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQActionEvent(CharonTest):
  """The functions of QActionEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    self.other = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QActionEvent *QActionEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_action(self) -> None:
    """What 'action' answers."""
    one, other = self.one, self.other
    #  QAction *QActionEvent::action() const
    self.assertIs(type(one.action()), QAction)
    self.assertIs(type(other.action()), QAction)

  def test_before(self) -> None:
    """What 'before' answers."""
    one, other = self.one, self.other
    #  QAction *QActionEvent::before() const
    self.assertIsNone(one.before())
    self.assertIsNone(other.before())

  def test_made(self) -> None:
    """What a new QActionEvent answers."""
    one, other = self.one, self.other
    #  QActionEvent::QActionEvent(const QActionEvent &a0)
    made = QActionEvent(other)
    made = QActionEvent(one)
    #  QActionEvent::QActionEvent(int type, QAction *action, QAction *before)
    action3 = QAction('Hello World')
    before = QAction('Hello World')
    made = QActionEvent(2, action3, before)
    self.assertAnswer(made.type(), QEvent.Type.MouseButtonPress)
    action4 = QAction('abcdefgh')
    before2 = QAction('abcdefgh')
    made = QActionEvent(3, action4, before2)
    self.assertAnswer(made.type(), QEvent.Type.MouseButtonRelease)
    action5 = QAction('Hello World')
    made = QActionEvent(2, action5)
    self.assertAnswer(made.type(), QEvent.Type.MouseButtonPress)

class TestQActionEventOfQt(TestQActionEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
