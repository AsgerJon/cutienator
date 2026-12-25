"""
TestQXmlStreamAttribute asks each function of QXmlStreamAttribute what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QXmlStreamAttribute

from tests.charon_test import CharonTest


class TestQXmlStreamAttribute(CharonTest):
  """The functions of QXmlStreamAttribute."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamAttribute('a', 'one')
    self.other = QXmlStreamAttribute('b', 'two')

  def test_namespace_uri(self) -> None:
    """What 'namespaceUri' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamAttribute::namespaceUri() const
    self.assertAnswer(one.namespaceUri(), '')
    self.assertAnswer(other.namespaceUri(), '')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamAttribute::name() const
    self.assertAnswer(one.name(), 'a')
    self.assertAnswer(other.name(), 'b')

  def test_qualified_name(self) -> None:
    """What 'qualifiedName' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamAttribute::qualifiedName() const
    self.assertAnswer(one.qualifiedName(), 'a')
    self.assertAnswer(other.qualifiedName(), 'b')

  def test_prefix(self) -> None:
    """What 'prefix' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamAttribute::prefix() const
    self.assertAnswer(one.prefix(), '')
    self.assertAnswer(other.prefix(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamAttribute::value() const
    self.assertAnswer(one.value(), 'one')
    self.assertAnswer(other.value(), 'two')

  def test_is_default(self) -> None:
    """What 'isDefault' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamAttribute::isDefault() const
    self.assertAnswer(one.isDefault(), False)
    self.assertAnswer(other.isDefault(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QXmlStreamAttribute &lhs, const
    #      QXmlStreamAttribute &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QXmlStreamAttribute('a', 'one'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QXmlStreamAttribute &lhs, const
    #      QXmlStreamAttribute &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QXmlStreamAttribute('a', 'one'), True)

  def test_made(self) -> None:
    """What a new QXmlStreamAttribute answers."""
    one, other = self.one, self.other
    #  QXmlStreamAttribute::QXmlStreamAttribute()
    made = QXmlStreamAttribute()
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.qualifiedName(), '')
    self.assertAnswer(made.value(), '')
    #  QXmlStreamAttribute::QXmlStreamAttribute(const QString &qualifiedName,
    #      const QString &value)
    made = QXmlStreamAttribute('Hello World', 'abcdefgh')
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.qualifiedName(), 'Hello World')
    self.assertAnswer(made.value(), 'abcdefgh')
    made = QXmlStreamAttribute('abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.qualifiedName(), 'abcdefgh')
    self.assertAnswer(made.value(), 'x=1; y=2')
    #  QXmlStreamAttribute::QXmlStreamAttribute(const QString &namespaceUri,
    #      const QString &name, const QString &value)
    made = QXmlStreamAttribute('Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.namespaceUri(), 'Hello World')
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.qualifiedName(), 'abcdefgh')
    self.assertAnswer(made.value(), 'x=1; y=2')
    made = QXmlStreamAttribute('abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.namespaceUri(), 'abcdefgh')
    self.assertAnswer(made.name(), 'x=1; y=2')
    self.assertAnswer(made.qualifiedName(), 'x=1; y=2')
    self.assertAnswer(made.value(), 'Hello World')
    #  QXmlStreamAttribute::QXmlStreamAttribute(const QXmlStreamAttribute
    #      &other)
    made = QXmlStreamAttribute(other)
    self.assertAnswer(made.name(), 'b')
    self.assertAnswer(made.qualifiedName(), 'b')
    self.assertAnswer(made.value(), 'two')
    made = QXmlStreamAttribute(one)
