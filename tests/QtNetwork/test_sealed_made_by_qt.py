"""
TestSealedMadeByQt asks the sealed socket that a server of Qt has made for
each of its functions, has a program take some of them itself, and hears
what a sealed talk tells. By hand: Charon leaves what works on the network
to it, and has no socket to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import socket
from typing import Any

from cutienator.QtCore import QIODevice, QVariant
from cutienator.QtNetwork import QAbstractSocket, QNetworkProxy, QSsl
from cutienator.QtNetwork import QSslError, QSslPreSharedKeyAuthenticator
from cutienator.QtNetwork import QSslServer, QSslSocket, QTcpServer

from tests.noted_test import NotedTest
from tests.sealed_test import HERE, NAME, SealedTest

STATE, ERROR = QAbstractSocket.SocketState, QAbstractSocket.SocketError
LAYER, LOW = (QAbstractSocket.NetworkLayerProtocol,
              QAbstractSocket.SocketOption.LowDelayOption)
BOTH, SELF = (QIODevice.OpenModeFlag.ReadWrite,
              QSslError.SslError.SelfSignedCertificate)
WAIT = 30000


class TestSealedMadeByQt(SealedTest, NotedTest):
  """QSslSocket and QSslServer."""

  def client(self, *names: str) -> QSslSocket:
    """Gives a socket that goes straight there and trusts it."""
    one = self.noting(QSslSocket, *names)() if names else QSslSocket()
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    one.setSslConfiguration(self.trusting())
    self.addCleanup(one.abort)
    return one

  def sealing(self) -> QSslServer:
    """Gives a server that shows the certificate."""
    out = self.noting(QSslServer, 'incomingConnection')()
    out.setSslConfiguration(self.shown())
    self.assertTrue(out.listen(HERE), out.errorString())
    self.addCleanup(out.close)
    return out

  def join(self) -> tuple:
    """Gives both ends of a sealed talk, the second made by Qt."""
    server, one, begun = self.sealing(), self.client(), []
    server.startedEncryptionHandshake.connect(begun.append)
    one.connectToHostEncrypted('127.0.0.1', server.serverPort(), NAME)
    self.until(lambda: one.isEncrypted() and server.hasPendingConnections())
    two = server.nextPendingConnection()
    self.assertEqual(type(two).__name__, 'QSslSocket')
    #  A program's server handed the number on, and Qt sealed it.
    self.assertEqual([each[0] for each in type(server).notes],
                     ['incomingConnection'])
    self.assertEqual(begun, [two])
    self.held = server
    return one, two

  def test_made_by_qt(self) -> None:
    """Each function of it, while nobody else can read what is said."""
    one, two = self.join()
    self.assertTrue(two.waitForConnected(1))
    two.setSocketOption(LOW, QVariant(1))
    self.assertEqual(two.socketOption(LOW).value(), 1)
    self.assertTrue(two.atEnd())
    self.assertFalse(two.canReadLine())
    one.write(b'needle\npin')
    self.assertTrue(one.waitForBytesWritten(WAIT))
    #  Nothing but this has let Qt work since it was written.
    self.assertTrue(two.waitForReadyRead(WAIT))
    self.assertGreater(two.bytesAvailable(), 0)
    self.until(lambda: two.bytesAvailable() == 10)
    self.assertTrue(two.canReadLine())
    self.assertFalse(two.atEnd())
    self.assertEqual(bytes(two.readLine()), b'needle\n')
    self.assertFalse(two.canReadLine())
    self.assertEqual(bytes(two.readAll()), b'pin')
    #  All is unsealed at once: there is nothing left beneath.
    room = bytearray(5)
    self.assertEqual(two.readData(room, 5), 0)
    self.assertEqual(two.writeData(b'hay'), 3)
    self.assertEqual(two.bytesToWrite(), 3)
    self.assertTrue(two.waitForBytesWritten(WAIT))
    self.assertEqual(two.bytesToWrite(), 0)
    self.until(lambda: one.bytesAvailable() == 3)
    self.assertEqual(bytes(one.readAll()), b'hay')
    two.setReadBufferSize(4)
    self.assertEqual(two.readBufferSize(), 4)
    one.abort()
    self.assertTrue(two.waitForDisconnected(WAIT))
    self.assertEqual(two.state(), STATE.UnconnectedState)
    self.assertFalse(two.waitForConnected(1))
    two.close()
    self.assertFalse(two.isOpen())

  def test_made_by_qt_used_anew(self) -> None:
    """The same socket goes somewhere else, and seals nothing there."""
    _, two = self.join()
    two.disconnectFromHost()
    self.until(lambda: two.state() == STATE.UnconnectedState)
    server = QTcpServer()
    self.assertTrue(server.listen(HERE))
    self.addCleanup(server.close)
    two.connectToHost(
        '127.0.0.1', server.serverPort(), BOTH, LAYER.IPv4Protocol)
    self.until(lambda: server.hasPendingConnections()
               and two.state() == STATE.ConnectedState)
    there = server.nextPendingConnection()
    self.assertEqual(two.mode(), QSslSocket.SslMode.UnencryptedMode)
    there.write(b'needle')
    self.until(lambda: two.bytesAvailable() == 6)
    room = bytearray(5)
    self.assertEqual(two.skipData(1), 1)
    self.assertEqual(two.readData(room, 3), 3)
    self.assertEqual(bytes(room[:3]), b'eed')
    self.assertEqual(two.writeData(b'hay'), 3)
    self.until(lambda: there.bytesAvailable() == 3)
    self.assertEqual(bytes(there.readAll()), b'hay')
    two.abort()
    ours = socket.create_connection(('127.0.0.1', server.serverPort()), 30)
    port = ours.getsockname()[1]
    self.assertTrue(two.setSocketDescriptor(ours.detach()))
    self.assertEqual((two.state(), two.localPort()),
                     (STATE.ConnectedState, port))

  def test_of_a_program(self) -> None:
    """Each way to read and write ends in one of three functions."""
    server = QTcpServer()
    self.assertTrue(server.listen(HERE))
    self.addCleanup(server.close)
    one = self.client('readData', 'skipData', 'writeData')
    one.connectToHost('127.0.0.1', server.serverPort())
    self.until(server.hasPendingConnections)
    there = server.nextPendingConnection()
    one.write(b'needle')
    self.assertNoted(one, 'writeData', b'needle', gives=6)
    self.until(lambda: there.bytesAvailable() == 6)
    self.assertEqual(bytes(there.readAll()), b'needle')
    there.write(b'haystack')
    self.until(lambda: one.bytesAvailable() == 8)
    self.assertEqual(one.skip(3), 3)
    self.assertEqual(bytes(one.read(3)), b'sta')
    self.assertEqual(bytes(one.readAll()), b'ck')
    found = {each[0] for each in type(one).notes}
    self.assertEqual(found, {'readData', 'skipData', 'writeData'})

  def test_stopped_and_gone_on_with(self) -> None:
    """At an error it rests, until the program says to go on."""
    server, one, errors = self.sealing(), self.client('resume'), []
    one.setPauseMode(QAbstractSocket.PauseMode.PauseOnSslErrors)
    one.sslErrors.connect(errors.extend)
    #  With no name said it wants the certificate to be for the number.
    one.connectToHostEncrypted(
        '127.0.0.1', server.serverPort(), BOTH, LAYER.IPv4Protocol)
    self.until(lambda: errors)
    self.assertEqual({each.error() for each in errors},
                     {QSslError.SslError.HostNameMismatch})
    self.assertFalse(one.isEncrypted())
    one.ignoreSslErrors()
    one.resume()
    self.until(one.isEncrypted)
    self.assertNoted(one, 'resume')

  def test_made_by_qt_that_stopped(self) -> None:
    """The same at the other end: the server wants to see a certificate,
    and does not know who has signed it."""
    server, one, errors, seen = QSslServer(), self.client(), [], []
    how = self.shown()
    how.setPeerVerifyMode(QSslSocket.PeerVerifyMode.VerifyPeer)
    server.setSslConfiguration(how)
    how = self.trusting()
    how.setLocalCertificate(self.certificate)
    how.setPrivateKey(self.key)
    one.setSslConfiguration(how)

    def begin(two: QSslSocket) -> None:
      """Has the socket rest at an error."""
      two.setPauseMode(QAbstractSocket.PauseMode.PauseOnSslErrors)
      seen.append(two)

    server.startedEncryptionHandshake.connect(begin)
    server.sslErrors.connect(
        lambda two, all_: errors.extend(each.error() for each in all_))
    self.assertTrue(server.listen(HERE), server.errorString())
    self.addCleanup(server.close)
    one.connectToHostEncrypted('127.0.0.1', server.serverPort(), NAME)
    self.until(lambda: errors)
    self.assertIn(SELF, errors)
    self.assertFalse(seen[0].isEncrypted())
    seen[0].ignoreSslErrors()
    seen[0].resume()
    self.until(lambda: seen[0].isEncrypted() and one.isEncrypted())

  def assertErrorsTold(self, one: Any, name: str, *before: Any) -> None:
    """Asserts that a list of errors comes to who listens."""
    told = []

    def hear(*args: Any) -> None:
      """Notes the errors, and what came before them."""
      told.append(args[:-1] + tuple(each.error() for each in args[-1]))

    signal = getattr(one, name)
    signal.connect(hear)
    signal.emit(*before, [
        QSslError(SELF), QSslError(QSslError.SslError.HostNameMismatch)])
    self.assertEqual(
        told, [before + (SELF, QSslError.SslError.HostNameMismatch)])

  def test_told(self) -> None:
    """A signal comes to who listens with just what was told."""
    one, error = QSslSocket(), QSslError(SELF)
    key = QSslPreSharedKeyAuthenticator()
    self.assertTold(one, 'peerVerifyError', error)
    self.assertTold(one, 'handshakeInterruptedOnError', error)
    self.assertTold(one, 'preSharedKeyAuthenticationRequired', key)
    self.assertErrorsTold(one, 'sslErrors')
    server, level, kind = QSslServer(), QSsl.AlertLevel, QSsl.AlertType
    for name, args in (
        ('peerVerifyError', (error,)), ('errorOccurred', (
            ERROR.SslHandshakeFailedError,)),
        ('preSharedKeyAuthenticationRequired', (key,)),
        ('alertSent', (level.Warning, kind.CloseNotify, 'bye')),
        ('alertReceived', (level.Fatal, kind.BadCertificate, 'no')),
        ('handshakeInterruptedOnError', (error,)),
        ('startedEncryptionHandshake', ())):
      with self.subTest(name=name):
        self.assertTold(server, name, one, *args)
    self.assertErrorsTold(server, 'sslErrors', one)
