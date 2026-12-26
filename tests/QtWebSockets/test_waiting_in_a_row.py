"""
TestWaitingInARow asks a server of web sockets for those who have come, as
Qt asks one it made. By hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QUrl
from cutienator.QtNetwork import QHostAddress, QNetworkProxy

from tests.charon_test import CharonTest
from tests.kept_test import KeptTest

if 'QtWebSockets' not in Rituals.getInstalledParts():
  raise SkipTest('QtWebSockets is not installed here')

from cutienator.QtWebSockets import QWebSocket, QWebSocketServer

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)


class TestWaitingInARow(KeptTest, CharonTest):
  """QWebSocketServer."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_one_after_the_other(self) -> None:
    """Who has come first is given first, each once, and then none."""
    server = QWebSocketServer(
        'Charon', QWebSocketServer.SslMode.NonSecureMode)
    self.takeForQts(server)
    server.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    self.assertTrue(server.listen(HERE), server.errorString())
    self.addCleanup(server.close)
    self.assertIsNone(server.nextPendingConnection())
    come, there = [], []  # type: List[int], List[QWebSocket]
    server.newConnection.connect(lambda: come.append(1))
    for path in ('/first', '/second'):
      one = QWebSocket('http://here')
      self.addCleanup(one.abort)
      one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
      count = len(come)
      one.open(QUrl(server.serverUrl().toString() + path))
      self.until(lambda: len(come) > count and one.isValid())
      there.append(one)
    found = [server.nextPendingConnection() for _ in there]
    self.assertEqual([each.requestUrl().path() for each in found],
                     ['/first', '/second'])
    self.assertEqual([each.peerPort() for each in found],
                     [each.localPort() for each in there])
    self.assertFalse(server.hasPendingConnections())
    self.assertIsNone(server.nextPendingConnection())
