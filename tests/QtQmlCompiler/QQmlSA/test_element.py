"""
TestElement asks each function of Element what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler.QQmlSA import Element, Property

from tests.charon_test import CharonTest


class TestElement(CharonTest):
  """The functions of Element."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Element()
    self.other = Element()

  def test_inherits(self) -> None:
    """What 'inherits' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Element::inherits(const Element &a0) const
    self.assertAnswer(one.inherits(Element()), False)
    self.assertAnswer(other.inherits(Element()), False)
    self.assertAnswer(one.inherits(Element()), False)
    self.assertAnswer(other.inherits(Element()), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Element::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_has_property(self) -> None:
    """What 'hasProperty' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Element::hasProperty(const QString &propertyName) const
    self.assertAnswer(one.hasProperty('Hello World'), False)
    self.assertAnswer(other.hasProperty('abcdefgh'), False)
    self.assertAnswer(one.hasProperty('x=1; y=2'), False)
    self.assertAnswer(other.hasProperty('Hello World'), False)

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  Property QQmlSA::Element::property(const QString &propertyName) const
    given = one.property('Hello World')
    self.assertIs(type(given), Property)
    given = other.property('abcdefgh')
    self.assertIs(type(given), Property)

  def test_is_property_required(self) -> None:
    """What 'isPropertyRequired' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Element::isPropertyRequired(const QString &propertyName)
    #      const
    self.assertAnswer(one.isPropertyRequired('Hello World'), False)
    self.assertAnswer(other.isPropertyRequired('abcdefgh'), False)
    self.assertAnswer(one.isPropertyRequired('x=1; y=2'), False)
    self.assertAnswer(other.isPropertyRequired('Hello World'), False)

  def test_default_property_name(self) -> None:
    """What 'defaultPropertyName' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::Element::defaultPropertyName() const
    self.assertAnswer(one.defaultPropertyName(), '')
    self.assertAnswer(other.defaultPropertyName(), '')

  def test_has_method(self) -> None:
    """What 'hasMethod' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Element::hasMethod(const QString &methodName) const
    self.assertAnswer(one.hasMethod('Hello World'), False)
    self.assertAnswer(other.hasMethod('abcdefgh'), False)
    self.assertAnswer(one.hasMethod('x=1; y=2'), False)
    self.assertAnswer(other.hasMethod('Hello World'), False)

  def test_has_property_bindings(self) -> None:
    """What 'hasPropertyBindings' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Element::hasPropertyBindings(const QString &name) const
    self.assertAnswer(one.hasPropertyBindings('Hello World'), False)
    self.assertAnswer(other.hasPropertyBindings('abcdefgh'), False)
    self.assertAnswer(one.hasPropertyBindings('x=1; y=2'), False)
    self.assertAnswer(other.hasPropertyBindings('Hello World'), False)

  def test_property_bindings(self) -> None:
    """What 'propertyBindings' answers."""
    one, other = self.one, self.other
    #  QList<Binding> QQmlSA::Element::propertyBindings(const QString
    #      &propertyName) const
    self.assertEqual(len(one.propertyBindings('Hello World')), 0)
    self.assertEqual(len(other.propertyBindings('abcdefgh')), 0)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::Element::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_bool(self) -> None:
    """What 'operator bool' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Element::operator bool() const
    self.assertAnswer(bool(one), False)
    self.assertAnswer(bool(other), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QQmlSA::Element &lhs, const QQmlSA::Element
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == Element(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const Element &lhs, const Element &rhs)
    self.assertAnswer(one != Element(), False)
    self.assertAnswer(other != Element(), False)
    self.assertAnswer(one != Element(), False)
    self.assertAnswer(other != Element(), False)

  def test_made(self) -> None:
    """What a new Element answers."""
    #  QQmlSA::Element::Element()
    made = Element()
    #  QQmlSA::Element::Element(const Element &a0)
    made = Element(Element())
    made = Element(Element())
