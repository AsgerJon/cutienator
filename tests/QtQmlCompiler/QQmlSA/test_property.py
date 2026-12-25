"""
TestProperty asks each function of Property what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler.QQmlSA import Element, Property

from tests.charon_test import CharonTest


class TestProperty(CharonTest):
  """The functions of Property."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Property()
    self.other = Property()

  def test_type_name(self) -> None:
    """What 'typeName' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::Property::typeName() const
    self.assertAnswer(one.typeName(), '')
    self.assertAnswer(other.typeName(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Property::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_readonly(self) -> None:
    """What 'isReadonly' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Property::isReadonly() const
    self.assertAnswer(one.isReadonly(), True)
    self.assertAnswer(other.isReadonly(), True)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QQmlSA::Element QQmlSA::Property::type() const
    given = one.type()
    self.assertIs(type(given), Element)
    given = other.type()
    self.assertIs(type(given), Element)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const Property &lhs, const Property &rhs)
    self.assertAnswer(one == Property(), True)
    self.assertAnswer(other == Property(), True)
    self.assertAnswer(one == Property(), True)
    self.assertAnswer(other == Property(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const Property &lhs, const Property &rhs)
    self.assertAnswer(one != Property(), False)
    self.assertAnswer(other != Property(), False)
    self.assertAnswer(one != Property(), False)
    self.assertAnswer(other != Property(), False)

  def test_made(self) -> None:
    """What a new Property answers."""
    #  QQmlSA::Property::Property()
    made = Property()
    #  QQmlSA::Property::Property(const Property &a0)
    made = Property(Property())
    made = Property(Property())
