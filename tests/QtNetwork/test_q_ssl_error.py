"""
TestQSslError asks each function of QSslError what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNetwork import QSsl, QSslCertificate, QSslError

from tests.charon_test import CharonTest


class TestQSslError(CharonTest):
  """The functions of QSslError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslError(QSslError.SslError.UnableToGetIssuerCertificate)
    self.other = QSslError()

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  SslError QSslError::error() const
    self.assertAnswer(
        one.error(), QSslError.SslError.UnableToGetIssuerCertificate)
    self.assertAnswer(other.error(), QSslError.SslError.NoError)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QSslError::errorString() const
    self.assertAnswer(
        one.errorString(), 'The issuer certificate could not be found')
    self.assertAnswer(other.errorString(), 'No error')

  def test_certificate(self) -> None:
    """What 'certificate' answers."""
    one, other = self.one, self.other
    #  QSslCertificate QSslError::certificate() const
    given = one.certificate()
    self.assertIs(type(given), QSslCertificate)
    given = other.certificate()
    self.assertIs(type(given), QSslCertificate)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSslError::operator==(const QSslError &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSslError(QSslError.SslError.UnableToGetIssuerCertificate),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSslError::operator!=(const QSslError &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSslError(QSslError.SslError.UnableToGetIssuerCertificate),
        True)

  def test_made(self) -> None:
    """What a new QSslError answers."""
    one, other = self.one, self.other
    #  QSslError::QSslError()
    made = QSslError()
    self.assertAnswer(made.error(), QSslError.SslError.NoError)
    self.assertAnswer(made.errorString(), 'No error')
    #  QSslError::QSslError(SslError error)
    made = QSslError(QSslError.SslError.UnableToGetIssuerCertificate)
    made = QSslError(QSslError.SslError.UnspecifiedError)
    self.assertAnswer(made.error(), QSslError.SslError.UnspecifiedError)
    self.assertAnswer(made.errorString(), 'Unknown error')
    #  QSslError::QSslError(SslError error, const QSslCertificate
    #      &certificate)
    made = QSslError(
        QSslError.SslError.UnableToGetIssuerCertificate,
        QSslCertificate(QByteArray(b'Hello World'), QSsl.EncodingFormat.Der))
    made = QSslError(QSslError.SslError.UnspecifiedError, QSslCertificate())
    self.assertAnswer(made.error(), QSslError.SslError.UnspecifiedError)
    self.assertAnswer(made.errorString(), 'Unknown error')
    #  QSslError::QSslError(const QSslError &other)
    made = QSslError(other)
    self.assertAnswer(made.error(), QSslError.SslError.NoError)
    self.assertAnswer(made.errorString(), 'No error')
    made = QSslError(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslError::swap(QSslError &other)
    one.swap(other)
    self.assertAnswer(one.error(), QSslError.SslError.NoError)
    self.assertAnswer(one.errorString(), 'No error')
    other.swap(one)
