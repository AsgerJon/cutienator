"""
TestQSslDiffieHellmanParameters asks each function of
QSslDiffieHellmanParameters what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray
from cutienator.QtNetwork import QSsl, QSslDiffieHellmanParameters

from tests.charon_test import CharonTest


class TestQSslDiffieHellmanParameters(CharonTest):
  """The functions of QSslDiffieHellmanParameters."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslDiffieHellmanParameters()
    self.other = QSslDiffieHellmanParameters()

  def test_default_parameters(self) -> None:
    """What 'defaultParameters' answers."""
    #  QSslDiffieHellmanParameters
    #      QSslDiffieHellmanParameters::defaultParameters()
    given = QSslDiffieHellmanParameters.defaultParameters()
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)

  def test_from_encoded(self) -> None:
    """What 'fromEncoded' answers."""
    #  QSslDiffieHellmanParameters
    #      QSslDiffieHellmanParameters::fromEncoded(const QByteArray
    #      &encoded, QSsl::EncodingFormat format)
    given = QSslDiffieHellmanParameters.fromEncoded(
        QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.error(),
        QSslDiffieHellmanParameters.Error.InvalidInputDataError)
    self.assertAnswer(given.errorString(), 'Invalid input data')
    given = QSslDiffieHellmanParameters.fromEncoded(
        QByteArray(b'abcdefgh'), QSsl.EncodingFormat.Der)
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.error(),
        QSslDiffieHellmanParameters.Error.InvalidInputDataError)
    self.assertAnswer(given.errorString(), 'Invalid input data')
    given = QSslDiffieHellmanParameters.fromEncoded(
        QByteArray(b'Hello World'))
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.error(),
        QSslDiffieHellmanParameters.Error.InvalidInputDataError)
    self.assertAnswer(given.errorString(), 'Invalid input data')
    #  QSslDiffieHellmanParameters
    #      QSslDiffieHellmanParameters::fromEncoded(QIODevice *device,
    #      QSsl::EncodingFormat format)
    device = QBuffer()
    given = QSslDiffieHellmanParameters.fromEncoded(
        device, QSsl.EncodingFormat.Der)
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.error(),
        QSslDiffieHellmanParameters.Error.InvalidInputDataError)
    self.assertAnswer(given.errorString(), 'Invalid input data')
    device2 = QBuffer()
    given = QSslDiffieHellmanParameters.fromEncoded(
        device2, QSsl.EncodingFormat.Der)
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.error(),
        QSslDiffieHellmanParameters.Error.InvalidInputDataError)
    self.assertAnswer(given.errorString(), 'Invalid input data')
    device3 = QBuffer()
    given = QSslDiffieHellmanParameters.fromEncoded(device3)
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.error(),
        QSslDiffieHellmanParameters.Error.InvalidInputDataError)
    self.assertAnswer(given.errorString(), 'Invalid input data')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QSslDiffieHellmanParameters::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSslDiffieHellmanParameters::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QSslDiffieHellmanParameters::error() const
    self.assertAnswer(one.error(), QSslDiffieHellmanParameters.Error.NoError)
    self.assertAnswer(
        other.error(), QSslDiffieHellmanParameters.Error.NoError)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QSslDiffieHellmanParameters::errorString() const
    self.assertAnswer(one.errorString(), 'No error')
    self.assertAnswer(other.errorString(), 'No error')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QSslDiffieHellmanParameters &lhs, const
    #      QSslDiffieHellmanParameters &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSslDiffieHellmanParameters(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QSslDiffieHellmanParameters &lhs, const
    #      QSslDiffieHellmanParameters &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSslDiffieHellmanParameters(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QSslDiffieHellmanParameters
    #      &dhparam)
    self.assertAnswer(self.debugged(one), 'QSslDiffieHellmanParameters("") ')
    self.assertAnswer(
        self.debugged(other), 'QSslDiffieHellmanParameters("") ')

  def test_made(self) -> None:
    """What a new QSslDiffieHellmanParameters answers."""
    one, other = self.one, self.other
    #  QSslDiffieHellmanParameters::QSslDiffieHellmanParameters()
    made = QSslDiffieHellmanParameters()
    #  QSslDiffieHellmanParameters::QSslDiffieHellmanParameters(const
    #      QSslDiffieHellmanParameters &other)
    made = QSslDiffieHellmanParameters(other)
    made = QSslDiffieHellmanParameters(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslDiffieHellmanParameters::swap(QSslDiffieHellmanParameters
    #      &other)
    one.swap(other)
    other.swap(one)
