"""
TestQNetworkAccessManager asks each function of QNetworkAccessManager what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkCookieJar
from cutienator.QtNetwork import QNetworkProxy, QNetworkRequest

from tests.charon_test import CharonTest


class TestQNetworkAccessManager(CharonTest):
  """The functions of QNetworkAccessManager."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkAccessManager()
    self.other = QNetworkAccessManager()

  def test_proxy(self) -> None:
    """What 'proxy' answers."""
    one, other = self.one, self.other
    #  QNetworkProxy QNetworkAccessManager::proxy() const
    given = one.proxy()
    self.assertIs(type(given), QNetworkProxy)
    given = other.proxy()
    self.assertIs(type(given), QNetworkProxy)

  def test_proxy_factory(self) -> None:
    """What 'proxyFactory' answers."""
    one, other = self.one, self.other
    #  QNetworkProxyFactory *QNetworkAccessManager::proxyFactory() const
    self.assertIsNone(one.proxyFactory())
    self.assertIsNone(other.proxyFactory())

  def test_cache(self) -> None:
    """What 'cache' answers."""
    one, other = self.one, self.other
    #  QAbstractNetworkCache *QNetworkAccessManager::cache() const
    self.assertIsNone(one.cache())
    self.assertIsNone(other.cache())

  def test_cookie_jar(self) -> None:
    """What 'cookieJar' answers."""
    one, other = self.one, self.other
    #  QNetworkCookieJar *QNetworkAccessManager::cookieJar() const
    self.assertIs(type(one.cookieJar()), QNetworkCookieJar)
    self.assertIs(type(other.cookieJar()), QNetworkCookieJar)

  def test_is_strict_transport_security_enabled(self) -> None:
    """What 'isStrictTransportSecurityEnabled' answers."""
    one, other = self.one, self.other
    #  bool QNetworkAccessManager::isStrictTransportSecurityEnabled() const
    self.assertAnswer(one.isStrictTransportSecurityEnabled(), False)
    self.assertAnswer(other.isStrictTransportSecurityEnabled(), False)

  def test_redirect_policy(self) -> None:
    """What 'redirectPolicy' answers."""
    one, other = self.one, self.other
    #  QNetworkRequest::RedirectPolicy
    #      QNetworkAccessManager::redirectPolicy() const
    self.assertAnswer(
        one.redirectPolicy(),
        QNetworkRequest.RedirectPolicy.NoLessSafeRedirectPolicy)
    self.assertAnswer(
        other.redirectPolicy(),
        QNetworkRequest.RedirectPolicy.NoLessSafeRedirectPolicy)

  def test_auto_delete_replies(self) -> None:
    """What 'autoDeleteReplies' answers."""
    one, other = self.one, self.other
    #  bool QNetworkAccessManager::autoDeleteReplies() const
    self.assertAnswer(one.autoDeleteReplies(), False)
    self.assertAnswer(other.autoDeleteReplies(), False)

  def test_transfer_timeout(self) -> None:
    """What 'transferTimeout' answers."""
    one, other = self.one, self.other
    #  int QNetworkAccessManager::transferTimeout() const
    self.assertAnswer(one.transferTimeout(), 0)
    self.assertAnswer(other.transferTimeout(), 0)

  def test_set_proxy(self) -> None:
    """What 'setProxy' answers."""
    one, other = self.one, self.other
    #  void QNetworkAccessManager::setProxy(const QNetworkProxy &proxy)
    one.setProxy(
        QNetworkProxy(
            QNetworkProxy.ProxyType.Socks5Proxy,
            'Hello World',
            2,
            'abcdefgh',
            'x=1; y=2'))
    other.setProxy(QNetworkProxy())

  def test_set_cookie_jar(self) -> None:
    """What 'setCookieJar' answers."""
    one, other = self.one, self.other
    #  void QNetworkAccessManager::setCookieJar(QNetworkCookieJar *cookieJar)
    cookieJar = QNetworkCookieJar()
    one.setCookieJar(cookieJar)
    cookieJar2 = QNetworkCookieJar()
    other.setCookieJar(cookieJar2)

  def test_set_strict_transport_security_enabled(self) -> None:
    """What 'setStrictTransportSecurityEnabled' answers."""
    one, other = self.one, self.other
    #  void QNetworkAccessManager::setStrictTransportSecurityEnabled(bool
    #      enabled)
    one.setStrictTransportSecurityEnabled(True)
    self.assertAnswer(one.isStrictTransportSecurityEnabled(), True)
    other.setStrictTransportSecurityEnabled(False)

  def test_set_redirect_policy(self) -> None:
    """What 'setRedirectPolicy' answers."""
    one, other = self.one, self.other
    #  void QNetworkAccessManager::setRedirectPolicy(QNetworkRequest::Redirec
    #      tPolicy policy)
    one.setRedirectPolicy(
        QNetworkRequest.RedirectPolicy.NoLessSafeRedirectPolicy)
    other.setRedirectPolicy(
        QNetworkRequest.RedirectPolicy.UserVerifiedRedirectPolicy)
    self.assertAnswer(
        other.redirectPolicy(),
        QNetworkRequest.RedirectPolicy.UserVerifiedRedirectPolicy)

  def test_set_auto_delete_replies(self) -> None:
    """What 'setAutoDeleteReplies' answers."""
    one, other = self.one, self.other
    #  void QNetworkAccessManager::setAutoDeleteReplies(bool autoDelete)
    one.setAutoDeleteReplies(True)
    self.assertAnswer(one.autoDeleteReplies(), True)
    other.setAutoDeleteReplies(False)

  def test_set_transfer_timeout(self) -> None:
    """What 'setTransferTimeout' answers."""
    one, other = self.one, self.other
    #  void QNetworkAccessManager::setTransferTimeout(int timeout)
    one.setTransferTimeout(2)
    self.assertAnswer(one.transferTimeout(), 2)
    other.setTransferTimeout(3)
    self.assertAnswer(other.transferTimeout(), 3)

  def test_made(self) -> None:
    """What a new QNetworkAccessManager answers."""
    #  QNetworkAccessManager::QNetworkAccessManager(QObject *parent)
    parent = QObject()
    made = QNetworkAccessManager(parent)
    parent2 = QObject()
    made = QNetworkAccessManager(parent2)
    made = QNetworkAccessManager()

class TestQNetworkAccessManagerOfQt(TestQNetworkAccessManager):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
