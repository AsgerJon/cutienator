"""
TestQNetworkProxyQuery asks each function of QNetworkProxyQuery what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtNetwork import QNetworkProxyQuery

from tests.charon_test import CharonTest


class TestQNetworkProxyQuery(CharonTest):
  """The functions of QNetworkProxyQuery."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkProxyQuery(
        'Hello World', 2, 'abcdefgh', QNetworkProxyQuery.QueryType.UdpSocket)
    self.other = QNetworkProxyQuery()

  def test_query_type(self) -> None:
    """What 'queryType' answers."""
    one, other = self.one, self.other
    #  QueryType QNetworkProxyQuery::queryType() const
    self.assertAnswer(
        one.queryType(), QNetworkProxyQuery.QueryType.UdpSocket)
    self.assertAnswer(
        other.queryType(), QNetworkProxyQuery.QueryType.TcpSocket)

  def test_peer_port(self) -> None:
    """What 'peerPort' answers."""
    one, other = self.one, self.other
    #  int QNetworkProxyQuery::peerPort() const
    self.assertAnswer(one.peerPort(), 2)
    self.assertAnswer(other.peerPort(), -1)

  def test_peer_host_name(self) -> None:
    """What 'peerHostName' answers."""
    one, other = self.one, self.other
    #  QString QNetworkProxyQuery::peerHostName() const
    self.assertAnswer(one.peerHostName(), '')
    self.assertAnswer(other.peerHostName(), '')

  def test_local_port(self) -> None:
    """What 'localPort' answers."""
    one, other = self.one, self.other
    #  int QNetworkProxyQuery::localPort() const
    self.assertAnswer(one.localPort(), -1)
    self.assertAnswer(other.localPort(), -1)

  def test_protocol_tag(self) -> None:
    """What 'protocolTag' answers."""
    one, other = self.one, self.other
    #  QString QNetworkProxyQuery::protocolTag() const
    self.assertAnswer(one.protocolTag(), 'abcdefgh')
    self.assertAnswer(other.protocolTag(), '')

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QNetworkProxyQuery::url() const
    self.assertAnswer(one.url(), QUrl('abcdefgh://:2'))
    self.assertAnswer(other.url(), QUrl())

  def test_set_query_type(self) -> None:
    """What 'setQueryType' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxyQuery::setQueryType(QueryType type)
    one.setQueryType(QNetworkProxyQuery.QueryType.UdpSocket)
    other.setQueryType(QNetworkProxyQuery.QueryType.SctpServer)
    self.assertAnswer(
        other.queryType(), QNetworkProxyQuery.QueryType.SctpServer)

  def test_set_peer_port(self) -> None:
    """What 'setPeerPort' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxyQuery::setPeerPort(int port)
    one.setPeerPort(2)
    other.setPeerPort(3)
    self.assertAnswer(other.peerPort(), 3)
    self.assertAnswer(other.url(), QUrl('//:3'))

  def test_set_peer_host_name(self) -> None:
    """What 'setPeerHostName' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxyQuery::setPeerHostName(const QString &hostname)
    one.setPeerHostName('Hello World')
    other.setPeerHostName('abcdefgh')
    self.assertAnswer(other.peerHostName(), 'abcdefgh')
    self.assertAnswer(other.url(), QUrl('//abcdefgh'))

  def test_set_local_port(self) -> None:
    """What 'setLocalPort' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxyQuery::setLocalPort(int port)
    one.setLocalPort(2)
    self.assertAnswer(one.localPort(), 2)
    other.setLocalPort(3)
    self.assertAnswer(other.localPort(), 3)

  def test_set_protocol_tag(self) -> None:
    """What 'setProtocolTag' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxyQuery::setProtocolTag(const QString &protocolTag)
    one.setProtocolTag('Hello World')
    self.assertAnswer(one.protocolTag(), '')
    other.setProtocolTag('abcdefgh')
    self.assertAnswer(other.protocolTag(), 'abcdefgh')
    self.assertAnswer(other.url(), QUrl('abcdefgh:'))

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxyQuery::setUrl(const QUrl &url)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.peerPort(), 8080)
    self.assertAnswer(one.peerHostName(), 'example.org')
    self.assertAnswer(one.protocolTag(), 'https')
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.protocolTag(), 'file')
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNetworkProxyQuery::operator==(const QNetworkProxyQuery &other)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QNetworkProxyQuery(
            'Hello World',
            2,
            'abcdefgh',
            QNetworkProxyQuery.QueryType.UdpSocket),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QNetworkProxyQuery::operator!=(const QNetworkProxyQuery &other)
    #      const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QNetworkProxyQuery(
            'Hello World',
            2,
            'abcdefgh',
            QNetworkProxyQuery.QueryType.UdpSocket),
        True)

  def test_made(self) -> None:
    """What a new QNetworkProxyQuery answers."""
    one, other = self.one, self.other
    #  QNetworkProxyQuery::QNetworkProxyQuery()
    made = QNetworkProxyQuery()
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.TcpSocket)
    self.assertAnswer(made.peerPort(), -1)
    self.assertAnswer(made.protocolTag(), '')
    self.assertAnswer(made.url(), QUrl())
    #  QNetworkProxyQuery::QNetworkProxyQuery(const QUrl &requestUrl,
    #      QueryType queryType)
    made = QNetworkProxyQuery(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QNetworkProxyQuery.QueryType.UdpSocket)
    self.assertAnswer(made.peerPort(), 8080)
    self.assertAnswer(made.peerHostName(), 'example.org')
    self.assertAnswer(made.protocolTag(), 'https')
    self.assertAnswer(
        made.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    made = QNetworkProxyQuery(
        QUrl('file:///home/me/notes.txt'),
        QNetworkProxyQuery.QueryType.SctpServer)
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.SctpServer)
    self.assertAnswer(made.peerPort(), -1)
    self.assertAnswer(made.protocolTag(), 'file')
    self.assertAnswer(made.url(), QUrl('file:///home/me/notes.txt'))
    made = QNetworkProxyQuery(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.UrlRequest)
    self.assertAnswer(made.peerPort(), 8080)
    self.assertAnswer(made.peerHostName(), 'example.org')
    self.assertAnswer(made.protocolTag(), 'https')
    self.assertAnswer(
        made.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    #  QNetworkProxyQuery::QNetworkProxyQuery(const QString &hostname, int
    #      port, const QString &protocolTag, QueryType queryType)
    made = QNetworkProxyQuery(
        'Hello World', 2, 'abcdefgh', QNetworkProxyQuery.QueryType.UdpSocket)
    made = QNetworkProxyQuery(
        'abcdefgh', 3, 'x=1; y=2', QNetworkProxyQuery.QueryType.SctpServer)
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.SctpServer)
    self.assertAnswer(made.peerPort(), 3)
    self.assertAnswer(made.peerHostName(), 'abcdefgh')
    self.assertAnswer(made.protocolTag(), '')
    made = QNetworkProxyQuery('Hello World', 2)
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.TcpSocket)
    self.assertAnswer(made.protocolTag(), '')
    self.assertAnswer(made.url(), QUrl('//:2'))
    made = QNetworkProxyQuery('Hello World', 2, 'abcdefgh')
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.TcpSocket)
    #  QNetworkProxyQuery::QNetworkProxyQuery(quint16 bindPort, const QString
    #      &protocolTag, QueryType queryType)
    made = QNetworkProxyQuery(
        2, 'Hello World', QNetworkProxyQuery.QueryType.UdpSocket)
    self.assertAnswer(made.peerPort(), -1)
    self.assertAnswer(made.localPort(), 2)
    self.assertAnswer(made.protocolTag(), '')
    made = QNetworkProxyQuery(
        3, 'abcdefgh', QNetworkProxyQuery.QueryType.SctpServer)
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.SctpServer)
    self.assertAnswer(made.peerPort(), -1)
    self.assertAnswer(made.localPort(), 3)
    self.assertAnswer(made.url(), QUrl('abcdefgh:'))
    made = QNetworkProxyQuery(2)
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.TcpServer)
    self.assertAnswer(made.peerPort(), -1)
    self.assertAnswer(made.localPort(), 2)
    self.assertAnswer(made.protocolTag(), '')
    self.assertAnswer(made.url(), QUrl())
    made = QNetworkProxyQuery(2, 'Hello World')
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.TcpServer)
    self.assertAnswer(made.peerPort(), -1)
    self.assertAnswer(made.localPort(), 2)
    self.assertAnswer(made.protocolTag(), '')
    #  QNetworkProxyQuery::QNetworkProxyQuery(const QNetworkProxyQuery
    #      &other)
    made = QNetworkProxyQuery(other)
    self.assertAnswer(
        made.queryType(), QNetworkProxyQuery.QueryType.TcpSocket)
    self.assertAnswer(made.peerPort(), -1)
    self.assertAnswer(made.protocolTag(), '')
    self.assertAnswer(made.url(), QUrl())
    made = QNetworkProxyQuery(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkProxyQuery::swap(QNetworkProxyQuery &other)
    one.swap(other)
    self.assertAnswer(
        one.queryType(), QNetworkProxyQuery.QueryType.TcpSocket)
    self.assertAnswer(one.peerPort(), -1)
    self.assertAnswer(one.protocolTag(), '')
    self.assertAnswer(one.url(), QUrl())
    other.swap(one)
