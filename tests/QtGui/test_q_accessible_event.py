"""
TestQAccessibleEvent asks each function of QAccessibleEvent what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessible, QAccessibleEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleEvent(CharonTest):
  """The functions of QAccessibleEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleEvent(QObject(), QAccessible.Event.SoundPlayed)
    self.other = QAccessibleEvent(QObject(), QAccessible.Event.InvalidEvent)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAccessible::Event QAccessibleEvent::type() const
    self.assertAnswer(one.type(), QAccessible.Event.SoundPlayed)
    self.assertAnswer(other.type(), QAccessible.Event.InvalidEvent)

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other = self.one, self.other
    #  QObject *QAccessibleEvent::object() const
    self.assertIs(type(one.object()), QObject)
    self.assertIs(type(other.object()), QObject)

  def test_unique_id(self) -> None:
    """What 'uniqueId' answers."""
    one, other = self.one, self.other
    #  QAccessible::Id QAccessibleEvent::uniqueId() const
    self.assertAnswer(one.uniqueId(), 0)
    self.assertAnswer(other.uniqueId(), 0)

  def test_child(self) -> None:
    """What 'child' answers."""
    one, other = self.one, self.other
    #  int QAccessibleEvent::child() const
    self.assertAnswer(one.child(), -1)
    self.assertAnswer(other.child(), -1)

  def test_accessible_interface(self) -> None:
    """What 'accessibleInterface' answers."""
    one, other = self.one, self.other
    #  QAccessibleInterface *QAccessibleEvent::accessibleInterface() const
    self.assertIsNone(one.accessibleInterface())
    self.assertIsNone(other.accessibleInterface())

  def test_set_child(self) -> None:
    """What 'setChild' answers."""
    one, other = self.one, self.other
    #  void QAccessibleEvent::setChild(int chld)
    one.setChild(2)
    self.assertAnswer(one.child(), 2)
    other.setChild(3)
    self.assertAnswer(other.child(), 3)

  def test_made(self) -> None:
    """What a new QAccessibleEvent answers."""
    #  QAccessibleEvent::QAccessibleEvent(QObject *obj, QAccessible::Event
    #      typ)
    obj3 = QObject()
    made = QAccessibleEvent(obj3, QAccessible.Event.SoundPlayed)
    obj4 = QObject()
    made = QAccessibleEvent(obj4, QAccessible.Event.InvalidEvent)
    self.assertAnswer(made.type(), QAccessible.Event.InvalidEvent)

class TestQAccessibleEventOfQt(TestQAccessibleEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
