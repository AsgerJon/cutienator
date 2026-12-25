"""
TestNames asks a small server of names in this program, and none outside. By
hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import socket
import struct
import threading
import unittest

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEventLoop, QTimer
from cutienator.QtNetwork import QDnsLookup, QHostAddress, QNetworkProxy
from cutienator.QtNetwork import QNetworkProxyFactory, QNetworkProxyQuery

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
KIND = QDnsLookup.Type


def name(words: str) -> bytes:
  """Gives a name as a server of names writes it."""
  return b''.join(bytes((len(each),)) + each.encode()
                  for each in words.split('.')) + b'\0'


#  What the server knows, by the number of the kind of record.
KNOWN = {
    1: [bytes((10, 0, 0, 5)), bytes((10, 0, 0, 6))],
    5: [name('other.test')],
    15: [struct.pack('>H', 10) + name('mail.test')],
    16: [b'\x05hello\x05there'],
    33: [struct.pack('>HHH', 1, 2, 5060) + name('sip.test')]}


class TestNames(BaseTest):
  """QDnsLookup and QNetworkProxyFactory."""

  @classmethod
  def setUpClass(cls) -> None:
    """The server, in a thread of its own."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    cls.server.bind(('127.0.0.1', 0))
    cls.port = cls.server.getsockname()[1]
    thread = threading.Thread(target=cls.serve, daemon=True)
    thread.start()

  @classmethod
  def tearDownClass(cls) -> None:
    """An empty letter ends the server."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as one:
      one.sendto(b'', ('127.0.0.1', cls.port))
    super().tearDownClass()

  @classmethod
  def serve(cls) -> None:
    """Answers each question of 'a.test', and knows no other name."""
    while True:
      data, where = cls.server.recvfrom(4096)
      if not data:
        cls.server.close()
        return
      end = data.index(b'\0', 12) + 5
      asked = data[12:end]
      kind = struct.unpack('>H', asked[-4:-2])[0]
      isKnown = asked.startswith(name('a.test'))
      found = KNOWN.get(kind, []) if isKnown else []
      out = data[:2] + struct.pack(
          '>HHHHH', 0x8180 if isKnown else 0x8183, 1, len(found), 0, 0)
      out += asked
      for each in found:
        out += b'\xc0\x0c' + struct.pack(
            '>HHIH', kind, 1, 300, len(each)) + each
      cls.server.sendto(out, where)

  def ask(self, kind: QDnsLookup.Type, words: str = 'a.test') -> QDnsLookup:
    """Asks the server, and waits for the answer."""
    one, loop = QDnsLookup(kind, words, HERE, self.port), QEventLoop()
    self.assertEqual((one.type(), one.name()), (kind, words))
    self.assertEqual(one.nameserver(), HERE)
    self.assertEqual(one.nameserverPort(), self.port)
    one.finished.connect(loop.quit)
    QTimer.singleShot(30000, loop.quit)
    one.lookup()
    loop.exec()
    self.assertTrue(one.isFinished())
    if one.error() == QDnsLookup.Error.ResolverError:
      raise unittest.SkipTest(one.errorString())
    return one

  def test_records(self) -> None:
    """One kind after another."""
    one = self.ask(KIND.A)
    self.assertEqual(one.error(), QDnsLookup.Error.NoError)
    self.assertEqual(
        sorted(each.value().toString() for each in one.hostAddressRecords()),
        ['10.0.0.5', '10.0.0.6'])
    self.assertEqual(
        {(each.name(), each.timeToLive())
         for each in one.hostAddressRecords()}, {('a.test', 300)})
    found = self.ask(KIND.MX).mailExchangeRecords()
    self.assertEqual([(each.exchange(), each.preference())
                      for each in found], [('mail.test', 10)])
    found = self.ask(KIND.TXT).textRecords()
    self.assertEqual([[bytes(part) for part in each.values()]
                      for each in found], [[b'hello', b'there']])
    found = self.ask(KIND.SRV).serviceRecords()
    self.assertEqual(
        [(each.target(), each.port(), each.priority(), each.weight())
         for each in found], [('sip.test', 5060, 1, 2)])
    found = self.ask(KIND.CNAME).canonicalNameRecords()
    self.assertEqual([each.value() for each in found], ['other.test'])

  def test_unknown(self) -> None:
    """A name the server does not know."""
    one = self.ask(KIND.A, 'none.test')
    self.assertEqual(one.error(), QDnsLookup.Error.NotFoundError)
    self.assertNotEqual(one.errorString(), '')
    self.assertEqual(len(one.hostAddressRecords()), 0)

  def test_way_out(self) -> None:
    """Which way a program goes out is up to a function of its own."""
    asked = []

    class Factory(QNetworkProxyFactory):
      """Sends everything one way."""

      def queryProxy(self, query: QNetworkProxyQuery) -> list:
        """Notes the host, and gives the way."""
        asked.append(query.peerHostName())
        return [QNetworkProxy(
            QNetworkProxy.ProxyType.HttpProxy, 'way.test', 8080)]

    held = QNetworkProxyFactory.usesSystemConfiguration()
    self.addCleanup(QNetworkProxyFactory.setUseSystemConfiguration, held)
    factory = Factory()
    QNetworkProxyFactory.setApplicationProxyFactory(factory)
    self.addCleanup(QNetworkProxyFactory.setApplicationProxyFactory, None)
    found = QNetworkProxyFactory.proxyForQuery(
        QNetworkProxyQuery('goal.test', 80))
    self.assertEqual(asked, ['goal.test'])
    self.assertEqual([(each.hostName(), each.port()) for each in found],
                     [('way.test', 8080)])
