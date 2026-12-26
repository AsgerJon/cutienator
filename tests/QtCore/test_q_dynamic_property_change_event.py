"""
TestQDynamicPropertyChangeEvent asks each function of
QDynamicPropertyChangeEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QDynamicPropertyChangeEvent

from tests.charon_test import CharonTest


class TestQDynamicPropertyChangeEvent(CharonTest):
  """The functions of QDynamicPropertyChangeEvent."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDynamicPropertyChangeEvent(QByteArray(b'Hello World'))
    self.other = QDynamicPropertyChangeEvent(QByteArray(b'abcdefgh'))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QDynamicPropertyChangeEvent *QDynamicPropertyChangeEvent::clone()
    #      const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_property_name(self) -> None:
    """What 'propertyName' answers."""
    one, other = self.one, self.other
    #  QByteArray QDynamicPropertyChangeEvent::propertyName() const
    self.assertAnswer(one.propertyName(), QByteArray(b'Hello World'))
    self.assertAnswer(other.propertyName(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QDynamicPropertyChangeEvent answers."""
    one, other = self.one, self.other
    #  QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const
    #      QDynamicPropertyChangeEvent &a0)
    made = QDynamicPropertyChangeEvent(other)
    self.assertAnswer(made.propertyName(), QByteArray(b'abcdefgh'))
    made = QDynamicPropertyChangeEvent(one)
    #  QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const
    #      QByteArray &name)
    made = QDynamicPropertyChangeEvent(QByteArray(b'Hello World'))
    made = QDynamicPropertyChangeEvent(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.propertyName(), QByteArray(b'abcdefgh'))

class TestQDynamicPropertyChangeEventOfQt(TestQDynamicPropertyChangeEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
