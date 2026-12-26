"""
TestAnswersSealed has who takes the answers of a server that lets one in
listen with a certificate, and joins him. Nobody speaks HTTP. By hand: Charon
leaves what works on the network to it, and has no certificate.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from cutienator.QtCore import QUrl
from cutienator.QtNetwork import QNetworkProxy, QSslConfiguration
from cutienator.QtNetwork import QSslSocket
from cutienator.occult import Rituals

from tests.sealed_test import HERE, NAME, SealedTest

if 'QtNetworkAuth' not in Rituals.getInstalledParts():
  raise SkipTest('QtNetworkAuth is not installed here')

from cutienator.QtNetworkAuth import QOAuthHttpServerReplyHandler


class TestAnswersSealed(SealedTest):
  """QOAuthHttpServerReplyHandler."""

  def test_listens_sealed(self) -> None:
    """With a certificate it listens, and shows that to who comes; with
    none it does not begin."""
    one = QOAuthHttpServerReplyHandler()
    one.close()
    self.assertFalse(one.listen(QSslConfiguration(), HERE, 0))
    self.assertFalse(one.isListening())
    self.assertTrue(one.listen(self.shown(), HERE, 0))
    self.addCleanup(one.close)
    self.assertTrue(one.isListening())
    where = QUrl(one.callback())
    self.assertEqual((where.scheme(), where.port()), ('https', one.port()))
    guest = QSslSocket()
    self.addCleanup(guest.abort)
    guest.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    guest.setSslConfiguration(self.trusting())
    guest.connectToHostEncrypted('127.0.0.1', one.port(), NAME)
    self.until(guest.isEncrypted)
    self.assertEqual(guest.peerCertificate(), self.certificate)
