"""
TestQCoapPrivateKey asks each function of QCoapPrivateKey what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapPrivateKey
from cutienator.QtCore import QByteArray
from cutienator.QtNetwork import QSsl

from tests.charon_test import CharonTest


class TestQCoapPrivateKey(CharonTest):
  """The functions of QCoapPrivateKey."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoapPrivateKey()
    self.other = QCoapPrivateKey()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QCoapPrivateKey::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  QByteArray QCoapPrivateKey::key() const
    self.assertAnswer(one.key(), QByteArray(b''))
    self.assertAnswer(other.key(), QByteArray(b''))

  def test_algorithm(self) -> None:
    """What 'algorithm' answers."""
    one, other = self.one, self.other
    #  QSsl::KeyAlgorithm QCoapPrivateKey::algorithm() const
    self.assertAnswer(one.algorithm(), QSsl.KeyAlgorithm.Opaque)
    self.assertAnswer(other.algorithm(), QSsl.KeyAlgorithm.Opaque)

  def test_pass_phrase(self) -> None:
    """What 'passPhrase' answers."""
    one, other = self.one, self.other
    #  QByteArray QCoapPrivateKey::passPhrase() const
    self.assertAnswer(one.passPhrase(), QByteArray(b''))
    self.assertAnswer(other.passPhrase(), QByteArray(b''))

  def test_made(self) -> None:
    """What a new QCoapPrivateKey answers."""
    one, other = self.one, self.other
    #  QCoapPrivateKey::QCoapPrivateKey()
    made = QCoapPrivateKey()
    #  QCoapPrivateKey::QCoapPrivateKey(const QByteArray &key,
    #      QSsl::KeyAlgorithm algorithm, QSsl::EncodingFormat format, const
    #      QByteArray &passPhrase)
    made = QCoapPrivateKey(
        QByteArray(b'Hello World'),
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der,
        QByteArray(b'abcdefgh'))
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.key(), QByteArray(b'Hello World'))
    self.assertAnswer(made.passPhrase(), QByteArray(b'abcdefgh'))
    made = QCoapPrivateKey(
        QByteArray(b'abcdefgh'),
        QSsl.KeyAlgorithm.MlDsa,
        QSsl.EncodingFormat.Der,
        QByteArray(b'x=1; y=2'))
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.key(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.passPhrase(), QByteArray(b'x=1; y=2'))
    made = QCoapPrivateKey(QByteArray(b'Hello World'), QSsl.KeyAlgorithm.Rsa)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.key(), QByteArray(b'Hello World'))
    made = QCoapPrivateKey(
        QByteArray(b'Hello World'),
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.key(), QByteArray(b'Hello World'))
    #  QCoapPrivateKey::QCoapPrivateKey(const QCoapPrivateKey &other)
    made = QCoapPrivateKey(other)
    made = QCoapPrivateKey(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCoapPrivateKey::swap(QCoapPrivateKey &other)
    one.swap(other)
    other.swap(one)
