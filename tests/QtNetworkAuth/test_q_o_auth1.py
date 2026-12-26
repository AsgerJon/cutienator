"""
TestQOAuth1 asks each function of QOAuth1 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetworkAuth import QOAuth1

from tests.charon_test import CharonTest


class TestQOAuth1(CharonTest):
  """The functions of QOAuth1."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuth1()
    self.other = QOAuth1()

  def test_client_shared_secret(self) -> None:
    """What 'clientSharedSecret' answers."""
    one, other = self.one, self.other
    #  QString QOAuth1::clientSharedSecret() const
    self.assertAnswer(one.clientSharedSecret(), '')
    self.assertAnswer(other.clientSharedSecret(), '')

  def test_token_secret(self) -> None:
    """What 'tokenSecret' answers."""
    one, other = self.one, self.other
    #  QString QOAuth1::tokenSecret() const
    self.assertAnswer(one.tokenSecret(), '')
    self.assertAnswer(other.tokenSecret(), '')

  def test_temporary_credentials_url(self) -> None:
    """What 'temporaryCredentialsUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QOAuth1::temporaryCredentialsUrl() const
    self.assertAnswer(one.temporaryCredentialsUrl(), QUrl())
    self.assertAnswer(other.temporaryCredentialsUrl(), QUrl())

  def test_token_credentials_url(self) -> None:
    """What 'tokenCredentialsUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QOAuth1::tokenCredentialsUrl() const
    self.assertAnswer(one.tokenCredentialsUrl(), QUrl())
    self.assertAnswer(other.tokenCredentialsUrl(), QUrl())

  def test_signature_method(self) -> None:
    """What 'signatureMethod' answers."""
    one, other = self.one, self.other
    #  SignatureMethod QOAuth1::signatureMethod() const
    self.assertAnswer(
        one.signatureMethod(), QOAuth1.SignatureMethod.Hmac_Sha1)
    self.assertAnswer(
        other.signatureMethod(), QOAuth1.SignatureMethod.Hmac_Sha1)

  def test_set_client_shared_secret(self) -> None:
    """What 'setClientSharedSecret' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::setClientSharedSecret(const QString &clientSharedSecret)
    one.setClientSharedSecret('Hello World')
    self.assertAnswer(one.clientSharedSecret(), 'Hello World')
    self.assertAnswer(one.clientCredentials(), ('', 'Hello World'))
    other.setClientSharedSecret('abcdefgh')
    self.assertAnswer(other.clientSharedSecret(), 'abcdefgh')
    self.assertAnswer(other.clientCredentials(), ('', 'abcdefgh'))

  def test_set_client_credentials(self) -> None:
    """What 'setClientCredentials' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::setClientCredentials(const QString &clientIdentifier,
    #      const QString &clientSharedSecret)
    one.setClientCredentials('Hello World', 'abcdefgh')
    self.assertAnswer(one.clientSharedSecret(), 'abcdefgh')
    self.assertAnswer(one.clientCredentials(), ('Hello World', 'abcdefgh'))
    other.setClientCredentials('abcdefgh', 'x=1; y=2')
    self.assertAnswer(other.clientSharedSecret(), 'x=1; y=2')
    self.assertAnswer(other.clientCredentials(), ('abcdefgh', 'x=1; y=2'))

  def test_set_token_secret(self) -> None:
    """What 'setTokenSecret' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::setTokenSecret(const QString &tokenSecret)
    one.setTokenSecret('Hello World')
    self.assertAnswer(one.tokenSecret(), 'Hello World')
    self.assertAnswer(one.tokenCredentials(), ('', 'Hello World'))
    other.setTokenSecret('abcdefgh')
    self.assertAnswer(other.tokenSecret(), 'abcdefgh')
    self.assertAnswer(other.tokenCredentials(), ('', 'abcdefgh'))

  def test_set_token_credentials(self) -> None:
    """What 'setTokenCredentials' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::setTokenCredentials(const QString &token, const QString
    #      &tokenSecret)
    one.setTokenCredentials('Hello World', 'abcdefgh')
    self.assertAnswer(one.tokenSecret(), 'abcdefgh')
    self.assertAnswer(one.tokenCredentials(), ('Hello World', 'abcdefgh'))
    other.setTokenCredentials('abcdefgh', 'x=1; y=2')
    self.assertAnswer(other.tokenSecret(), 'x=1; y=2')
    self.assertAnswer(other.tokenCredentials(), ('abcdefgh', 'x=1; y=2'))

  def test_set_temporary_credentials_url(self) -> None:
    """What 'setTemporaryCredentialsUrl' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::setTemporaryCredentialsUrl(const QUrl &url)
    one.setTemporaryCredentialsUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.temporaryCredentialsUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setTemporaryCredentialsUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.temporaryCredentialsUrl(), QUrl('file:///home/me/notes.txt'))

  def test_set_token_credentials_url(self) -> None:
    """What 'setTokenCredentialsUrl' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::setTokenCredentialsUrl(const QUrl &url)
    one.setTokenCredentialsUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.tokenCredentialsUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setTokenCredentialsUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.tokenCredentialsUrl(), QUrl('file:///home/me/notes.txt'))

  def test_set_signature_method(self) -> None:
    """What 'setSignatureMethod' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::setSignatureMethod(SignatureMethod value)
    one.setSignatureMethod(QOAuth1.SignatureMethod.Rsa_Sha1)
    self.assertAnswer(
        one.signatureMethod(), QOAuth1.SignatureMethod.Rsa_Sha1)
    other.setSignatureMethod(QOAuth1.SignatureMethod.PlainText)
    self.assertAnswer(
        other.signatureMethod(), QOAuth1.SignatureMethod.PlainText)

  def test_made(self) -> None:
    """What a new QOAuth1 answers."""
    #  QOAuth1::QOAuth1(QObject *parent)
    parent = QObject()
    made = QOAuth1(parent)
    parent2 = QObject()
    made = QOAuth1(parent2)
    made = QOAuth1()

  def test_signature_method_changed(self) -> None:
    """What 'signatureMethodChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::signatureMethodChanged(QOAuth1::SignatureMethod method)
    self.assertEmits(
        one.signatureMethodChanged,
        (QOAuth1.SignatureMethod.Rsa_Sha1,),
        (QOAuth1.SignatureMethod.Rsa_Sha1,))
    self.assertEmits(
        other.signatureMethodChanged,
        (QOAuth1.SignatureMethod.PlainText,),
        (QOAuth1.SignatureMethod.PlainText,))

  def test_client_shared_secret_changed(self) -> None:
    """What 'clientSharedSecretChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::clientSharedSecretChanged(const QString &credential)
    self.assertEmits(
        one.clientSharedSecretChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.clientSharedSecretChanged, ('abcdefgh',), ('abcdefgh',))

  def test_token_secret_changed(self) -> None:
    """What 'tokenSecretChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::tokenSecretChanged(const QString &token)
    self.assertEmits(
        one.tokenSecretChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.tokenSecretChanged, ('abcdefgh',), ('abcdefgh',))

  def test_temporary_credentials_url_changed(self) -> None:
    """What 'temporaryCredentialsUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::temporaryCredentialsUrlChanged(const QUrl &url)
    self.assertEmits(
        one.temporaryCredentialsUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.temporaryCredentialsUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_token_credentials_url_changed(self) -> None:
    """What 'tokenCredentialsUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth1::tokenCredentialsUrlChanged(const QUrl &url)
    self.assertEmits(
        one.tokenCredentialsUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.tokenCredentialsUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_client_credentials(self) -> None:
    """What 'clientCredentials' answers."""
    one, other = self.one, self.other
    #  std::pair<QString, QString> QOAuth1::clientCredentials() const
    self.assertAnswer(one.clientCredentials(), ('', ''))
    self.assertAnswer(other.clientCredentials(), ('', ''))

  def test_token_credentials(self) -> None:
    """What 'tokenCredentials' answers."""
    one, other = self.one, self.other
    #  std::pair<QString, QString> QOAuth1::tokenCredentials() const
    self.assertAnswer(one.tokenCredentials(), ('', ''))
    self.assertAnswer(other.tokenCredentials(), ('', ''))

class TestQOAuth1OfQt(TestQOAuth1):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
