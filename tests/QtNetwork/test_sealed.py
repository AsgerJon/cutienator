"""
TestSealed has two ends in this program speak so that nobody else can read
it, with a certificate made for the test. By hand: Charon leaves what works
on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import shutil
import subprocess
import time
import unittest
from typing import Any, Callable

from cutienator.QtCore import QCoreApplication, QEventLoop
from cutienator.QtNetwork import QAbstractSocket, QHostAddress
from cutienator.QtNetwork import QNetworkProxy, QSsl, QSslCertificate
from cutienator.QtNetwork import QSslConfiguration, QSslError, QSslKey
from cutienator.QtNetwork import QSslServer, QSslSocket

from tests.in_folder import InFolder

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
NAME = 'charon.test'


class TestSealed(InFolder):
  """QSslServer and QSslSocket."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application, and the certificate a program."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    if not QSslSocket.supportsSsl():
      raise unittest.SkipTest('this machine has no library Qt seals with')
    if shutil.which('openssl') is None:
      raise unittest.SkipTest("the program 'openssl' is not there")

  def until(self, isDone: Callable[[], Any]) -> None:
    """Lets Qt work until something is so."""
    end = time.monotonic() + 30
    while not isDone():
      self.assertLess(time.monotonic(), end, 'it took too long')
      QCoreApplication.processEvents(
          QEventLoop.ProcessEventsFlag.AllEvents, 10)

  def setUp(self) -> None:
    """A certificate that signs itself, and a server that shows it."""
    super().setUp()
    made = subprocess.run(
        ['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes',
         '-keyout', 'key.pem', '-out', 'cert.pem', '-days', '2',
         '-subj', '/CN=' + NAME, '-addext',
         'subjectAltName=DNS:' + NAME], stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT)
    if made.returncode:
      self.skipTest(made.stdout.decode(errors='replace'))
    self.certificate = QSslCertificate(self.read('cert.pem'))
    self.assertFalse(self.certificate.isNull())
    key = QSslKey(self.read('key.pem'), QSsl.KeyAlgorithm.Rsa)
    self.assertFalse(key.isNull())
    self.assertEqual(key.length(), 2048)
    shown = QSslConfiguration.defaultConfiguration()
    shown.setLocalCertificate(self.certificate)
    shown.setPrivateKey(key)
    self.server = QSslServer()
    self.server.setSslConfiguration(shown)
    self.assertEqual(
        self.server.sslConfiguration().localCertificate(), self.certificate)
    self.server.setHandshakeTimeout(20000)
    self.assertEqual(self.server.handshakeTimeout(), 20000)
    self.assertTrue(self.server.listen(HERE), self.server.errorString())
    self.addCleanup(self.server.close)

  def client(self) -> QSslSocket:
    """Gives a socket that goes straight there."""
    one = QSslSocket()
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    return one

  def test_trusted(self) -> None:
    """One that is told to trust the certificate."""
    one, sealed = self.client(), []
    trusting = QSslConfiguration.defaultConfiguration()
    trusting.setCaCertificates([self.certificate])
    one.setSslConfiguration(trusting)
    one.encrypted.connect(lambda: sealed.append(1))
    self.assertEqual(one.mode(), QSslSocket.SslMode.UnencryptedMode)
    self.assertFalse(one.isEncrypted())
    one.setPeerVerifyName(NAME)
    self.assertEqual(one.peerVerifyName(), NAME)
    one.connectToHostEncrypted('127.0.0.1', self.server.serverPort(), NAME)
    self.until(lambda: sealed and self.server.hasPendingConnections())
    two = self.server.nextPendingConnection()
    self.assertIsInstance(two, QSslSocket)
    self.assertTrue(one.isEncrypted())
    self.assertTrue(two.isEncrypted())
    self.assertEqual(one.mode(), QSslSocket.SslMode.SslClientMode)
    self.assertEqual(two.mode(), QSslSocket.SslMode.SslServerMode)
    self.assertEqual(one.peerCertificate(), self.certificate)
    self.assertEqual(two.localCertificate(), self.certificate)
    self.assertEqual(len(one.peerCertificateChain()), 1)
    self.assertEqual(len(one.sslHandshakeErrors()), 0)
    self.assertFalse(one.sessionCipher().isNull())
    self.assertEqual(one.sessionCipher(), two.sessionCipher())
    self.assertEqual(one.sessionProtocol(), two.sessionProtocol())
    one.write(b'nobody reads this')
    self.until(lambda: two.bytesAvailable() == 17)
    self.assertEqual(bytes(two.readAll()), b'nobody reads this')
    two.write(b'back')
    self.until(lambda: one.bytesAvailable() == 4)
    self.assertEqual(bytes(one.readAll()), b'back')

  def test_not_trusted(self) -> None:
    """One that does not know the certificate goes no further."""
    one, told, gone = self.client(), [], []
    one.sslErrors.connect(told.extend)
    one.errorOccurred.connect(gone.append)
    one.connectToHostEncrypted('127.0.0.1', self.server.serverPort(), NAME)
    self.until(lambda: gone)
    self.assertEqual(
        gone[0], QAbstractSocket.SocketError.SslHandshakeFailedError)
    self.assertIn(QSslError.SslError.SelfSignedCertificate,
                  [each.error() for each in told])
    self.assertFalse(one.isEncrypted())

  def test_trusted_all_the_same(self) -> None:
    """The program looks at the errors, and goes on."""
    one, sealed = self.client(), []
    one.sslErrors.connect(lambda errors: one.ignoreSslErrors())
    one.encrypted.connect(lambda: sealed.append(1))
    one.connectToHostEncrypted('127.0.0.1', self.server.serverPort(), NAME)
    self.until(lambda: sealed)
    self.assertTrue(one.isEncrypted())
    self.assertGreater(len(one.sslHandshakeErrors()), 0)
