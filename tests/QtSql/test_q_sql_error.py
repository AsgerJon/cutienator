"""
TestQSqlError asks each function of QSqlError what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtSql import QSqlError

from tests.charon_test import CharonTest


class TestQSqlError(CharonTest):
  """The functions of QSqlError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlError()
    self.other = QSqlError()

  def test_driver_text(self) -> None:
    """What 'driverText' answers."""
    one, other = self.one, self.other
    #  QString QSqlError::driverText() const
    self.assertAnswer(one.driverText(), '')
    self.assertAnswer(other.driverText(), '')

  def test_database_text(self) -> None:
    """What 'databaseText' answers."""
    one, other = self.one, self.other
    #  QString QSqlError::databaseText() const
    self.assertAnswer(one.databaseText(), '')
    self.assertAnswer(other.databaseText(), '')

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  ErrorType QSqlError::type() const
    self.assertAnswer(one.type(), QSqlError.ErrorType.NoError)
    self.assertAnswer(other.type(), QSqlError.ErrorType.NoError)

  def test_native_error_code(self) -> None:
    """What 'nativeErrorCode' answers."""
    one, other = self.one, self.other
    #  QString QSqlError::nativeErrorCode() const
    self.assertAnswer(one.nativeErrorCode(), '')
    self.assertAnswer(other.nativeErrorCode(), '')

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QSqlError::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSqlError::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_made(self) -> None:
    """What a new QSqlError answers."""
    one, other = self.one, self.other
    #  QSqlError::QSqlError(const QString &driverText, const QString
    #      &databaseText, ErrorType type, const QString &nativeErrorCode)
    made = QSqlError(
        'Hello World',
        'abcdefgh',
        QSqlError.ErrorType.ConnectionError,
        'x=1; y=2')
    self.assertAnswer(made.driverText(), 'Hello World')
    self.assertAnswer(made.databaseText(), 'abcdefgh')
    self.assertAnswer(made.type(), QSqlError.ErrorType.ConnectionError)
    self.assertAnswer(made.nativeErrorCode(), 'x=1; y=2')
    self.assertAnswer(made.text(), 'abcdefgh Hello World')
    self.assertAnswer(made.isValid(), True)
    made = QSqlError(
        'abcdefgh',
        'x=1; y=2',
        QSqlError.ErrorType.UnknownError,
        'Hello World')
    self.assertAnswer(made.driverText(), 'abcdefgh')
    self.assertAnswer(made.databaseText(), 'x=1; y=2')
    self.assertAnswer(made.type(), QSqlError.ErrorType.UnknownError)
    self.assertAnswer(made.nativeErrorCode(), 'Hello World')
    self.assertAnswer(made.text(), 'x=1; y=2 abcdefgh')
    self.assertAnswer(made.isValid(), True)
    made = QSqlError()
    made = QSqlError('Hello World')
    self.assertAnswer(made.driverText(), 'Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    made = QSqlError('Hello World', 'abcdefgh')
    self.assertAnswer(made.driverText(), 'Hello World')
    self.assertAnswer(made.databaseText(), 'abcdefgh')
    self.assertAnswer(made.text(), 'abcdefgh Hello World')
    made = QSqlError(
        'Hello World', 'abcdefgh', QSqlError.ErrorType.ConnectionError)
    self.assertAnswer(made.driverText(), 'Hello World')
    self.assertAnswer(made.databaseText(), 'abcdefgh')
    self.assertAnswer(made.type(), QSqlError.ErrorType.ConnectionError)
    self.assertAnswer(made.text(), 'abcdefgh Hello World')
    self.assertAnswer(made.isValid(), True)
    #  QSqlError::QSqlError(const QSqlError &other)
    made = QSqlError(other)
    made = QSqlError(one)
