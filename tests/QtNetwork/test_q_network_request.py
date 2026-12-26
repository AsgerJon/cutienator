"""
TestQNetworkRequest asks each function of QNetworkRequest what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QObject, QUrl, QVariant
from cutienator.QtNetwork import QHttp1Configuration, QHttp2Configuration
from cutienator.QtNetwork import QHttpHeaders, QNetworkRequest
from cutienator.QtNetwork import QSslConfiguration

from tests.charon_test import CharonTest


class TestQNetworkRequest(CharonTest):
  """The functions of QNetworkRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.other = QNetworkRequest()

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QNetworkRequest::url() const
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(other.url(), QUrl())

  def test_headers(self) -> None:
    """What 'headers' answers."""
    one, other = self.one, self.other
    #  QHttpHeaders QNetworkRequest::headers() const
    given = one.headers()
    self.assertIs(type(given), QHttpHeaders)
    given = other.headers()
    self.assertIs(type(given), QHttpHeaders)

  def test_header(self) -> None:
    """What 'header' answers."""
    one, other = self.one, self.other
    #  QVariant QNetworkRequest::header(KnownHeaders header) const
    self.assertAnswer(
        one.header(QNetworkRequest.KnownHeaders.ContentLengthHeader),
        QVariant())
    self.assertAnswer(
        other.header(QNetworkRequest.KnownHeaders.IfNoneMatchHeader),
        QVariant())

  def test_has_raw_header(self) -> None:
    """What 'hasRawHeader' answers."""
    one, other = self.one, self.other
    #  bool QNetworkRequest::hasRawHeader(QAnyStringView headerName) const
    self.assertAnswer(one.hasRawHeader('Hello World'), False)
    self.assertAnswer(other.hasRawHeader('abcdefgh'), False)
    self.assertAnswer(one.hasRawHeader('x=1; y=2'), False)
    self.assertAnswer(other.hasRawHeader('Hello World'), False)

  def test_raw_header_list(self) -> None:
    """What 'rawHeaderList' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QNetworkRequest::rawHeaderList() const
    self.assertAnswer(one.rawHeaderList(), QList[QByteArray]([]))
    self.assertAnswer(other.rawHeaderList(), QList[QByteArray]([]))

  def test_raw_header(self) -> None:
    """What 'rawHeader' answers."""
    one, other = self.one, self.other
    #  QByteArray QNetworkRequest::rawHeader(QAnyStringView headerName) const
    self.assertAnswer(one.rawHeader('Hello World'), QByteArray(b''))
    self.assertAnswer(other.rawHeader('abcdefgh'), QByteArray(b''))

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QVariant QNetworkRequest::attribute(Attribute code, const QVariant
    #      &defaultValue) const
    self.assertAnswer(
        one.attribute(
            QNetworkRequest.Attribute.HttpReasonPhraseAttribute,
            QVariant(5)),
        QVariant(5))
    self.assertAnswer(
        other.attribute(QNetworkRequest.Attribute.UserMax, QVariant('12')),
        QVariant('12'))
    self.assertAnswer(
        one.attribute(QNetworkRequest.Attribute.HttpReasonPhraseAttribute),
        QVariant())

  def test_ssl_configuration(self) -> None:
    """What 'sslConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QNetworkRequest::sslConfiguration() const
    given = one.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)
    given = other.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)

  def test_originating_object(self) -> None:
    """What 'originatingObject' answers."""
    one, other = self.one, self.other
    #  QObject *QNetworkRequest::originatingObject() const
    self.assertIsNone(one.originatingObject())
    self.assertIsNone(other.originatingObject())

  def test_priority(self) -> None:
    """What 'priority' answers."""
    one, other = self.one, self.other
    #  Priority QNetworkRequest::priority() const
    self.assertAnswer(
        one.priority(), QNetworkRequest.Priority.NormalPriority)
    self.assertAnswer(
        other.priority(), QNetworkRequest.Priority.NormalPriority)

  def test_maximum_redirects_allowed(self) -> None:
    """What 'maximumRedirectsAllowed' answers."""
    one, other = self.one, self.other
    #  int QNetworkRequest::maximumRedirectsAllowed() const
    self.assertAnswer(one.maximumRedirectsAllowed(), 50)
    self.assertAnswer(other.maximumRedirectsAllowed(), 50)

  def test_peer_verify_name(self) -> None:
    """What 'peerVerifyName' answers."""
    one, other = self.one, self.other
    #  QString QNetworkRequest::peerVerifyName() const
    self.assertAnswer(one.peerVerifyName(), '')
    self.assertAnswer(other.peerVerifyName(), '')

  def test_http1_configuration(self) -> None:
    """What 'http1Configuration' answers."""
    one, other = self.one, self.other
    #  QHttp1Configuration QNetworkRequest::http1Configuration() const
    given = one.http1Configuration()
    self.assertIs(type(given), QHttp1Configuration)
    given = other.http1Configuration()
    self.assertIs(type(given), QHttp1Configuration)

  def test_http2_configuration(self) -> None:
    """What 'http2Configuration' answers."""
    one, other = self.one, self.other
    #  QHttp2Configuration QNetworkRequest::http2Configuration() const
    given = one.http2Configuration()
    self.assertIs(type(given), QHttp2Configuration)
    self.assertAnswer(given.sessionReceiveWindowSize(), 2147483647)
    self.assertAnswer(given.streamReceiveWindowSize(), 214748364)
    given = other.http2Configuration()
    self.assertIs(type(given), QHttp2Configuration)
    self.assertAnswer(given.sessionReceiveWindowSize(), 2147483647)
    self.assertAnswer(given.streamReceiveWindowSize(), 214748364)

  def test_decompressed_safety_check_threshold(self) -> None:
    """What 'decompressedSafetyCheckThreshold' answers."""
    one, other = self.one, self.other
    #  qint64 QNetworkRequest::decompressedSafetyCheckThreshold() const
    self.assertAnswer(one.decompressedSafetyCheckThreshold(), 10485760)
    self.assertAnswer(other.decompressedSafetyCheckThreshold(), 10485760)

  def test_tcp_keep_alive_idle_time_before_probes(self) -> None:
    """What 'tcpKeepAliveIdleTimeBeforeProbes' answers."""
    one, other = self.one, self.other
    #  std::chrono::seconds
    #      QNetworkRequest::tcpKeepAliveIdleTimeBeforeProbes() const
    self.assertAnswer(one.tcpKeepAliveIdleTimeBeforeProbes(), 0)
    self.assertAnswer(other.tcpKeepAliveIdleTimeBeforeProbes(), 0)

  def test_tcp_keep_alive_interval_between_probes(self) -> None:
    """What 'tcpKeepAliveIntervalBetweenProbes' answers."""
    one, other = self.one, self.other
    #  std::chrono::seconds
    #      QNetworkRequest::tcpKeepAliveIntervalBetweenProbes() const
    self.assertAnswer(one.tcpKeepAliveIntervalBetweenProbes(), 0)
    self.assertAnswer(other.tcpKeepAliveIntervalBetweenProbes(), 0)

  def test_tcp_keep_alive_probe_count(self) -> None:
    """What 'tcpKeepAliveProbeCount' answers."""
    one, other = self.one, self.other
    #  int QNetworkRequest::tcpKeepAliveProbeCount() const
    self.assertAnswer(one.tcpKeepAliveProbeCount(), 0)
    self.assertAnswer(other.tcpKeepAliveProbeCount(), 0)

  def test_transfer_timeout(self) -> None:
    """What 'transferTimeout' answers."""
    one, other = self.one, self.other
    #  int QNetworkRequest::transferTimeout() const
    self.assertAnswer(one.transferTimeout(), 0)
    self.assertAnswer(other.transferTimeout(), 0)

  def test_transfer_timeout_as_duration(self) -> None:
    """What 'transferTimeoutAsDuration' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QNetworkRequest::transferTimeoutAsDuration()
    #      const
    self.assertAnswer(one.transferTimeoutAsDuration(), 0)
    self.assertAnswer(other.transferTimeoutAsDuration(), 0)

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setUrl(const QUrl &url)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))

  def test_set_headers(self) -> None:
    """What 'setHeaders' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setHeaders(const QHttpHeaders &newHeaders)
    one.setHeaders(QHttpHeaders())
    other.setHeaders(QHttpHeaders())

  def test_set_header(self) -> None:
    """What 'setHeader' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setHeader(KnownHeaders header, const QVariant
    #      &value)
    one.setHeader(
        QNetworkRequest.KnownHeaders.ContentLengthHeader, QVariant(5))
    self.assertAnswer(
        one.rawHeaderList(),
        QList[QByteArray]([QByteArray(b'content-length')]))
    other.setHeader(
        QNetworkRequest.KnownHeaders.IfNoneMatchHeader, QVariant('12'))
    self.assertAnswer(
        other.rawHeaderList(),
        QList[QByteArray]([QByteArray(b'if-none-match')]))

  def test_set_raw_header(self) -> None:
    """What 'setRawHeader' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setRawHeader(const QByteArray &headerName, const
    #      QByteArray &value)
    one.setRawHeader(QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    other.setRawHeader(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))
    self.assertAnswer(
        other.rawHeaderList(), QList[QByteArray]([QByteArray(b'abcdefgh')]))

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setAttribute(Attribute code, const QVariant
    #      &value)
    one.setAttribute(
        QNetworkRequest.Attribute.HttpReasonPhraseAttribute, QVariant(5))
    other.setAttribute(QNetworkRequest.Attribute.UserMax, QVariant('12'))

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setSslConfiguration(const QSslConfiguration
    #      &configuration)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_set_originating_object(self) -> None:
    """What 'setOriginatingObject' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setOriginatingObject(QObject *object)
    object = QObject()
    one.setOriginatingObject(object)
    object2 = QObject()
    other.setOriginatingObject(object2)

  def test_set_priority(self) -> None:
    """What 'setPriority' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setPriority(Priority priority)
    one.setPriority(QNetworkRequest.Priority.HighPriority)
    self.assertAnswer(one.priority(), QNetworkRequest.Priority.HighPriority)
    other.setPriority(QNetworkRequest.Priority.LowPriority)
    self.assertAnswer(other.priority(), QNetworkRequest.Priority.LowPriority)

  def test_set_maximum_redirects_allowed(self) -> None:
    """What 'setMaximumRedirectsAllowed' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setMaximumRedirectsAllowed(int
    #      maximumRedirectsAllowed)
    one.setMaximumRedirectsAllowed(2)
    self.assertAnswer(one.maximumRedirectsAllowed(), 2)
    other.setMaximumRedirectsAllowed(3)
    self.assertAnswer(other.maximumRedirectsAllowed(), 3)

  def test_set_peer_verify_name(self) -> None:
    """What 'setPeerVerifyName' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setPeerVerifyName(const QString &peerName)
    one.setPeerVerifyName('Hello World')
    self.assertAnswer(one.peerVerifyName(), 'Hello World')
    other.setPeerVerifyName('abcdefgh')
    self.assertAnswer(other.peerVerifyName(), 'abcdefgh')

  def test_set_http1_configuration(self) -> None:
    """What 'setHttp1Configuration' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setHttp1Configuration(const QHttp1Configuration
    #      &configuration)
    one.setHttp1Configuration(QHttp1Configuration())
    other.setHttp1Configuration(QHttp1Configuration())

  def test_set_http2_configuration(self) -> None:
    """What 'setHttp2Configuration' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setHttp2Configuration(const QHttp2Configuration
    #      &configuration)
    one.setHttp2Configuration(QHttp2Configuration())
    other.setHttp2Configuration(QHttp2Configuration())

  def test_set_decompressed_safety_check_threshold(self) -> None:
    """What 'setDecompressedSafetyCheckThreshold' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setDecompressedSafetyCheckThreshold(qint64
    #      threshold)
    one.setDecompressedSafetyCheckThreshold(2)
    self.assertAnswer(one.decompressedSafetyCheckThreshold(), 2)
    other.setDecompressedSafetyCheckThreshold(3)
    self.assertAnswer(other.decompressedSafetyCheckThreshold(), 3)

  def test_set_tcp_keep_alive_idle_time_before_probes(self) -> None:
    """What 'setTcpKeepAliveIdleTimeBeforeProbes' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setTcpKeepAliveIdleTimeBeforeProbes(std::chrono:
    #      :seconds idle)
    one.setTcpKeepAliveIdleTimeBeforeProbes(2)
    self.assertAnswer(one.tcpKeepAliveIdleTimeBeforeProbes(), 2)
    other.setTcpKeepAliveIdleTimeBeforeProbes(3)
    self.assertAnswer(other.tcpKeepAliveIdleTimeBeforeProbes(), 3)

  def test_set_tcp_keep_alive_interval_between_probes(self) -> None:
    """What 'setTcpKeepAliveIntervalBetweenProbes' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setTcpKeepAliveIntervalBetweenProbes(std::chrono
    #      ::seconds interval)
    one.setTcpKeepAliveIntervalBetweenProbes(2)
    self.assertAnswer(one.tcpKeepAliveIntervalBetweenProbes(), 2)
    other.setTcpKeepAliveIntervalBetweenProbes(3)
    self.assertAnswer(other.tcpKeepAliveIntervalBetweenProbes(), 3)

  def test_set_tcp_keep_alive_probe_count(self) -> None:
    """What 'setTcpKeepAliveProbeCount' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setTcpKeepAliveProbeCount(int probes)
    one.setTcpKeepAliveProbeCount(2)
    self.assertAnswer(one.tcpKeepAliveProbeCount(), 2)
    other.setTcpKeepAliveProbeCount(3)
    self.assertAnswer(other.tcpKeepAliveProbeCount(), 3)

  def test_set_transfer_timeout(self) -> None:
    """What 'setTransferTimeout' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::setTransferTimeout(int timeout)
    one.setTransferTimeout(2)
    self.assertAnswer(one.transferTimeout(), 2)
    self.assertAnswer(one.transferTimeoutAsDuration(), 2)
    other.setTransferTimeout(3)
    self.assertAnswer(other.transferTimeout(), 3)
    self.assertAnswer(other.transferTimeoutAsDuration(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNetworkRequest::operator==(const QNetworkRequest &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QNetworkRequest(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QNetworkRequest::operator!=(const QNetworkRequest &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QNetworkRequest(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        True)

  def test_made(self) -> None:
    """What a new QNetworkRequest answers."""
    one, other = self.one, self.other
    #  QNetworkRequest::QNetworkRequest()
    made = QNetworkRequest()
    self.assertAnswer(made.url(), QUrl())
    #  QNetworkRequest::QNetworkRequest(const QUrl &url)
    made = QNetworkRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    made = QNetworkRequest(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(made.url(), QUrl('file:///home/me/notes.txt'))
    #  QNetworkRequest::QNetworkRequest(const QNetworkRequest &other)
    made = QNetworkRequest(other)
    self.assertAnswer(made.url(), QUrl())
    made = QNetworkRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequest::swap(QNetworkRequest &other)
    one.swap(other)
    self.assertAnswer(one.url(), QUrl())
    other.swap(one)
