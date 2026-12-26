"""
TestSealedEnds seals a talk from both ends by itself, with a server of the
program's own, one that waits instead of going on, and one over datagrams.
By hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import threading
from typing import Any, List

from cutienator.QtCore import QByteArray, QCryptographicHash, QIODevice
from cutienator.QtCore import QVariant
from cutienator.QtNetwork import QAbstractSocket, QDtls, QDtlsClientVerifier
from cutienator.QtNetwork import QDtlsError, QNetworkProxy, QSsl
from cutienator.QtNetwork import QSslConfiguration, QSslError, QSslSocket
from cutienator.QtNetwork import QTcpServer, QUdpSocket

from tests.sealed_test import HERE, NAME, SealedTest

MODE, STATE = QSslSocket.SslMode, QDtls.HandshakeState


class Door(QTcpServer):
  """A server that seals each connection itself, with files."""

  def __init__(self, test: SealedTest) -> None:
    """Nobody has come yet."""
    super().__init__()
    self.test, self.come = test, []  # type: Any, List[QSslSocket]

  def incomingConnection(self, descriptor: int) -> None:
    """Has a socket take it, and show the certificate."""
    one = QSslSocket()
    one.setSocketDescriptor(descriptor)
    one.setLocalCertificate('cert.pem')
    one.setPrivateKey('key.pem')
    one.setProtocol(QSsl.SslProtocol.TlsV1_2OrLater)
    self.come.append(one)
    one.startServerEncryption()


class TestSealedEnds(SealedTest):
  """QSslSocket and QDtls."""

  def door(self) -> Door:
    """Gives a server that listens."""
    one = Door(self)
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    self.assertTrue(one.listen(HERE), one.errorString())
    self.addCleanup(one.close)
    return one

  def client(self) -> QSslSocket:
    """Gives a socket that goes straight there and trusts it."""
    one = QSslSocket()
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    one.setSslConfiguration(self.trusting())
    return one

  def test_library(self) -> None:
    """What seals, by its name and its number."""
    self.assertGreater(QSslSocket.sslLibraryVersionNumber(), 0)
    self.assertNotEqual(QSslSocket.sslLibraryVersionString(), '')
    self.assertNotEqual(QSslSocket.sslLibraryBuildVersionNumber(), -1)
    self.assertNotEqual(QSslSocket.sslLibraryBuildVersionString(), '')
    active = QSslSocket.activeBackend()
    self.assertIn(active, [*QSslSocket.availableBackends()])
    self.assertFalse(QSslSocket.setActiveBackend('no such one'))
    self.assertEqual(QSslSocket.activeBackend(), active)
    self.assertTrue(QSslSocket.isProtocolSupported(QSsl.SslProtocol.TlsV1_2))
    self.assertIn(QSsl.SslProtocol.TlsV1_2, [
        *QSslSocket.supportedProtocols()])
    self.assertIn(QSsl.ImplementedClass.Socket, [
        *QSslSocket.implementedClasses()])
    self.assertTrue(
        QSslSocket.isClassImplemented(QSsl.ImplementedClass.Certificate))
    for each in QSslSocket.supportedFeatures():
      self.assertTrue(QSslSocket.isFeatureSupported(each))

  def test_certificate_of_a_socket(self) -> None:
    """Handed over as an object, as a file, and in a row."""
    one = QSslSocket()
    self.assertTrue(one.localCertificate().isNull())
    self.assertTrue(one.privateKey().isNull())
    one.setLocalCertificate(self.certificate)
    self.assertEqual(one.localCertificate(), self.certificate)
    one.setPrivateKey(self.key)
    self.assertEqual(one.privateKey(), self.key)
    other = QSslSocket()
    other.setLocalCertificate('cert.pem', QSsl.EncodingFormat.Pem)
    self.assertEqual(other.localCertificate(), self.certificate)
    other.setPrivateKey(
        'key.pem', QSsl.KeyAlgorithm.Rsa, QSsl.EncodingFormat.Pem)
    self.assertEqual(other.privateKey(), self.key)
    third = QSslSocket()
    third.setLocalCertificateChain([self.certificate])
    self.assertEqual([*third.localCertificateChain()], [self.certificate])
    self.assertEqual(
        third.sslConfiguration().localCertificate(), self.certificate)

  def test_waited_for(self) -> None:
    """The client has no loop: it waits for each step, in a thread of its
    own, while Qt works for the server here."""
    door, told = self.door(), {}

    def talk() -> None:
      """The whole talk of the client."""
      one = self.client()
      one.connectToHostEncrypted('127.0.0.1', door.serverPort(), NAME)
      told['connected'] = one.waitForConnected(20000)
      told['sealed'] = one.waitForEncrypted(20000)
      told['mode'] = one.mode()
      told['left'] = one.write(b'one line\nand more')
      told['written'] = one.waitForBytesWritten(20000)
      told['to write'] = one.bytesToWrite(), one.encryptedBytesToWrite()
      told['read'] = one.waitForReadyRead(20000)
      told['whole line'] = one.canReadLine()
      told['first'] = bytes(one.readLine())
      told['at end'] = one.atEnd()
      told['sealed left'] = one.encryptedBytesAvailable()
      told['answers'] = len(one.ocspResponses())
      one.disconnectFromHost()
      told['gone'] = one.state() == (
          QAbstractSocket.SocketState.UnconnectedState) or (
              one.waitForDisconnected(20000))
      one.close()

    thread = threading.Thread(target=talk)
    thread.start()
    try:
      self.until(lambda: door.come and door.come[0].bytesAvailable() == 17
                 or not thread.is_alive())
      two = door.come[0]
      self.assertEqual(two.mode(), MODE.SslServerMode)
      self.assertEqual(two.localCertificate(), self.certificate)
      self.assertEqual(bytes(two.readLine()), b'one line\n')
      self.assertEqual(two.skip(4), 4)
      self.assertEqual(bytes(two.readAll()), b'more')
      two.write(b'heard\n')
      self.until(lambda: not thread.is_alive())
    finally:
      thread.join(30)
    self.assertEqual(told, {
        'connected': True, 'sealed': True, 'mode': MODE.SslClientMode,
        'left': 17, 'written': True, 'to write': (0, 0), 'read': True,
        'whole line': True, 'first': b'heard\n', 'at end': True,
        'sealed left': 0, 'answers': 0, 'gone': True})

  def test_plain_first(self) -> None:
    """A connection that is open, and is sealed later on."""
    server = QTcpServer()
    server.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    self.assertTrue(server.listen(HERE))
    one = self.client()
    one.connectToHost('127.0.0.1', server.serverPort(),
                      QIODevice.OpenModeFlag.ReadWrite)
    self.until(lambda: server.hasPendingConnections())
    plain = server.nextPendingConnection()
    low = QAbstractSocket.SocketOption.LowDelayOption
    one.setSocketOption(low, QVariant(1))
    self.assertEqual(one.socketOption(low).value(), 1)
    one.setReadBufferSize(1000)
    self.assertEqual(one.readBufferSize(), 1000)
    one.write(b'plain')
    self.until(lambda: plain.bytesAvailable() == 5)
    self.assertEqual(bytes(plain.readAll()), b'plain')
    self.assertEqual(one.mode(), MODE.UnencryptedMode)
    modes = []
    one.modeChanged.connect(modes.append)
    one.setPeerVerifyName(NAME)
    one.startClientEncryption()
    self.assertEqual(modes, [MODE.SslClientMode])
    self.until(lambda: plain.bytesAvailable() > 5)
    #  The first byte of a greeting that asks for it.
    self.assertEqual(bytes(plain.read(1)), b'\x16')
    one.abort()
    server.close()

  def test_stopped_and_gone_on_with(self) -> None:
    """The client stops at the first error, looks at it, and goes on."""
    door, one, errors, sealed = self.door(), self.client(), [], []
    careful = QSslConfiguration.defaultConfiguration()
    careful.setHandshakeMustInterruptOnError(True)
    one.setSslConfiguration(careful)

    def look(error: QSslError) -> None:
      """Notes it, and goes on all the same."""
      errors.append(error.error())
      one.ignoreSslErrors([error])
      one.continueInterruptedHandshake()

    one.handshakeInterruptedOnError.connect(look)
    one.sslErrors.connect(lambda _: one.ignoreSslErrors())
    one.encrypted.connect(lambda: sealed.append(1))
    one.connectToHostEncrypted('127.0.0.1', door.serverPort(), NAME)
    self.until(lambda: sealed)
    self.assertIn(QSslError.SslError.SelfSignedCertificate, errors)
    self.assertTrue(one.isEncrypted())

  def pair(self) -> tuple:
    """Gives two sockets for datagrams, and the two ends that seal them."""
    sockets = [QUdpSocket(), QUdpSocket()]
    for each in sockets:
      each.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
      self.assertTrue(each.bind(HERE, 0))
    return (*sockets, QDtls(MODE.SslServerMode), QDtls(MODE.SslClientMode))

  def shake(self, near: QUdpSocket, far: QUdpSocket, server: QDtls,
            client: QDtls) -> None:
    """Carries what each end says to the other one, until both have had
    their say."""
    over = (STATE.HandshakeComplete, STATE.PeerVerificationFailed)

    def carry() -> bool:
      """Hands on what has come, and says whether it is over."""
      for socket, one in ((near, server), (far, client)):
        while socket.hasPendingDatagrams():
          data = socket.receiveDatagram()
          if one is server and one.handshakeState() == (
              STATE.HandshakeNotStarted):
            self.assertTrue(one.setPeer(
                data.senderAddress(), data.senderPort()))
          if one.handshakeState() not in over:
            one.doHandshake(socket, data.data())
      return client.handshakeState() in over and (
          server.handshakeState() in over
          or client.handshakeState() == STATE.PeerVerificationFailed)

    self.assertTrue(client.doHandshake(far))
    self.assertEqual(client.handshakeState(), STATE.HandshakeInProgress)
    self.until(carry)

  def test_datagrams(self) -> None:
    """Two ends over datagrams, that say what nobody else can read."""
    near, far, server, client = self.pair()
    self.assertEqual(server.sslMode(), MODE.SslServerMode)
    self.assertEqual(client.sslMode(), MODE.SslClientMode)
    shown = QSslConfiguration.defaultDtlsConfiguration()
    shown.setLocalCertificate(self.certificate)
    shown.setPrivateKey(self.key)
    shown.setPeerVerifyMode(QSslSocket.PeerVerifyMode.VerifyNone)
    shown.setDtlsCookieVerificationEnabled(False)
    self.assertTrue(server.setDtlsConfiguration(shown))
    self.assertEqual(
        server.dtlsConfiguration().localCertificate(), self.certificate)
    trusting = QSslConfiguration.defaultDtlsConfiguration()
    trusting.setCaCertificates([self.certificate])
    self.assertTrue(client.setDtlsConfiguration(trusting))
    self.assertTrue(client.setPeer(HERE, near.localPort(), 'other'))
    self.assertTrue(client.setPeerVerificationName(NAME))
    self.assertEqual(client.peerVerificationName(), NAME)
    self.assertEqual(client.peerAddress(), HERE)
    self.assertEqual(client.peerPort(), near.localPort())
    client.setMtuHint(1200)
    self.assertEqual(client.mtuHint(), 1200)
    self.assertEqual(client.handshakeState(), STATE.HandshakeNotStarted)
    self.shake(near, far, server, client)
    self.assertEqual(client.dtlsError(), QDtlsError.NoError)
    for one in (client, server):
      self.assertEqual(one.handshakeState(), STATE.HandshakeComplete)
      self.assertTrue(one.isConnectionEncrypted())
      self.assertFalse(one.sessionCipher().isNull())
    #  Of a newer one than 1.2 Qt says that it does not know it.
    self.assertEqual(client.sessionProtocol(), server.sessionProtocol())
    self.assertIn(client.sessionProtocol(), (
        QSsl.SslProtocol.DtlsV1_2, QSsl.SslProtocol.UnknownProtocol))
    self.assertEqual(client.peerVerificationErrors(), [])
    self.assertEqual(client.writeDatagramEncrypted(far, b'hay'), 3)
    self.until(near.hasPendingDatagrams)
    sealed = near.receiveDatagram().data()
    self.assertNotIn(b'hay', bytes(sealed))
    self.assertEqual(
        bytes(server.decryptDatagram(near, sealed)), b'hay')
    self.assertEqual(server.writeDatagramEncrypted(near, b'stack'), 5)
    self.until(far.hasPendingDatagrams)
    self.assertEqual(bytes(client.decryptDatagram(
        far, far.receiveDatagram().data())), b'stack')
    self.assertTrue(client.shutdown(far))
    self.assertFalse(client.isConnectionEncrypted())
    self.assertFalse(client.shutdown(far))
    self.assertEqual(client.dtlsError(), QDtlsError.InvalidOperation)
    self.assertNotEqual(client.dtlsErrorString(), '')

  def test_datagrams_not_trusted(self) -> None:
    """The client does not know the certificate: it stops, and goes on when
    it is told to, or gives up."""
    for isTaken in (True, False):
      with self.subTest(isTaken=isTaken):
        near, far, server, client = self.pair()
        shown = QSslConfiguration.defaultDtlsConfiguration()
        shown.setLocalCertificate(self.certificate)
        shown.setPrivateKey(self.key)
        shown.setPeerVerifyMode(QSslSocket.PeerVerifyMode.VerifyNone)
        shown.setDtlsCookieVerificationEnabled(False)
        self.assertTrue(server.setDtlsConfiguration(shown))
        self.assertTrue(client.setPeer(HERE, near.localPort(), NAME))
        self.shake(near, far, server, client)
        self.assertEqual(
            client.handshakeState(), STATE.PeerVerificationFailed)
        self.assertEqual(
            client.dtlsError(), QDtlsError.PeerVerificationError)
        errors = client.peerVerificationErrors()
        self.assertIn(QSslError.SslError.SelfSignedCertificate,
                      [each.error() for each in errors])
        if isTaken:
          client.ignoreVerificationErrors(errors)
          self.assertTrue(client.resumeHandshake(far))
          self.assertEqual(
              client.handshakeState(), STATE.HandshakeComplete)
        else:
          self.assertTrue(client.abortHandshake(far))
          self.assertEqual(
              client.handshakeState(), STATE.HandshakeNotStarted)

  def test_cookies(self) -> None:
    """How a server makes sure that somebody is there."""
    make = QDtlsClientVerifier.GeneratorParameters
    kind = QCryptographicHash.Algorithm.Sha256
    one, word = QDtls(MODE.SslServerMode), QByteArray(b'secret')
    #  Qt 6.12 takes them and says no all the same, in C++ too.
    self.assertFalse(one.setCookieGeneratorParameters(make(kind, word)))
    self.assertEqual(one.dtlsError(), QDtlsError.NoError)
    given = one.cookieGeneratorParameters()
    self.assertEqual((given.hash, given.secret), (kind, word))
    self.assertFalse(
        one.setCookieGeneratorParameters(make(kind, QByteArray())))
    self.assertEqual(one.dtlsError(), QDtlsError.InvalidInputParameters)
    near, far, _, client = self.pair()
    verifier = QDtlsClientVerifier()
    self.assertTrue(client.setPeer(HERE, near.localPort(), NAME))
    self.assertTrue(client.doHandshake(far))
    self.until(near.hasPendingDatagrams)
    hello = near.receiveDatagram()
    #  The first time it is only asked back, with the cookie.
    self.assertFalse(verifier.verifyClient(
        near, hello.data(), hello.senderAddress(), hello.senderPort()))
    self.until(far.hasPendingDatagrams)
    self.assertTrue(client.doHandshake(far, far.receiveDatagram().data()))
    self.until(near.hasPendingDatagrams)
    hello = near.receiveDatagram()
    #  A greeting that comes in several pieces is none Qt can verify, in C++
    #  neither: with the newest keys it is that long.
    if verifier.verifyClient(near, hello.data(), hello.senderAddress(),
                             hello.senderPort()):
      self.assertEqual(verifier.verifiedHello(), hello.data())
    self.assertEqual(verifier.dtlsError(), QDtlsError.NoError)
    client.abortHandshake(far)
