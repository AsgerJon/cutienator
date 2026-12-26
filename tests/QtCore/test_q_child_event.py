"""
TestQChildEvent asks each function of QChildEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChildEvent, QEvent, QObject

from tests.charon_test import CharonTest


class TestQChildEvent(CharonTest):
  """The functions of QChildEvent."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChildEvent(QEvent.Type.ChildAdded, QObject())
    self.other = QChildEvent(QEvent.Type.ChildAdded, QObject())

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QChildEvent *QChildEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_child(self) -> None:
    """What 'child' answers."""
    one, other = self.one, self.other
    #  QObject *QChildEvent::child() const
    self.assertIs(type(one.child()), QObject)
    self.assertIs(type(other.child()), QObject)

  def test_added(self) -> None:
    """What 'added' answers."""
    one, other = self.one, self.other
    #  bool QChildEvent::added() const
    self.assertAnswer(one.added(), True)
    self.assertAnswer(other.added(), True)

  def test_polished(self) -> None:
    """What 'polished' answers."""
    one, other = self.one, self.other
    #  bool QChildEvent::polished() const
    self.assertAnswer(one.polished(), False)
    self.assertAnswer(other.polished(), False)

  def test_removed(self) -> None:
    """What 'removed' answers."""
    one, other = self.one, self.other
    #  bool QChildEvent::removed() const
    self.assertAnswer(one.removed(), False)
    self.assertAnswer(other.removed(), False)

  def test_made(self) -> None:
    """What a new QChildEvent answers."""
    one, other = self.one, self.other
    #  QChildEvent::QChildEvent(const QChildEvent &a0)
    made = QChildEvent(other)
    made = QChildEvent(one)
    #  QChildEvent::QChildEvent(Type type, QObject *child)
    child3 = QObject()
    made = QChildEvent(QEvent.Type.Timer, child3)
    self.assertAnswer(made.added(), False)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    child4 = QObject()
    made = QChildEvent(QEvent.Type.MaxUser, child4)
    self.assertAnswer(made.added(), False)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)

class TestQChildEventOfQt(TestQChildEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
