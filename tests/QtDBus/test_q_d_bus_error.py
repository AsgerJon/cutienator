"""
TestQDBusError asks each function of QDBusError what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDBus import QDBusError, QDBusMessage

from tests.charon_test import CharonTest


class TestQDBusError(CharonTest):
  """The functions of QDBusError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusError(QDBusError.ErrorType.Other, 'Hello World')
    self.other = QDBusError()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    #  QString QDBusError::errorString(ErrorType error)
    self.assertAnswer(
        QDBusError.errorString(QDBusError.ErrorType.Other), 'other')
    self.assertAnswer(
        QDBusError.errorString(QDBusError.ErrorType.InvalidMember),
        'org.qtproject.QtDBus.Error.InvalidMember')

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  ErrorType QDBusError::type() const
    self.assertAnswer(one.type(), QDBusError.ErrorType.Other)
    self.assertAnswer(other.type(), QDBusError.ErrorType.NoError)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDBusError::name() const
    self.assertAnswer(one.name(), 'other')
    self.assertAnswer(other.name(), '')

  def test_message(self) -> None:
    """What 'message' answers."""
    one, other = self.one, self.other
    #  QString QDBusError::message() const
    self.assertAnswer(one.message(), 'Hello World')
    self.assertAnswer(other.message(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QDBusError::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_made(self) -> None:
    """What a new QDBusError answers."""
    one, other = self.one, self.other
    #  QDBusError::QDBusError()
    made = QDBusError()
    self.assertAnswer(made.type(), QDBusError.ErrorType.NoError)
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.message(), '')
    self.assertAnswer(made.isValid(), False)
    #  QDBusError::QDBusError(const QDBusMessage &msg)
    made = QDBusError(QDBusMessage())
    self.assertAnswer(made.type(), QDBusError.ErrorType.NoError)
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.message(), '')
    self.assertAnswer(made.isValid(), False)
    made = QDBusError(QDBusMessage())
    self.assertAnswer(made.type(), QDBusError.ErrorType.NoError)
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.message(), '')
    self.assertAnswer(made.isValid(), False)
    #  QDBusError::QDBusError(ErrorType error, const QString &message)
    made = QDBusError(QDBusError.ErrorType.Other, 'Hello World')
    made = QDBusError(QDBusError.ErrorType.InvalidMember, 'abcdefgh')
    self.assertAnswer(made.type(), QDBusError.ErrorType.InvalidMember)
    self.assertAnswer(
        made.name(), 'org.qtproject.QtDBus.Error.InvalidMember')
    self.assertAnswer(made.message(), 'abcdefgh')
    #  QDBusError::QDBusError(const QDBusError &other)
    made = QDBusError(other)
    self.assertAnswer(made.type(), QDBusError.ErrorType.NoError)
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.message(), '')
    self.assertAnswer(made.isValid(), False)
    made = QDBusError(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDBusError::swap(QDBusError &other)
    one.swap(other)
    self.assertAnswer(one.type(), QDBusError.ErrorType.NoError)
    self.assertAnswer(one.name(), '')
    self.assertAnswer(one.message(), '')
    self.assertAnswer(one.isValid(), False)
    other.swap(one)
