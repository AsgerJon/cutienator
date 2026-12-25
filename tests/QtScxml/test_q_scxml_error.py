"""
TestQScxmlError asks each function of QScxmlError what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml import QScxmlError

from tests.charon_test import CharonTest


class TestQScxmlError(CharonTest):
  """The functions of QScxmlError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScxmlError('Hello World', 2, 3, 'abcdefgh')
    self.other = QScxmlError()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QScxmlError::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QScxmlError::fileName() const
    self.assertAnswer(one.fileName(), 'Hello World')
    self.assertAnswer(other.fileName(), '')

  def test_line(self) -> None:
    """What 'line' answers."""
    one, other = self.one, self.other
    #  int QScxmlError::line() const
    self.assertAnswer(one.line(), 2)
    self.assertAnswer(other.line(), -1)

  def test_column(self) -> None:
    """What 'column' answers."""
    one, other = self.one, self.other
    #  int QScxmlError::column() const
    self.assertAnswer(one.column(), 3)
    self.assertAnswer(other.column(), -1)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QScxmlError::description() const
    self.assertAnswer(one.description(), 'abcdefgh')
    self.assertAnswer(other.description(), '')

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QScxmlError::toString() const
    self.assertAnswer(one.toString(), 'Hello World:2:3: error: abcdefgh')
    self.assertAnswer(other.toString(), '')

  def test_made(self) -> None:
    """What a new QScxmlError answers."""
    one, other = self.one, self.other
    #  QScxmlError::QScxmlError()
    made = QScxmlError()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.fileName(), '')
    self.assertAnswer(made.line(), -1)
    self.assertAnswer(made.column(), -1)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(made.toString(), '')
    #  QScxmlError::QScxmlError(const QString &fileName, int line, int
    #      column, const QString &description)
    made = QScxmlError('Hello World', 2, 3, 'abcdefgh')
    made = QScxmlError('abcdefgh', 3, 5, 'x=1; y=2')
    self.assertAnswer(made.fileName(), 'abcdefgh')
    self.assertAnswer(made.line(), 3)
    self.assertAnswer(made.column(), 5)
    self.assertAnswer(made.description(), 'x=1; y=2')
    self.assertAnswer(made.toString(), 'abcdefgh:3:5: error: x=1; y=2')
    #  QScxmlError::QScxmlError(const QScxmlError &a0)
    made = QScxmlError(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.fileName(), '')
    self.assertAnswer(made.line(), -1)
    self.assertAnswer(made.column(), -1)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(made.toString(), '')
    made = QScxmlError(one)
