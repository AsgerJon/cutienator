"""
TestQXmlStreamAttributes asks each function of QXmlStreamAttributes what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QXmlStreamAttributes

from tests.charon_test import CharonTest


class TestQXmlStreamAttributes(CharonTest):
  """The functions of QXmlStreamAttributes."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamAttributes()
    self.other = QXmlStreamAttributes()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamAttributes::value(QAnyStringView namespaceUri,
    #      QAnyStringView name) const
    self.assertAnswer(one.value('Hello World', 'abcdefgh'), '')
    self.assertAnswer(other.value('abcdefgh', 'x=1; y=2'), '')
    #  QStringView QXmlStreamAttributes::value(QAnyStringView qualifiedName)
    #      const
    self.assertAnswer(one.value('Hello World'), '')
    self.assertAnswer(other.value('abcdefgh'), '')

  def test_has_attribute(self) -> None:
    """What 'hasAttribute' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamAttributes::hasAttribute(QAnyStringView qualifiedName)
    #      const
    self.assertAnswer(one.hasAttribute('Hello World'), False)
    self.assertAnswer(other.hasAttribute('abcdefgh'), False)
    self.assertAnswer(one.hasAttribute('x=1; y=2'), False)
    self.assertAnswer(other.hasAttribute('Hello World'), False)
    #  bool QXmlStreamAttributes::hasAttribute(QAnyStringView namespaceUri,
    #      QAnyStringView name) const
    self.assertAnswer(one.hasAttribute('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other.hasAttribute('abcdefgh', 'x=1; y=2'), False)
    self.assertAnswer(one.hasAttribute('x=1; y=2', 'Hello World'), False)
    self.assertAnswer(other.hasAttribute('Hello World', 'abcdefgh'), False)

  def test_made(self) -> None:
    """What a new QXmlStreamAttributes answers."""
    one, other = self.one, self.other
    #  QXmlStreamAttributes::QXmlStreamAttributes()
    made = QXmlStreamAttributes()
    #  QXmlStreamAttributes::QXmlStreamAttributes(const QXmlStreamAttributes
    #      &other)
    made = QXmlStreamAttributes(other)
    made = QXmlStreamAttributes(one)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamAttributes::append(const QString &namespaceUri, const
    #      QString &name, const QString &value)
    one.append('Hello World', 'abcdefgh', 'x=1; y=2')
    other.append('abcdefgh', 'x=1; y=2', 'Hello World')
    #  void QXmlStreamAttributes::append(const QString &qualifiedName, const
    #      QString &value)
    one.append('Hello World', 'abcdefgh')
    other.append('abcdefgh', 'x=1; y=2')
