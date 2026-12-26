"""
TestAskedOfQt asks what Qt asks of what a program may write for the network:
who keeps answers, who names a proxy and who takes connections, on objects
that pass for such as Qt made. By hand: Charon leaves what works on files
and on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import socket
import time
from typing import Any, List
from unittest import mock

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QDateTime, QHash, QUrl, QVariant
from cutienator.QtNetwork import QAbstractNetworkCache, QHostAddress
from cutienator.QtNetwork import QHostInfo, QLocalServer, QLocalSocket
from cutienator.QtNetwork import QNetworkCacheMetaData, QNetworkDiskCache
from cutienator.QtNetwork import QNetworkProxy, QNetworkProxyFactory
from cutienator.QtNetwork import QNetworkProxyQuery, QNetworkRequest

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts
from tests.charon_test import CharonTest
from tests.in_folder import InFolder
from tests.noted_test import plain

PAGE, OTHER = (QUrl('http://charon.test/page'),
               QUrl('http://charon.test/other'))
ATTRIBUTE = QNetworkRequest.Attribute
STATUS = ATTRIBUTE.HttpStatusCodeAttribute
AGO = QDateTime.fromSecsSinceEpoch(1000000000)


def about(url: QUrl) -> QNetworkCacheMetaData:
  """Gives what is known of an answer. One without a header Qt does not
  find again on the disk."""
  out = QNetworkCacheMetaData()
  out.setUrl(url)
  out.setSaveToDisk(True)
  out.setLastModified(AGO)
  out.setRawHeaders([(QByteArray(b'X-Word'), QByteArray(b'hay'))])
  out.setAttributes(QHash[ATTRIBUTE, QVariant]({STATUS: QVariant(200)}))
  return out


def seen(one: Any) -> Any:
  """Gives what is compared of a thing that is handed over."""
  if isinstance(one, QNetworkCacheMetaData):
    return one.url().toString(), one.lastModified().toSecsSinceEpoch()
  if isinstance(one, QBuffer):
    return bytes(one.data())
  return plain(one)


class TestAskedOfQt(InFolder, AskedThroughQt, CharonTest):
  """QNetworkDiskCache, QAbstractNetworkCache, QLocalServer, the proxies and
  the names of this machine."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def files(self) -> List[str]:
    """Gives the files of the answers in the folder."""
    return [os.path.join(place, name).replace(os.sep, '/')
            for place, _, names in os.walk(self.folder)
            for name in names if name.endswith('.d')]

  def store(self, cache: Any, url: QUrl, words: bytes) -> None:
    """Has a cache keep an answer."""
    device = cache.prepare(about(url))
    self.assertIsNotNone(device)
    self.assertEqual(device.write(words), len(words))
    cache.insert(device)

  def test_cache_of_a_program(self) -> None:
    """All that a manager asks of who keeps answers comes to the program,
    and back."""
    held = QBuffer(QByteArray(b'needle'))
    self.assertAsked(
        QAbstractNetworkCache,
        ('metaData', (PAGE,), about(PAGE)),
        ('metaData', (OTHER,), QNetworkCacheMetaData()),
        ('updateMetaData', (about(OTHER),), None), ('data', (PAGE,), held),
        ('data', (OTHER,), None), ('remove', (PAGE,), True),
        ('remove', (OTHER,), False), ('cacheSize', (), 5 * 10 ** 9),
        ('prepare', (about(PAGE),), held),
        ('prepare', (about(OTHER),), None),
        ('insert', (held,), None), ('clear', (), None), look=seen)

  def test_cache_on_the_disk(self) -> None:
    """Kept in a file, found, changed, counted and taken out: by its own
    name and by that of the class that only names the functions."""
    for base in (QNetworkDiskCache, QAbstractNetworkCache):
      with self.subTest(base=base.__name__):
        one = QNetworkDiskCache()
        self.takeForQts(one)
        self.assertIsNone(base.prepare(one, about(PAGE)))
        one.setCacheDirectory(self.folder)
        device = base.prepare(one, about(PAGE))
        self.assertEqual(device.write(b'needle'), 6)
        self.assertEqual(self.files(), [])
        base.insert(one, device)
        self.assertEqual(len(self.files()), 1)
        self.assertEqual(bytes(base.data(one, PAGE).readAll()), b'needle')
        self.assertIsNone(base.data(one, OTHER))
        self.assertEqual(
            base.cacheSize(one), os.path.getsize(self.files()[0]))
        known = base.metaData(one, PAGE)
        self.assertEqual(seen(known), seen(about(PAGE)))
        self.assertFalse(base.metaData(one, OTHER).isValid())
        known.setLastModified(AGO.addDays(1))
        base.updateMetaData(one, known)
        self.assertEqual(
            base.metaData(one, PAGE).lastModified(), AGO.addDays(1))
        self.assertEqual(bytes(base.data(one, PAGE).readAll()), b'needle')
        self.assertFalse(base.remove(one, OTHER))
        self.assertTrue(base.remove(one, PAGE))
        self.assertEqual(self.files(), [])
        self.store(one, OTHER, b'pin')
        self.assertEqual(len(self.files()), 1)
        base.clear(one)
        self.assertEqual((self.files(), base.cacheSize(one)), ([], 0))

  def test_no_more_room(self) -> None:
    """What is too much goes, and it says how much is left."""
    one = QNetworkDiskCache()
    self.takeForQts(one)
    one.setCacheDirectory(self.folder)
    for number in range(4):
      self.store(one, QUrl('http://charon.test/%d' % number), b'x' * 5000)
    whole = sum(os.path.getsize(each) for each in self.files())
    self.assertEqual((one.expire(), len(self.files())), (whole, 4))
    one.setMaximumCacheSize(10000)
    left = one.expire()
    self.assertLess(left, 9000)
    self.assertEqual(
        left, sum(os.path.getsize(each) for each in self.files()))
    self.assertEqual(len(self.files()), 1)

  def test_proxies(self) -> None:
    """A program says for each question through whom to go."""

    class Own(QNetworkProxyFactory):
      """Has one for a host, and none for the others."""

      def queryProxy(self, query: Any = None) -> List[QNetworkProxy]:
        """Notes which."""
        asked.append((query.peerHostName(), query.peerPort()))
        if query.peerHostName() == 'hay.test':
          return [far, QNetworkProxy(QNetworkProxy.ProxyType.NoProxy)]
        return [QNetworkProxy(QNetworkProxy.ProxyType.NoProxy)]

    asked, kind = [], QNetworkProxy.ProxyType
    far = QNetworkProxy(kind.Socks5Proxy, '127.0.0.1', 9)
    with asQts(Own()) as one:
      ask = QNetworkProxyFactory.queryProxy
      self.assertEqual(
          [(each.type(), each.port())
           for each in ask(one, QNetworkProxyQuery('hay.test', 80))],
          [(kind.Socks5Proxy, 9), (kind.NoProxy, 0)])
      self.assertEqual(
          [each.type() for each in ask(one, QNetworkProxyQuery('b', 81))],
          [kind.NoProxy])
    self.assertEqual(asked, [('hay.test', 80), ('b', 81)])

  def test_connections_of_this_machine(self) -> None:
    """Who has come waits until he is asked for, in the order they came."""
    name = 'charon_asked_%d_%d' % (
        os.getpid(), time.monotonic_ns() % 10 ** 6)
    server = QLocalServer()
    self.takeForQts(server)
    self.assertFalse(server.hasPendingConnections())
    self.assertTrue(server.listen(name), server.errorString())
    self.addCleanup(server.close)
    self.assertIsNone(server.nextPendingConnection())
    clients = [QLocalSocket(), QLocalSocket()]
    for one, word in zip(clients, (b'first', b'second')):
      one.connectToServer(name)
      self.assertTrue(one.waitForConnected(5000), one.errorString())
      one.write(QByteArray(word))
      self.assertTrue(server.waitForNewConnection(5000)[0])
    for word in (b'first', b'second'):
      self.assertTrue(server.hasPendingConnections())
      come = server.nextPendingConnection()
      self.assertIs(come.parent(), server)
      self.until(lambda: come.bytesAvailable() >= len(word))
      self.assertEqual(bytes(come.readAll()), word)
    self.assertFalse(server.hasPendingConnections())
    self.assertIsNone(server.nextPendingConnection())

  def test_connection_handed_in(self) -> None:
    """A connection that was made elsewhere, by its number."""
    if not hasattr(socket, 'AF_UNIX') or os.name == 'nt':
      self.skipTest('a connection of Windows has another number')
    name = 'charon_handed_%d_%d' % (
        os.getpid(), time.monotonic_ns() % 10 ** 6)
    server, told = QLocalServer(), []
    self.takeForQts(server)
    self.assertTrue(server.listen(name), server.errorString())
    self.addCleanup(server.close)
    near, far = socket.socketpair()
    self.addCleanup(near.close)
    server.newConnection.connect(lambda: told.append(1))
    server.incomingConnection(far.detach())
    self.assertTrue(server.hasPendingConnections())
    come = server.nextPendingConnection()
    self.assertEqual(come.state(), QLocalSocket.LocalSocketState.
                     ConnectedState)
    near.sendall(b'needle')
    self.until(lambda: come.bytesAvailable() == 6)
    self.assertEqual(bytes(come.readAll()), b'needle')
    self.assertEqual(come.write(QByteArray(b'pin')), 3)
    self.assertTrue(come.flush())
    self.assertEqual(near.recv(3), b'pin')
    come.abort()

  def test_name_of_the_network(self) -> None:
    """The network this machine is in, as whoever runs the program says it:
    Unix takes it from there before it asks its files."""
    with mock.patch.dict(os.environ, {'LOCALDOMAIN': 'needle.test'}):
      found = QHostInfo.localDomainName()
    self.assertIsInstance(found, str)
    if os.name != 'nt':
      self.assertEqual(found, 'needle.test')

  def test_address_that_is_none(self) -> None:
    """Of the form that reads a struct of C at an address Python can only
    hand over None, and that is refused: Qt would read it."""
    with self.assertRaises(ValueError):
      QHostAddress(None)
    one = QHostAddress('127.0.0.1')
    with self.assertRaises(ValueError):
      one.setAddress(None)
    self.assertEqual(one.toString(), '127.0.0.1')
