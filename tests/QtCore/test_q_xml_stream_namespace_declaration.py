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
    self.one = QXmlStreamNamespaceDeclaration()
    self.other = QXmlStreamNamespaceDeclaration()

  def test_prefix(self) -> None:
    """What 'prefix' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamNamespaceDeclaration::prefix() const
    self.assertAnswer(one.prefix(), '')
    self.assertAnswer(other.prefix(), '')

  def test_namespace_uri(self) -> None:
    """What 'namespaceUri' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamNamespaceDeclaration::namespaceUri() const
    self.assertAnswer(one.namespaceUri(), '')
    self.assertAnswer(other.namespaceUri(), '')

  def test_made(self) -> None:
    """What a new QXmlStreamNamespaceDeclaration answers."""
    one, other = self.one, self.other
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration()
    made = QXmlStreamNamespaceDeclaration()
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    #      QString &prefix, const QString &namespaceUri)
    made = QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh')
    self.assertAnswer(made.prefix(), 'Hello World')
    self.assertAnswer(made.namespaceUri(), 'abcdefgh')
    made = QXmlStreamNamespaceDeclaration('abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.prefix(), 'abcdefgh')
    self.assertAnswer(made.namespaceUri(), 'x=1; y=2')
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    #      QXmlStreamNamespaceDeclaration &other)
    made = QXmlStreamNamespaceDeclaration(other)
    made = QXmlStreamNamespaceDeclaration(one)
