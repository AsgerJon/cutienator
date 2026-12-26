"""
TestQSslPreSharedKeyAuthenticator asks each function of
QSslPreSharedKeyAuthenticator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNetwork import QSslPreSharedKeyAuthenticator

from tests.charon_test import CharonTest


class TestQSslPreSharedKeyAuthenticator(CharonTest):
  """The functions of QSslPreSharedKeyAuthenticator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslPreSharedKeyAuthenticator()
    self.other = QSslPreSharedKeyAuthenticator()

  def test_identity_hint(self) -> None:
    """What 'identityHint' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslPreSharedKeyAuthenticator::identityHint() const
    self.assertAnswer(one.identityHint(), QByteArray(b''))
    self.assertAnswer(other.identityHint(), QByteArray(b''))

  def test_identity(self) -> None:
    """What 'identity' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslPreSharedKeyAuthenticator::identity() const
    self.assertAnswer(one.identity(), QByteArray(b''))
    self.assertAnswer(other.identity(), QByteArray(b''))

  def test_maximum_identity_length(self) -> None:
    """What 'maximumIdentityLength' answers."""
    one, other = self.one, self.other
    #  int QSslPreSharedKeyAuthenticator::maximumIdentityLength() const
    self.assertAnswer(one.maximumIdentityLength(), 0)
    self.assertAnswer(other.maximumIdentityLength(), 0)

  def test_pre_shared_key(self) -> None:
    """What 'preSharedKey' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslPreSharedKeyAuthenticator::preSharedKey() const
    self.assertAnswer(one.preSharedKey(), QByteArray(b''))
    self.assertAnswer(other.preSharedKey(), QByteArray(b''))

  def test_maximum_pre_shared_key_length(self) -> None:
    """What 'maximumPreSharedKeyLength' answers."""
    one, other = self.one, self.other
    #  int QSslPreSharedKeyAuthenticator::maximumPreSharedKeyLength() const
    self.assertAnswer(one.maximumPreSharedKeyLength(), 0)
    self.assertAnswer(other.maximumPreSharedKeyLength(), 0)

  def test_set_identity(self) -> None:
    """What 'setIdentity' answers."""
    one, other = self.one, self.other
    #  void QSslPreSharedKeyAuthenticator::setIdentity(const QByteArray
    #      &identity)
    one.setIdentity(QByteArray(b'Hello World'))
    self.assertAnswer(one.identity(), QByteArray(b'Hello World'))
    other.setIdentity(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.identity(), QByteArray(b'abcdefgh'))

  def test_set_pre_shared_key(self) -> None:
    """What 'setPreSharedKey' answers."""
    one, other = self.one, self.other
    #  void QSslPreSharedKeyAuthenticator::setPreSharedKey(const QByteArray
    #      &preSharedKey)
    one.setPreSharedKey(QByteArray(b'Hello World'))
    self.assertAnswer(one.preSharedKey(), QByteArray(b'Hello World'))
    other.setPreSharedKey(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.preSharedKey(), QByteArray(b'abcdefgh'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QSslPreSharedKeyAuthenticator &lhs, const
    #      QSslPreSharedKeyAuthenticator &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSslPreSharedKeyAuthenticator(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QSslPreSharedKeyAuthenticator &lhs, const
    #      QSslPreSharedKeyAuthenticator &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSslPreSharedKeyAuthenticator(), False)

  def test_made(self) -> None:
    """What a new QSslPreSharedKeyAuthenticator answers."""
    one, other = self.one, self.other
    #  QSslPreSharedKeyAuthenticator::QSslPreSharedKeyAuthenticator()
    made = QSslPreSharedKeyAuthenticator()
    #  QSslPreSharedKeyAuthenticator::QSslPreSharedKeyAuthenticator(const
    #      QSslPreSharedKeyAuthenticator &authenticator)
    made = QSslPreSharedKeyAuthenticator(other)
    made = QSslPreSharedKeyAuthenticator(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslPreSharedKeyAuthenticator::swap(QSslPreSharedKeyAuthenticator
    #      &other)
    one.swap(other)
    other.swap(one)
