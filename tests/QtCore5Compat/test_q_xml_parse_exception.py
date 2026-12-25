"""
TestQXmlParseException asks each function of QXmlParseException what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlParseException

from tests.charon_test import CharonTest


class TestQXmlParseException(CharonTest):
  """The functions of QXmlParseException."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlParseException(
        'Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')
    self.other = QXmlParseException()

  def test_column_number(self) -> None:
    """What 'columnNumber' answers."""
    one, other = self.one, self.other
    #  int QXmlParseException::columnNumber() const
    self.assertAnswer(one.columnNumber(), 2)
    self.assertAnswer(other.columnNumber(), -1)

  def test_line_number(self) -> None:
    """What 'lineNumber' answers."""
    one, other = self.one, self.other
    #  int QXmlParseException::lineNumber() const
    self.assertAnswer(one.lineNumber(), 3)
    self.assertAnswer(other.lineNumber(), -1)

  def test_public_id(self) -> None:
    """What 'publicId' answers."""
    one, other = self.one, self.other
    #  QString QXmlParseException::publicId() const
    self.assertAnswer(one.publicId(), 'abcdefgh')
    self.assertAnswer(other.publicId(), '')

  def test_system_id(self) -> None:
    """What 'systemId' answers."""
    one, other = self.one, self.other
    #  QString QXmlParseException::systemId() const
    self.assertAnswer(one.systemId(), 'x=1; y=2')
    self.assertAnswer(other.systemId(), '')

  def test_message(self) -> None:
    """What 'message' answers."""
    one, other = self.one, self.other
    #  QString QXmlParseException::message() const
    self.assertAnswer(one.message(), 'Hello World')
    self.assertAnswer(other.message(), '')

  def test_made(self) -> None:
    """What a new QXmlParseException answers."""
    one, other = self.one, self.other
    #  QXmlParseException::QXmlParseException(const QString &name, int c, int
    #      l, const QString &p, const QString &s)
    made = QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')
    made = QXmlParseException('abcdefgh', 3, 5, 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.columnNumber(), 3)
    self.assertAnswer(made.lineNumber(), 5)
    self.assertAnswer(made.publicId(), 'x=1; y=2')
    self.assertAnswer(made.systemId(), 'Hello World')
    self.assertAnswer(made.message(), 'abcdefgh')
    made = QXmlParseException()
    self.assertAnswer(made.columnNumber(), -1)
    self.assertAnswer(made.lineNumber(), -1)
    self.assertAnswer(made.publicId(), '')
    self.assertAnswer(made.systemId(), '')
    self.assertAnswer(made.message(), '')
    made = QXmlParseException('Hello World')
    self.assertAnswer(made.columnNumber(), -1)
    self.assertAnswer(made.lineNumber(), -1)
    self.assertAnswer(made.publicId(), '')
    self.assertAnswer(made.systemId(), '')
    made = QXmlParseException('Hello World', 2)
    self.assertAnswer(made.lineNumber(), -1)
    self.assertAnswer(made.publicId(), '')
    self.assertAnswer(made.systemId(), '')
    made = QXmlParseException('Hello World', 2, 3)
    self.assertAnswer(made.publicId(), '')
    self.assertAnswer(made.systemId(), '')
    made = QXmlParseException('Hello World', 2, 3, 'abcdefgh')
    self.assertAnswer(made.systemId(), '')
    #  QXmlParseException::QXmlParseException(const QXmlParseException
    #      &other)
    made = QXmlParseException(other)
    self.assertAnswer(made.columnNumber(), -1)
    self.assertAnswer(made.lineNumber(), -1)
    self.assertAnswer(made.publicId(), '')
    self.assertAnswer(made.systemId(), '')
    self.assertAnswer(made.message(), '')
    made = QXmlParseException(one)
