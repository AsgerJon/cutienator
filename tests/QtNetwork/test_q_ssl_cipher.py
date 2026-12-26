"""
TestQSslCipher asks each function of QSslCipher what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QSsl, QSslCipher

from tests.charon_test import CharonTest


class TestQSslCipher(CharonTest):
  """The functions of QSslCipher."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslCipher('Hello World', QSsl.SslProtocol.TlsV1_1)
    self.other = QSslCipher()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QSslCipher::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QSslCipher::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_supported_bits(self) -> None:
    """What 'supportedBits' answers."""
    one, other = self.one, self.other
    #  int QSslCipher::supportedBits() const
    self.assertAnswer(one.supportedBits(), 0)
    self.assertAnswer(other.supportedBits(), 0)

  def test_used_bits(self) -> None:
    """What 'usedBits' answers."""
    one, other = self.one, self.other
    #  int QSslCipher::usedBits() const
    self.assertAnswer(one.usedBits(), 0)
    self.assertAnswer(other.usedBits(), 0)

  def test_key_exchange_method(self) -> None:
    """What 'keyExchangeMethod' answers."""
    one, other = self.one, self.other
    #  QString QSslCipher::keyExchangeMethod() const
    self.assertAnswer(one.keyExchangeMethod(), '')
    self.assertAnswer(other.keyExchangeMethod(), '')

  def test_authentication_method(self) -> None:
    """What 'authenticationMethod' answers."""
    one, other = self.one, self.other
    #  QString QSslCipher::authenticationMethod() const
    self.assertAnswer(one.authenticationMethod(), '')
    self.assertAnswer(other.authenticationMethod(), '')

  def test_encryption_method(self) -> None:
    """What 'encryptionMethod' answers."""
    one, other = self.one, self.other
    #  QString QSslCipher::encryptionMethod() const
    self.assertAnswer(one.encryptionMethod(), '')
    self.assertAnswer(other.encryptionMethod(), '')

  def test_protocol_string(self) -> None:
    """What 'protocolString' answers."""
    one, other = self.one, self.other
    #  QString QSslCipher::protocolString() const
    self.assertAnswer(one.protocolString(), '')
    self.assertAnswer(other.protocolString(), '')

  def test_protocol(self) -> None:
    """What 'protocol' answers."""
    one, other = self.one, self.other
    #  QSsl::SslProtocol QSslCipher::protocol() const
    self.assertAnswer(one.protocol(), QSsl.SslProtocol.UnknownProtocol)
    self.assertAnswer(other.protocol(), QSsl.SslProtocol.UnknownProtocol)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSslCipher::operator==(const QSslCipher &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSslCipher('Hello World', QSsl.SslProtocol.TlsV1_1), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSslCipher::operator!=(const QSslCipher &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSslCipher('Hello World', QSsl.SslProtocol.TlsV1_1), False)

  def test_made(self) -> None:
    """What a new QSslCipher answers."""
    one, other = self.one, self.other
    #  QSslCipher::QSslCipher()
    made = QSslCipher()
    #  QSslCipher::QSslCipher(const QString &name)
    made = QSslCipher('Hello World')
    made = QSslCipher('abcdefgh')
    #  QSslCipher::QSslCipher(const QString &name, QSsl::SslProtocol
    #      protocol)
    made = QSslCipher('Hello World', QSsl.SslProtocol.TlsV1_1)
    made = QSslCipher('abcdefgh', QSsl.SslProtocol.UnknownProtocol)
    #  QSslCipher::QSslCipher(const QSslCipher &other)
    made = QSslCipher(other)
    made = QSslCipher(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslCipher::swap(QSslCipher &other)
    one.swap(other)
    other.swap(one)
