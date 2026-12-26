"""
TestQOAuth1Signature asks each function of QOAuth1Signature what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QStringList, QUrl, QUrlQuery
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetworkAuth import QOAuth1Signature

from tests.charon_test import CharonTest


class TestQOAuth1Signature(CharonTest):
  """The functions of QOAuth1Signature."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuth1Signature()
    self.other = QOAuth1Signature()

  def test_http_request_method(self) -> None:
    """What 'httpRequestMethod' answers."""
    one, other = self.one, self.other
    #  HttpRequestMethod QOAuth1Signature::httpRequestMethod() const
    self.assertAnswer(
        one.httpRequestMethod(), QOAuth1Signature.HttpRequestMethod.Post)
    self.assertAnswer(
        other.httpRequestMethod(), QOAuth1Signature.HttpRequestMethod.Post)

  def test_custom_method_string(self) -> None:
    """What 'customMethodString' answers."""
    one, other = self.one, self.other
    #  QByteArray QOAuth1Signature::customMethodString() const
    self.assertAnswer(one.customMethodString(), QByteArray(b''))
    self.assertAnswer(other.customMethodString(), QByteArray(b''))

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QOAuth1Signature::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_keys(self) -> None:
    """What 'keys' answers."""
    one, other = self.one, self.other
    #  QList<QString> QOAuth1Signature::keys() const
    self.assertAnswer(one.keys(), QStringList([]))
    self.assertAnswer(other.keys(), QStringList([]))

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOAuth1Signature::value(const QString &key, const QVariant
    #      &defaultValue) const
    self.assertAnswer(one.value('Hello World', QVariant(5)), QVariant(5))
    self.assertAnswer(
        other.value('abcdefgh', QVariant('12')), QVariant('12'))
    self.assertAnswer(one.value('Hello World'), QVariant())

  def test_client_shared_key(self) -> None:
    """What 'clientSharedKey' answers."""
    one, other = self.one, self.other
    #  QString QOAuth1Signature::clientSharedKey() const
    self.assertAnswer(one.clientSharedKey(), '')
    self.assertAnswer(other.clientSharedKey(), '')

  def test_token_secret(self) -> None:
    """What 'tokenSecret' answers."""
    one, other = self.one, self.other
    #  QString QOAuth1Signature::tokenSecret() const
    self.assertAnswer(one.tokenSecret(), '')
    self.assertAnswer(other.tokenSecret(), '')

  def test_hmac_sha1(self) -> None:
    """What 'hmacSha1' answers."""
    one, other = self.one, self.other
    #  QByteArray QOAuth1Signature::hmacSha1() const
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(
            b'\x8b",>\x05\x03\xb6\xb0\x9b\xc1E\xac"\x06\x9a\xc7g\xe2MZ'))
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(
            b'\x8b",>\x05\x03\xb6\xb0\x9b\xc1E\xac"\x06\x9a\xc7g\xe2MZ'))

  def test_rsa_sha1(self) -> None:
    """What 'rsaSha1' answers."""
    one, other = self.one, self.other
    #  QByteArray QOAuth1Signature::rsaSha1() const
    self.assertAnswer(one.rsaSha1(), QByteArray(b''))
    self.assertAnswer(other.rsaSha1(), QByteArray(b''))

  def test_plain_text(self) -> None:
    """What 'plainText' answers."""
    one, other = self.one, self.other
    #  QByteArray QOAuth1Signature::plainText() const
    self.assertAnswer(one.plainText(), QByteArray(b'&'))
    self.assertAnswer(other.plainText(), QByteArray(b'&'))
    #  QByteArray QOAuth1Signature::plainText(const QString
    #      &clientSharedSecret, const QString &tokenSecret)
    self.assertAnswer(
        QOAuth1Signature.plainText('Hello World', 'abcdefgh'),
        QByteArray(b'Hello World&abcdefgh'))
    self.assertAnswer(
        QOAuth1Signature.plainText('abcdefgh', 'x=1; y=2'),
        QByteArray(b'abcdefgh&x=1; y=2'))

  def test_set_http_request_method(self) -> None:
    """What 'setHttpRequestMethod' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::setHttpRequestMethod(HttpRequestMethod method)
    one.setHttpRequestMethod(QOAuth1Signature.HttpRequestMethod.Head)
    self.assertAnswer(
        one.httpRequestMethod(), QOAuth1Signature.HttpRequestMethod.Head)
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(
            b'\xf61p\t\xaaX\xcd3=\xd9\xad\x06\x81\x9dKO\xe5\xb1x\xca'))
    other.setHttpRequestMethod(QOAuth1Signature.HttpRequestMethod.Custom)
    self.assertAnswer(
        other.httpRequestMethod(), QOAuth1Signature.HttpRequestMethod.Custom)
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(
            b"\x9d\xff\xd9\x1eFQNX\xf4\xc7\xc5\x83\x9cV\xaf/\x14X'\x17"))

  def test_set_custom_method_string(self) -> None:
    """What 'setCustomMethodString' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::setCustomMethodString(const QByteArray &verb)
    one.setCustomMethodString(QByteArray(b'Hello World'))
    self.assertAnswer(
        one.httpRequestMethod(), QOAuth1Signature.HttpRequestMethod.Custom)
    self.assertAnswer(one.customMethodString(), QByteArray(b'Hello World'))
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(
            b'\xc4|\x99Q\x13\x97.\x93\xad\xe6\x0e\x15\xeb4E5\x94\xd4Uo'))
    other.setCustomMethodString(QByteArray(b'abcdefgh'))
    self.assertAnswer(
        other.httpRequestMethod(), QOAuth1Signature.HttpRequestMethod.Custom)
    self.assertAnswer(other.customMethodString(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(
            b'\xee\xb9\xc2j5c\xc5\x8d\xe6|\xf8\xc2,z\nF\x04\xfd\xcb\xbb'))

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::setUrl(const QUrl &url)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(
            b"\xfb\x98\xe1\x96\x1eW\xd0u<\xc6'Zg\xdd\x9c\x86\xda\x10_\x95"))
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(
            b'\xad\xd6>Z\xf7\x16\xdd+W[\xa4\x15\x9b.\xb1\x1a\xc9\x1cL\xf4'))

  def test_set_client_shared_key(self) -> None:
    """What 'setClientSharedKey' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::setClientSharedKey(const QString &secret)
    one.setClientSharedKey('Hello World')
    self.assertAnswer(one.clientSharedKey(), 'Hello World')
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(b'piID\x04\x7f\xe7\x83\xac\xad\xc7\xc0\xf27C\xf2#v\xd0_'))
    self.assertAnswer(one.plainText(), QByteArray(b'Hello World&'))
    other.setClientSharedKey('abcdefgh')
    self.assertAnswer(other.clientSharedKey(), 'abcdefgh')
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(
            b'b\x05\xcbd\x0f\xed\xc85\xd1\xbb\x9e\x84\xb2\x9d`<\x97y\xa1'
            b'\x9a'))
    self.assertAnswer(other.plainText(), QByteArray(b'abcdefgh&'))

  def test_set_token_secret(self) -> None:
    """What 'setTokenSecret' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::setTokenSecret(const QString &secret)
    one.setTokenSecret('Hello World')
    self.assertAnswer(one.tokenSecret(), 'Hello World')
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(
            b'\xb6$\xef\xec\xfe\xb7\xcf*}\x0e~G\xfe"Z\x84\x86\\\xb7\x87'))
    self.assertAnswer(one.plainText(), QByteArray(b'&Hello World'))
    other.setTokenSecret('abcdefgh')
    self.assertAnswer(other.tokenSecret(), 'abcdefgh')
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(
            b'\xceS\x10v\xe4\xd1\xb2\x03\x15\xfe\xcen\x16M\x04\x94\xb7\xb4'
            b'\x05='))
    self.assertAnswer(other.plainText(), QByteArray(b'&abcdefgh'))

  def test_made(self) -> None:
    """What a new QOAuth1Signature answers."""
    one, other = self.one, self.other
    #  QOAuth1Signature::QOAuth1Signature(const QOAuth1Signature &other)
    made = QOAuth1Signature(other)
    made = QOAuth1Signature(one)

  def test_add_request_body(self) -> None:
    """What 'addRequestBody' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::addRequestBody(const QUrlQuery &body)
    one.addRequestBody(QUrlQuery('a=1&b=2&abcdefgh=x'))
    self.assertAnswer(one.keys(), QStringList(['a', 'abcdefgh', 'b']))
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(
            b'\x9a\xad\xf5-\xe1\xc1\xe0\xc3\x0fC\xea\xe2\xe0j4\xec\x1e\xcf'
            b'\xe6}'))
    other.addRequestBody(QUrlQuery('b=5'))
    self.assertAnswer(other.keys(), QStringList(['b']))
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(b'!T\xc2@W\xb6\x8eh\xd8\xfe\xdf\xac/*\x96\xce\xecF\xc0:'))

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::insert(const QString &key, const QVariant
    #      &value)
    one.insert('Hello World', QVariant(5))
    self.assertAnswer(one.keys(), QStringList(['Hello World']))
    self.assertAnswer(
        one.hmacSha1(),
        QByteArray(b';\xe7\xb6\xbfiX(N\r\x9c@\xce\xb8\x92xl\xe0!V}'))
    other.insert('abcdefgh', QVariant('12'))
    self.assertAnswer(other.keys(), QStringList(['abcdefgh']))
    self.assertAnswer(
        other.hmacSha1(),
        QByteArray(
            b'\xf7~:\xbbaE\xf2e\xa3|\xb3\x99\xd2\x90n\x0b\x9d\xe3/\xb5'))

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  QVariant QOAuth1Signature::take(const QString &key)
    self.assertAnswer(one.take('Hello World'), QVariant())
    self.assertAnswer(other.take('abcdefgh'), QVariant())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOAuth1Signature::swap(QOAuth1Signature &other)
    one.swap(other)
    other.swap(one)
