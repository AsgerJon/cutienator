"""
TestQNetworkProxy asks each function of QNetworkProxy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QVariant
from cutienator.QtNetwork import QHttpHeaders, QNetworkProxy, QNetworkRequest

from tests.charon_test import CharonTest


class TestQNetworkProxy(CharonTest):
  """The functions of QNetworkProxy."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkProxy(
        QNetworkProxy.ProxyType.Socks5Proxy,
        'Hello World',
        2,
        'abcdefgh',
        'x=1; y=2')
    self.other = QNetworkProxy()

  def test_application_proxy(self) -> None:
    """What 'applicationProxy' answers."""
    #  QNetworkProxy QNetworkProxy::applicationProxy()
    given = QNetworkProxy.applicationProxy()
    self.assertIs(type(given), QNetworkProxy)
    self.assertAnswer(given.type(), QNetworkProxy.ProxyType.NoProxy)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QNetworkProxy::ProxyType QNetworkProxy::type() const
    self.assertAnswer(one.type(), QNetworkProxy.ProxyType.Socks5Proxy)
    self.assertAnswer(other.type(), QNetworkProxy.ProxyType.DefaultProxy)

  def test_capabilities(self) -> None:
    """What 'capabilities' answers."""
    one, other = self.one, self.other
    #  Capabilities QNetworkProxy::capabilities() const
    self.assertAnswer(
        one.capabilities(),
        QNetworkProxy.Capabilities.TunnelingCapability |
        QNetworkProxy.Capabilities.ListeningCapability |
        QNetworkProxy.Capabilities.UdpTunnelingCapability |
        QNetworkProxy.Capabilities.HostNameLookupCapability)
    self.assertAnswer(
        other.capabilities(),
        QNetworkProxy.Capabilities.TunnelingCapability |
        QNetworkProxy.Capabilities.ListeningCapability |
        QNetworkProxy.Capabilities.UdpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpListeningCapability)

  def test_is_caching_proxy(self) -> None:
    """What 'isCachingProxy' answers."""
    one, other = self.one, self.other
    #  bool QNetworkProxy::isCachingProxy() const
    self.assertAnswer(one.isCachingProxy(), False)
    self.assertAnswer(other.isCachingProxy(), False)

  def test_is_transparent_proxy(self) -> None:
    """What 'isTransparentProxy' answers."""
    one, other = self.one, self.other
    #  bool QNetworkProxy::isTransparentProxy() const
    self.assertAnswer(one.isTransparentProxy(), True)
    self.assertAnswer(other.isTransparentProxy(), True)

  def test_user(self) -> None:
    """What 'user' answers."""
    one, other = self.one, self.other
    #  QString QNetworkProxy::user() const
    self.assertAnswer(one.user(), 'abcdefgh')
    self.assertAnswer(other.user(), '')

  def test_password(self) -> None:
    """What 'password' answers."""
    one, other = self.one, self.other
    #  QString QNetworkProxy::password() const
    self.assertAnswer(one.password(), 'x=1; y=2')
    self.assertAnswer(other.password(), '')

  def test_host_name(self) -> None:
    """What 'hostName' answers."""
    one, other = self.one, self.other
    #  QString QNetworkProxy::hostName() const
    self.assertAnswer(one.hostName(), 'Hello World')
    self.assertAnswer(other.hostName(), '')

  def test_port(self) -> None:
    """What 'port' answers."""
    one, other = self.one, self.other
    #  quint16 QNetworkProxy::port() const
    self.assertAnswer(one.port(), 2)
    self.assertAnswer(other.port(), 0)

  def test_headers(self) -> None:
    """What 'headers' answers."""
    one = self.one
    #  QHttpHeaders QNetworkProxy::headers() const
    given = one.headers()
    self.assertIs(type(given), QHttpHeaders)

  def test_header(self) -> None:
    """What 'header' answers."""
    one = self.one
    #  QVariant QNetworkProxy::header(QNetworkRequest::KnownHeaders header)
    #      const
    self.assertAnswer(
        one.header(QNetworkRequest.KnownHeaders.ContentLengthHeader),
        QVariant())

  def test_has_raw_header(self) -> None:
    """What 'hasRawHeader' answers."""
    one = self.one
    #  bool QNetworkProxy::hasRawHeader(const QByteArray &headerName) const
    self.assertAnswer(one.hasRawHeader(QByteArray(b'Hello World')), False)
    self.assertAnswer(one.hasRawHeader(QByteArray(b'x=1; y=2')), False)

  def test_raw_header_list(self) -> None:
    """What 'rawHeaderList' answers."""
    one = self.one
    #  QList<QByteArray> QNetworkProxy::rawHeaderList() const
    self.assertAnswer(one.rawHeaderList(), QList[QByteArray]([]))

  def test_raw_header(self) -> None:
    """What 'rawHeader' answers."""
    one = self.one
    #  QByteArray QNetworkProxy::rawHeader(const QByteArray &headerName)
    #      const
    self.assertAnswer(
        one.rawHeader(QByteArray(b'Hello World')), QByteArray(b''))

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setType(QNetworkProxy::ProxyType type)
    one.setType(QNetworkProxy.ProxyType.Socks5Proxy)
    other.setType(QNetworkProxy.ProxyType.FtpCachingProxy)
    self.assertAnswer(other.type(), QNetworkProxy.ProxyType.FtpCachingProxy)
    self.assertAnswer(
        other.capabilities(),
        QNetworkProxy.Capabilities.CachingCapability |
        QNetworkProxy.Capabilities.HostNameLookupCapability)
    self.assertAnswer(other.isCachingProxy(), True)
    self.assertAnswer(other.isTransparentProxy(), False)

  def test_set_capabilities(self) -> None:
    """What 'setCapabilities' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setCapabilities(Capabilities capab)
    one.setCapabilities(QNetworkProxy.Capabilities.TunnelingCapability)
    self.assertAnswer(
        one.capabilities(), QNetworkProxy.Capabilities.TunnelingCapability)
    other.setCapabilities(QNetworkProxy.Capabilities.SctpListeningCapability)
    self.assertAnswer(
        other.capabilities(),
        QNetworkProxy.Capabilities.SctpListeningCapability)
    self.assertAnswer(other.isTransparentProxy(), False)

  def test_set_user(self) -> None:
    """What 'setUser' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setUser(const QString &userName)
    one.setUser('Hello World')
    self.assertAnswer(one.user(), 'Hello World')
    other.setUser('abcdefgh')
    self.assertAnswer(other.user(), 'abcdefgh')

  def test_set_password(self) -> None:
    """What 'setPassword' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setPassword(const QString &password)
    one.setPassword('Hello World')
    self.assertAnswer(one.password(), 'Hello World')
    other.setPassword('abcdefgh')
    self.assertAnswer(other.password(), 'abcdefgh')

  def test_set_host_name(self) -> None:
    """What 'setHostName' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setHostName(const QString &hostName)
    one.setHostName('Hello World')
    other.setHostName('abcdefgh')
    self.assertAnswer(other.hostName(), 'abcdefgh')

  def test_set_port(self) -> None:
    """What 'setPort' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setPort(quint16 port)
    one.setPort(2)
    other.setPort(3)
    self.assertAnswer(other.port(), 3)

  def test_set_headers(self) -> None:
    """What 'setHeaders' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setHeaders(const QHttpHeaders &newHeaders)
    one.setHeaders(QHttpHeaders())
    other.setHeaders(QHttpHeaders())

  def test_set_header(self) -> None:
    """What 'setHeader' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setHeader(QNetworkRequest::KnownHeaders header,
    #      const QVariant &value)
    one.setHeader(
        QNetworkRequest.KnownHeaders.ContentLengthHeader, QVariant(5))
    other.setHeader(
        QNetworkRequest.KnownHeaders.IfNoneMatchHeader, QVariant('12'))

  def test_set_raw_header(self) -> None:
    """What 'setRawHeader' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::setRawHeader(const QByteArray &headerName, const
    #      QByteArray &value)
    one.setRawHeader(QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    other.setRawHeader(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNetworkProxy::operator==(const QNetworkProxy &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QNetworkProxy(
            QNetworkProxy.ProxyType.Socks5Proxy,
            'Hello World',
            2,
            'abcdefgh',
            'x=1; y=2'),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QNetworkProxy::operator!=(const QNetworkProxy &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QNetworkProxy(
            QNetworkProxy.ProxyType.Socks5Proxy,
            'Hello World',
            2,
            'abcdefgh',
            'x=1; y=2'),
        True)

  def test_made(self) -> None:
    """What a new QNetworkProxy answers."""
    one, other = self.one, self.other
    #  QNetworkProxy::QNetworkProxy()
    made = QNetworkProxy()
    self.assertAnswer(made.type(), QNetworkProxy.ProxyType.DefaultProxy)
    self.assertAnswer(
        made.capabilities(),
        QNetworkProxy.Capabilities.TunnelingCapability |
        QNetworkProxy.Capabilities.ListeningCapability |
        QNetworkProxy.Capabilities.UdpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpListeningCapability)
    self.assertAnswer(made.user(), '')
    self.assertAnswer(made.password(), '')
    self.assertAnswer(made.hostName(), '')
    self.assertAnswer(made.port(), 0)
    #  QNetworkProxy::QNetworkProxy(ProxyType type, const QString &hostName,
    #      quint16 port, const QString &user, const QString &password)
    made = QNetworkProxy(
        QNetworkProxy.ProxyType.Socks5Proxy,
        'Hello World',
        2,
        'abcdefgh',
        'x=1; y=2')
    made = QNetworkProxy(
        QNetworkProxy.ProxyType.FtpCachingProxy,
        'abcdefgh',
        3,
        'x=1; y=2',
        'Hello World')
    self.assertAnswer(made.type(), QNetworkProxy.ProxyType.FtpCachingProxy)
    self.assertAnswer(
        made.capabilities(),
        QNetworkProxy.Capabilities.CachingCapability |
        QNetworkProxy.Capabilities.HostNameLookupCapability)
    self.assertAnswer(made.isCachingProxy(), True)
    self.assertAnswer(made.isTransparentProxy(), False)
    self.assertAnswer(made.user(), 'x=1; y=2')
    self.assertAnswer(made.password(), 'Hello World')
    self.assertAnswer(made.hostName(), 'abcdefgh')
    self.assertAnswer(made.port(), 3)
    made = QNetworkProxy(QNetworkProxy.ProxyType.Socks5Proxy)
    self.assertAnswer(made.user(), '')
    self.assertAnswer(made.password(), '')
    self.assertAnswer(made.hostName(), '')
    self.assertAnswer(made.port(), 0)
    made = QNetworkProxy(QNetworkProxy.ProxyType.Socks5Proxy, 'Hello World')
    self.assertAnswer(made.user(), '')
    self.assertAnswer(made.password(), '')
    self.assertAnswer(made.port(), 0)
    made = QNetworkProxy(
        QNetworkProxy.ProxyType.Socks5Proxy, 'Hello World', 2)
    self.assertAnswer(made.user(), '')
    self.assertAnswer(made.password(), '')
    made = QNetworkProxy(
        QNetworkProxy.ProxyType.Socks5Proxy, 'Hello World', 2, 'abcdefgh')
    self.assertAnswer(made.password(), '')
    #  QNetworkProxy::QNetworkProxy(const QNetworkProxy &other)
    made = QNetworkProxy(other)
    self.assertAnswer(made.type(), QNetworkProxy.ProxyType.DefaultProxy)
    self.assertAnswer(
        made.capabilities(),
        QNetworkProxy.Capabilities.TunnelingCapability |
        QNetworkProxy.Capabilities.ListeningCapability |
        QNetworkProxy.Capabilities.UdpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpListeningCapability)
    self.assertAnswer(made.user(), '')
    self.assertAnswer(made.password(), '')
    self.assertAnswer(made.hostName(), '')
    self.assertAnswer(made.port(), 0)
    made = QNetworkProxy(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxy::swap(QNetworkProxy &other)
    one.swap(other)
    self.assertAnswer(one.type(), QNetworkProxy.ProxyType.DefaultProxy)
    self.assertAnswer(
        one.capabilities(),
        QNetworkProxy.Capabilities.TunnelingCapability |
        QNetworkProxy.Capabilities.ListeningCapability |
        QNetworkProxy.Capabilities.UdpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpTunnelingCapability |
        QNetworkProxy.Capabilities.SctpListeningCapability)
    self.assertAnswer(one.user(), '')
    self.assertAnswer(one.password(), '')
    self.assertAnswer(one.hostName(), '')
    self.assertAnswer(one.port(), 0)
    other.swap(one)
