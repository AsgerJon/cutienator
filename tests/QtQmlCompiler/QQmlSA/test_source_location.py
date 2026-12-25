"""
TestSourceLocation asks each function of SourceLocation what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler.QQmlSA import SourceLocation

from tests.charon_test import CharonTest


class TestSourceLocation(CharonTest):
  """The functions of SourceLocation."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = SourceLocation(2, 3, 5, 7)
    self.other = SourceLocation()

  def test_document_origin(self) -> None:
    """What 'documentOrigin' answers."""
    #  SourceLocation QQmlSA::SourceLocation::documentOrigin()
    given = SourceLocation.documentOrigin()
    self.assertIs(type(given), SourceLocation)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.startLine(), 1)
    self.assertAnswer(given.startColumn(), 1)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::SourceLocation::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  quint32 QQmlSA::SourceLocation::begin() const
    self.assertAnswer(one.begin(), 2)
    self.assertAnswer(other.begin(), 0)

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  quint32 QQmlSA::SourceLocation::end() const
    self.assertAnswer(one.end(), 5)
    self.assertAnswer(other.end(), 0)

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  quint32 QQmlSA::SourceLocation::offset() const
    self.assertAnswer(one.offset(), 2)
    self.assertAnswer(other.offset(), 0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  quint32 QQmlSA::SourceLocation::length() const
    self.assertAnswer(one.length(), 3)
    self.assertAnswer(other.length(), 0)

  def test_start_line(self) -> None:
    """What 'startLine' answers."""
    one, other = self.one, self.other
    #  quint32 QQmlSA::SourceLocation::startLine() const
    self.assertAnswer(one.startLine(), 5)
    self.assertAnswer(other.startLine(), 0)

  def test_start_column(self) -> None:
    """What 'startColumn' answers."""
    one, other = self.one, self.other
    #  quint32 QQmlSA::SourceLocation::startColumn() const
    self.assertAnswer(one.startColumn(), 7)
    self.assertAnswer(other.startColumn(), 0)

  def test_start_zero_length_location(self) -> None:
    """What 'startZeroLengthLocation' answers."""
    one, other = self.one, self.other
    #  SourceLocation QQmlSA::SourceLocation::startZeroLengthLocation() const
    given = one.startZeroLengthLocation()
    self.assertIs(type(given), SourceLocation)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.begin(), 2)
    self.assertAnswer(given.end(), 2)
    self.assertAnswer(given.offset(), 2)
    self.assertAnswer(given.startLine(), 5)
    self.assertAnswer(given.startColumn(), 7)
    given = other.startZeroLengthLocation()
    self.assertIs(type(given), SourceLocation)

  def test_end_zero_length_location(self) -> None:
    """What 'endZeroLengthLocation' answers."""
    one, other = self.one, self.other
    #  SourceLocation
    #      QQmlSA::SourceLocation::endZeroLengthLocation(QStringView text)
    #      const
    given = one.endZeroLengthLocation('Hello World')
    self.assertIs(type(given), SourceLocation)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.startLine(), 1)
    self.assertAnswer(given.startColumn(), 1)
    given = other.endZeroLengthLocation('abcdefgh')
    self.assertIs(type(given), SourceLocation)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.startLine(), 1)
    self.assertAnswer(given.startColumn(), 1)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const SourceLocation &lhs, const SourceLocation &rhs)
    self.assertAnswer(one == SourceLocation(2, 3, 5, 7), True)
    self.assertAnswer(other == SourceLocation(), True)
    self.assertAnswer(one == SourceLocation(2, 3, 5, 7), True)
    self.assertAnswer(other == SourceLocation(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const SourceLocation &lhs, const SourceLocation &rhs)
    self.assertAnswer(one != SourceLocation(2, 3, 5, 7), False)
    self.assertAnswer(other != SourceLocation(), False)
    self.assertAnswer(one != SourceLocation(2, 3, 5, 7), False)
    self.assertAnswer(other != SourceLocation(), False)

  def test_made(self) -> None:
    """What a new SourceLocation answers."""
    #  QQmlSA::SourceLocation::SourceLocation(quint32 offset, quint32 length,
    #      quint32 line, quint32 column)
    made = SourceLocation(2, 3, 5, 7)
    made = SourceLocation(3, 5, 7, 2)
    self.assertAnswer(made.begin(), 3)
    self.assertAnswer(made.end(), 8)
    self.assertAnswer(made.offset(), 3)
    self.assertAnswer(made.length(), 5)
    self.assertAnswer(made.startLine(), 7)
    self.assertAnswer(made.startColumn(), 2)
    made = SourceLocation()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.begin(), 0)
    self.assertAnswer(made.end(), 0)
    self.assertAnswer(made.offset(), 0)
    self.assertAnswer(made.length(), 0)
    self.assertAnswer(made.startLine(), 0)
    self.assertAnswer(made.startColumn(), 0)
    made = SourceLocation(2)
    self.assertAnswer(made.end(), 2)
    self.assertAnswer(made.length(), 0)
    self.assertAnswer(made.startLine(), 0)
    self.assertAnswer(made.startColumn(), 0)
    made = SourceLocation(2, 3)
    self.assertAnswer(made.startLine(), 0)
    self.assertAnswer(made.startColumn(), 0)
    made = SourceLocation(2, 3, 5)
    self.assertAnswer(made.startColumn(), 0)
    #  QQmlSA::SourceLocation::SourceLocation(const SourceLocation &a0)
    made = SourceLocation(SourceLocation(2, 3, 5, 7))
    made = SourceLocation(SourceLocation())
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.begin(), 0)
    self.assertAnswer(made.end(), 0)
    self.assertAnswer(made.offset(), 0)
    self.assertAnswer(made.length(), 0)
    self.assertAnswer(made.startLine(), 0)
    self.assertAnswer(made.startColumn(), 0)
