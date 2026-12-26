"""
TestQXmlAttributes asks each function of QXmlAttributes what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLatin1String
from cutienator.QtCore5Compat import QXmlAttributes

from tests.charon_test import CharonTest


class TestQXmlAttributes(CharonTest):
  """The functions of QXmlAttributes."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlAttributes()
    self.other = QXmlAttributes()

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  int QXmlAttributes::index(const QString &qName) const
    self.assertAnswer(one.index('Hello World'), -1)
    self.assertAnswer(other.index('abcdefgh'), -1)
    #  int QXmlAttributes::index(QLatin1String qName) const
    self.assertAnswer(one.index(QLatin1String('Hello World')), -1)
    self.assertAnswer(other.index(QLatin1String('abcdefgh')), -1)
    #  int QXmlAttributes::index(const QString &uri, const QString
    #      &localPart) const
    self.assertAnswer(one.index('Hello World', 'abcdefgh'), -1)
    self.assertAnswer(other.index('abcdefgh', 'x=1; y=2'), -1)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QXmlAttributes::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QXmlAttributes::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QString QXmlAttributes::type(int index) const
    self.assertAnswer(one.type(2), 'CDATA')
    self.assertAnswer(other.type(3), 'CDATA')
    #  QString QXmlAttributes::type(const QString &qName) const
    self.assertAnswer(one.type('Hello World'), 'CDATA')
    self.assertAnswer(other.type('abcdefgh'), 'CDATA')
    #  QString QXmlAttributes::type(const QString &uri, const QString
    #      &localName) const
    self.assertAnswer(one.type('Hello World', 'abcdefgh'), 'CDATA')
    self.assertAnswer(other.type('abcdefgh', 'x=1; y=2'), 'CDATA')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QString QXmlAttributes::value(const QString &qName) const
    self.assertAnswer(one.value('Hello World'), '')
    self.assertAnswer(other.value('abcdefgh'), '')
    #  QString QXmlAttributes::value(QLatin1String qName) const
    self.assertAnswer(one.value(QLatin1String('Hello World')), '')
    self.assertAnswer(other.value(QLatin1String('abcdefgh')), '')
    #  QString QXmlAttributes::value(const QString &uri, const QString
    #      &localName) const
    self.assertAnswer(one.value('Hello World', 'abcdefgh'), '')
    self.assertAnswer(other.value('abcdefgh', 'x=1; y=2'), '')

  def test_made(self) -> None:
    """What a new QXmlAttributes answers."""
    one, other = self.one, self.other
    #  QXmlAttributes::QXmlAttributes()
    made = QXmlAttributes()
    #  QXmlAttributes::QXmlAttributes(const QXmlAttributes &a0)
    made = QXmlAttributes(other)
    made = QXmlAttributes(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QXmlAttributes::swap(QXmlAttributes &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QXmlAttributes::clear()
    one.clear()
    other.clear()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QXmlAttributes::append(const QString &qName, const QString &uri,
    #      const QString &localPart, const QString &value)
    one.append('Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(one.length(), 1)
    self.assertAnswer(one.count(), 1)
    other.append('abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh')
    self.assertAnswer(other.length(), 1)
    self.assertAnswer(other.count(), 1)
