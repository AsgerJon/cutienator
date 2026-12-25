"""
TestQXmlStreamNamespaceDeclaration asks each function of
QXmlStreamNamespaceDeclaration what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QXmlStreamNamespaceDeclaration

from tests.charon_test import CharonTest


class TestQXmlStreamNamespaceDeclaration(CharonTest):
  """The functions of QXmlStreamNamespaceDeclaration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh')
    self.other = QXmlStreamNamespaceDeclaration()

  def test_prefix(self) -> None:
    """What 'prefix' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamNamespaceDeclaration::prefix() const
    self.assertAnswer(one.prefix(), 'Hello World')
    self.assertAnswer(other.prefix(), '')

  def test_namespace_uri(self) -> None:
    """What 'namespaceUri' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamNamespaceDeclaration::namespaceUri() const
    self.assertAnswer(one.namespaceUri(), 'abcdefgh')
    self.assertAnswer(other.namespaceUri(), '')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QXmlStreamNamespaceDeclaration &lhs, const
    #      QXmlStreamNamespaceDeclaration &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh'),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QXmlStreamNamespaceDeclaration &lhs, const
    #      QXmlStreamNamespaceDeclaration &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh'),
        True)

  def test_made(self) -> None:
    """What a new QXmlStreamNamespaceDeclaration answers."""
    one, other = self.one, self.other
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration()
    made = QXmlStreamNamespaceDeclaration()
    self.assertAnswer(made.prefix(), '')
    self.assertAnswer(made.namespaceUri(), '')
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    #      QString &prefix, const QString &namespaceUri)
    made = QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh')
    made = QXmlStreamNamespaceDeclaration('abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.prefix(), 'abcdefgh')
    self.assertAnswer(made.namespaceUri(), 'x=1; y=2')
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    #      QXmlStreamNamespaceDeclaration &other)
    made = QXmlStreamNamespaceDeclaration(other)
    self.assertAnswer(made.prefix(), '')
    self.assertAnswer(made.namespaceUri(), '')
    made = QXmlStreamNamespaceDeclaration(one)
