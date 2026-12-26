"""
TestQSslKey asks each function of QSslKey what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray
from cutienator.QtNetwork import QSsl, QSslKey

from tests.charon_test import CharonTest


class TestQSslKey(CharonTest):
  """The functions of QSslKey."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslKey(
        QByteArray(b'Hello World'),
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der,
        QSsl.KeyType.PublicKey,
        QByteArray(b'abcdefgh'))
    self.other = QSslKey()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QSslKey::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QSslKey::length() const
    self.assertAnswer(one.length(), -1)
    self.assertAnswer(other.length(), -1)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QSsl::KeyType QSslKey::type() const
    self.assertAnswer(one.type(), QSsl.KeyType.PublicKey)
    self.assertAnswer(other.type(), QSsl.KeyType.PublicKey)

  def test_algorithm(self) -> None:
    """What 'algorithm' answers."""
    one, other = self.one, self.other
    #  QSsl::KeyAlgorithm QSslKey::algorithm() const
    self.assertAnswer(one.algorithm(), QSsl.KeyAlgorithm.Rsa)
    self.assertAnswer(other.algorithm(), QSsl.KeyAlgorithm.Opaque)

  def test_to_pem(self) -> None:
    """What 'toPem' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslKey::toPem(const QByteArray &passPhrase) const
    self.assertAnswer(one.toPem(QByteArray(b'Hello World')), QByteArray(b''))
    self.assertAnswer(other.toPem(QByteArray(b'abcdefgh')), QByteArray(b''))
    self.assertAnswer(one.toPem(), QByteArray(b''))

  def test_to_der(self) -> None:
    """What 'toDer' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslKey::toDer(const QByteArray &passPhrase) const
    self.assertAnswer(one.toDer(QByteArray(b'Hello World')), QByteArray(b''))
    self.assertAnswer(other.toDer(QByteArray(b'abcdefgh')), QByteArray(b''))
    self.assertAnswer(one.toDer(), QByteArray(b''))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSslKey::operator==(const QSslKey &key) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSslKey(
            QByteArray(b'Hello World'),
            QSsl.KeyAlgorithm.Rsa,
            QSsl.EncodingFormat.Der,
            QSsl.KeyType.PublicKey,
            QByteArray(b'abcdefgh')),
        True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSslKey::operator!=(const QSslKey &key) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSslKey(
            QByteArray(b'Hello World'),
            QSsl.KeyAlgorithm.Rsa,
            QSsl.EncodingFormat.Der,
            QSsl.KeyType.PublicKey,
            QByteArray(b'abcdefgh')),
        False)

  def test_made(self) -> None:
    """What a new QSslKey answers."""
    one, other = self.one, self.other
    #  QSslKey::QSslKey()
    made = QSslKey()
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.Opaque)
    #  QSslKey::QSslKey(const QByteArray &encoded, QSsl::KeyAlgorithm
    #      algorithm, QSsl::EncodingFormat format, QSsl::KeyType type, const
    #      QByteArray &passPhrase)
    made = QSslKey(
        QByteArray(b'Hello World'),
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der,
        QSsl.KeyType.PublicKey,
        QByteArray(b'abcdefgh'))
    made = QSslKey(
        QByteArray(b'abcdefgh'),
        QSsl.KeyAlgorithm.MlDsa,
        QSsl.EncodingFormat.Der,
        QSsl.KeyType.PublicKey,
        QByteArray(b'x=1; y=2'))
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.MlDsa)
    made = QSslKey(QByteArray(b'Hello World'), QSsl.KeyAlgorithm.Rsa)
    self.assertAnswer(made.type(), QSsl.KeyType.PrivateKey)
    made = QSslKey(
        QByteArray(b'Hello World'),
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der)
    self.assertAnswer(made.type(), QSsl.KeyType.PrivateKey)
    made = QSslKey(
        QByteArray(b'Hello World'),
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der,
        QSsl.KeyType.PublicKey)
    #  QSslKey::QSslKey(QIODevice *device, QSsl::KeyAlgorithm algorithm,
    #      QSsl::EncodingFormat format, QSsl::KeyType type, const QByteArray
    #      &passPhrase)
    device3 = QBuffer()
    made = QSslKey(
        device3,
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der,
        QSsl.KeyType.PublicKey,
        QByteArray(b'Hello World'))
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.Opaque)
    device4 = QBuffer()
    made = QSslKey(
        device4,
        QSsl.KeyAlgorithm.MlDsa,
        QSsl.EncodingFormat.Der,
        QSsl.KeyType.PublicKey,
        QByteArray(b'abcdefgh'))
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.Opaque)
    device5 = QBuffer()
    made = QSslKey(device5, QSsl.KeyAlgorithm.Rsa)
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.Opaque)
    device6 = QBuffer()
    made = QSslKey(device6, QSsl.KeyAlgorithm.Rsa, QSsl.EncodingFormat.Der)
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.Opaque)
    device7 = QBuffer()
    made = QSslKey(
        device7,
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der,
        QSsl.KeyType.PublicKey)
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.Opaque)
    #  QSslKey::QSslKey(const QSslKey &other)
    made = QSslKey(other)
    self.assertAnswer(made.algorithm(), QSsl.KeyAlgorithm.Opaque)
    made = QSslKey(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslKey::swap(QSslKey &other)
    one.swap(other)
    self.assertAnswer(one.algorithm(), QSsl.KeyAlgorithm.Opaque)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QSslKey::clear()
    one.clear()
    self.assertAnswer(one.algorithm(), QSsl.KeyAlgorithm.Opaque)
    other.clear()
