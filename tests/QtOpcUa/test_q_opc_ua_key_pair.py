"""
TestQOpcUaKeyPair asks each function of QOpcUaKeyPair what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtOpcUa import QOpcUaKeyPair

from tests.charon_test import CharonTest


class TestQOpcUaKeyPair(CharonTest):
  """The functions of QOpcUaKeyPair."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaKeyPair()
    self.other = QOpcUaKeyPair()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOpcUaKeyPair::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QOpcUaKeyPair.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QOpcUaKeyPair.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QOpcUaKeyPair.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOpcUaKeyPair.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QOpcUaKeyPair::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_public_key_to_byte_array(self) -> None:
    """What 'publicKeyToByteArray' answers."""
    one, other = self.one, self.other
    #  QByteArray QOpcUaKeyPair::publicKeyToByteArray() const
    self.assertAnswer(one.publicKeyToByteArray(), QByteArray(b''))
    self.assertAnswer(other.publicKeyToByteArray(), QByteArray(b''))

  def test_private_key_to_byte_array(self) -> None:
    """What 'privateKeyToByteArray' answers."""
    one, other = self.one, self.other
    #  QByteArray QOpcUaKeyPair::privateKeyToByteArray(Cipher cipher, const
    #      QString &password) const
    self.assertAnswer(
        one.privateKeyToByteArray(
            QOpcUaKeyPair.Cipher.Unencrypted, 'Hello World'),
        QByteArray(b''))
    self.assertAnswer(
        other.privateKeyToByteArray(
            QOpcUaKeyPair.Cipher.Unencrypted, 'abcdefgh'),
        QByteArray(b''))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  KeyType QOpcUaKeyPair::type() const
    self.assertAnswer(one.type(), QOpcUaKeyPair.KeyType.Empty)
    self.assertAnswer(other.type(), QOpcUaKeyPair.KeyType.Empty)

  def test_has_private_key(self) -> None:
    """What 'hasPrivateKey' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaKeyPair::hasPrivateKey() const
    self.assertAnswer(one.hasPrivateKey(), False)
    self.assertAnswer(other.hasPrivateKey(), False)

  def test_made(self) -> None:
    """What a new QOpcUaKeyPair answers."""
    #  QOpcUaKeyPair::QOpcUaKeyPair(QObject *parent)
    parent = QObject()
    made = QOpcUaKeyPair(parent)
    parent2 = QObject()
    made = QOpcUaKeyPair(parent2)
    made = QOpcUaKeyPair()

  def test_generate_rsa_key(self) -> None:
    """What 'generateRsaKey' answers."""
    one, other = self.one, self.other
    #  void QOpcUaKeyPair::generateRsaKey(QOpcUaKeyPair::RsaKeyStrength
    #      strength)
    one.generateRsaKey(QOpcUaKeyPair.RsaKeyStrength.Bits1024)
    self.assertAnswer(one.type(), QOpcUaKeyPair.KeyType.Rsa)
    self.assertAnswer(one.hasPrivateKey(), True)
    other.generateRsaKey(QOpcUaKeyPair.RsaKeyStrength.Bits4096)
    self.assertAnswer(other.type(), QOpcUaKeyPair.KeyType.Rsa)
    self.assertAnswer(other.hasPrivateKey(), True)
