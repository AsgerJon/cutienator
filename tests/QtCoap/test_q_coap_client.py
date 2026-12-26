"""
TestQCoapClient asks each function of QCoapClient what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapClient, QCoapMessage, QCoapRequest
from cutienator.QtCoap import QCoapSecurityConfiguration
from cutienator.QtCore import QBuffer, QByteArray, QUrl, QVariant
from cutienator.QtNetwork import QAbstractSocket, QNetworkInterface

from tests.charon_test import CharonTest


class TestQCoapClient(CharonTest):
  """The functions of QCoapClient."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoapClient()
    self.other = QCoapClient()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCoapClient::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCoapClient.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCoapClient.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCoapClient.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCoapClient.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCoapClient::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bind_interface(self) -> None:
    """What 'bindInterface' answers."""
    one, other = self.one, self.other
    #  QNetworkInterface QCoapClient::bindInterface() const
    given = one.bindInterface()
    self.assertIs(type(given), QNetworkInterface)
    given = other.bindInterface()
    self.assertIs(type(given), QNetworkInterface)

  def test_set_security_configuration(self) -> None:
    """What 'setSecurityConfiguration' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setSecurityConfiguration(const
    #      QCoapSecurityConfiguration &configuration)
    one.setSecurityConfiguration(QCoapSecurityConfiguration())
    other.setSecurityConfiguration(QCoapSecurityConfiguration())

  def test_set_block_size(self) -> None:
    """What 'setBlockSize' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setBlockSize(quint16 blockSize)
    one.setBlockSize(2)
    other.setBlockSize(3)

  def test_set_socket_option(self) -> None:
    """What 'setSocketOption' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setSocketOption(QAbstractSocket::SocketOption
    #      option, const QVariant &value)
    one.setSocketOption(
        QAbstractSocket.SocketOption.KeepAliveOption, QVariant(5))
    other.setSocketOption(
        QAbstractSocket.SocketOption.KeepAliveCountOption, QVariant('12'))

  def test_set_maximum_server_response_delay(self) -> None:
    """What 'setMaximumServerResponseDelay' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setMaximumServerResponseDelay(uint responseDelay)
    one.setMaximumServerResponseDelay(2)
    other.setMaximumServerResponseDelay(3)

  def test_set_ack_timeout(self) -> None:
    """What 'setAckTimeout' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setAckTimeout(uint ackTimeout)
    one.setAckTimeout(2)
    other.setAckTimeout(3)

  def test_set_ack_random_factor(self) -> None:
    """What 'setAckRandomFactor' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setAckRandomFactor(double ackRandomFactor)
    one.setAckRandomFactor(1.5)
    other.setAckRandomFactor(0.25)

  def test_set_maximum_retransmit_count(self) -> None:
    """What 'setMaximumRetransmitCount' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setMaximumRetransmitCount(uint
    #      maximumRetransmitCount)
    one.setMaximumRetransmitCount(2)
    other.setMaximumRetransmitCount(3)

  def test_set_minimum_token_size(self) -> None:
    """What 'setMinimumTokenSize' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::setMinimumTokenSize(int tokenSize)
    one.setMinimumTokenSize(2)
    other.setMinimumTokenSize(3)

  def test_get(self) -> None:
    """What 'get' answers."""
    one, other = self.one, self.other
    #  QCoapReply *QCoapClient::get(const QCoapRequest &request)
    self.assertIsNone(
        one.get(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt'))))
    self.assertIsNone(other.get(QCoapRequest()))
    #  QCoapReply *QCoapClient::get(const QUrl &url)
    self.assertIsNone(
        one.get(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')))
    self.assertIsNone(other.get(QUrl('file:///home/me/notes.txt')))

  def test_put(self) -> None:
    """What 'put' answers."""
    one, other = self.one, self.other
    #  QCoapReply *QCoapClient::put(const QCoapRequest &request, const
    #      QByteArray &data)
    self.assertIsNone(
        one.put(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt')),
            QByteArray(b'Hello World')))
    self.assertIsNone(other.put(QCoapRequest(), QByteArray(b'abcdefgh')))
    self.assertIsNone(
        one.put(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt'))))
    #  QCoapReply *QCoapClient::put(const QCoapRequest &request, QIODevice
    #      *device)
    device = QBuffer()
    self.assertIsNone(
        one.put(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt')),
            device))
    device2 = QBuffer()
    self.assertIsNone(other.put(QCoapRequest(), device2))
    #  QCoapReply *QCoapClient::put(const QUrl &url, const QByteArray &data)
    self.assertIsNone(
        one.put(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QByteArray(b'Hello World')))
    self.assertIsNone(
        other.put(
            QUrl('file:///home/me/notes.txt'), QByteArray(b'abcdefgh')))
    self.assertIsNone(
        one.put(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')))

  def test_post(self) -> None:
    """What 'post' answers."""
    one, other = self.one, self.other
    #  QCoapReply *QCoapClient::post(const QCoapRequest &request, const
    #      QByteArray &data)
    self.assertIsNone(
        one.post(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt')),
            QByteArray(b'Hello World')))
    self.assertIsNone(other.post(QCoapRequest(), QByteArray(b'abcdefgh')))
    self.assertIsNone(
        one.post(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt'))))
    #  QCoapReply *QCoapClient::post(const QCoapRequest &request, QIODevice
    #      *device)
    device = QBuffer()
    self.assertIsNone(
        one.post(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt')),
            device))
    device2 = QBuffer()
    self.assertIsNone(other.post(QCoapRequest(), device2))
    #  QCoapReply *QCoapClient::post(const QUrl &url, const QByteArray &data)
    self.assertIsNone(
        one.post(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QByteArray(b'Hello World')))
    self.assertIsNone(
        other.post(
            QUrl('file:///home/me/notes.txt'), QByteArray(b'abcdefgh')))
    self.assertIsNone(
        one.post(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')))

  def test_delete_resource(self) -> None:
    """What 'deleteResource' answers."""
    one, other = self.one, self.other
    #  QCoapReply *QCoapClient::deleteResource(const QCoapRequest &request)
    self.assertIsNone(
        one.deleteResource(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt'))))
    self.assertIsNone(other.deleteResource(QCoapRequest()))

  def test_observe(self) -> None:
    """What 'observe' answers."""
    one, other = self.one, self.other
    #  QCoapReply *QCoapClient::observe(const QCoapRequest &request)
    self.assertIsNone(
        one.observe(
            QCoapRequest(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QCoapMessage.Type.NonConfirmable,
                QUrl('file:///home/me/notes.txt'))))
    self.assertIsNone(other.observe(QCoapRequest()))
    #  QCoapReply *QCoapClient::observe(const QUrl &request)
    self.assertIsNone(
        one.observe(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')))
    self.assertIsNone(other.observe(QUrl('file:///home/me/notes.txt')))

  def test_cancel_observe(self) -> None:
    """What 'cancelObserve' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::cancelObserve(const QUrl &url)
    one.cancelObserve(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.cancelObserve(QUrl('file:///home/me/notes.txt'))

  def test_disconnect(self) -> None:
    """What 'disconnect' answers."""
    one, other = self.one, self.other
    #  void QCoapClient::disconnect()
    one.disconnect()
    other.disconnect()

  def test_discover(self) -> None:
    """What 'discover' answers."""
    one, other = self.one, self.other
    #  QCoapResourceDiscoveryReply *QCoapClient::discover(const QUrl
    #      &baseUrl, const QString &discoveryPath)
    self.assertIsNone(
        one.discover(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            'Hello World'))
    self.assertIsNone(
        other.discover(QUrl('file:///home/me/notes.txt'), 'abcdefgh'))
    self.assertIsNone(
        one.discover(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')))
