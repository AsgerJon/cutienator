"""
TestEndsOfConnections takes apart what two nodes speak through: the server
and the client Qt makes for an address, the devices between them, devices of
a program, and what says which signals and functions an object shares. By
hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QMetaMethod, QObject, QUrl
from cutienator.QtNetwork import QAbstractSocket
from cutienator.occult import Rituals

from tests.noted_test import NotedTest

if 'QtRemoteObjects' not in Rituals.getInstalledParts():
  raise SkipTest('QtRemoteObjects is not installed here')

from cutienator.QtRemoteObjects import QRemoteObjectNode, QtROClientFactory
from cutienator.QtRemoteObjects import QtROClientIoDevice, QtROIoDeviceBase
from cutienator.QtRemoteObjects import QtROServerFactory
from cutienator.QtRemoteObjects import QtROServerIoDevice, SourceApiMap

ERROR = QRemoteObjectNode.ErrorCode
NAMES = ('write', 'isOpen', 'close', 'bytesAvailable', 'deviceType')


def written(base: type) -> Any:
  """Gives an object of a class of a program built on one of the devices,
  which reads and writes a buffer."""

  class Device(NotedTest.noting(base, *NAMES)):
    """Writes what it must."""

    def __init__(self) -> None:
      """The buffer is open."""
      super().__init__()
      self.steps = []  # type: List[str]
      self.buffer = QBuffer()
      self.buffer.open(QIODevice.OpenModeFlag.ReadWrite)

    def connection(self) -> QIODevice:
      """Gives the buffer."""
      return self.buffer

    def doClose(self) -> None:
      """Closes it."""
      self.steps.append('close')
      self.buffer.close()

    def connectToServer(self) -> None:
      """Notes it."""
      self.steps.append('connect')

    def doDisconnectFromServer(self) -> None:
      """Notes it."""
      self.steps.append('disconnect')

    def deviceType(self) -> str:
      """The first of them has no name of its own."""
      return 'mine' if base is QtROIoDeviceBase else super().deviceType()

  return Device()


class Api(SourceApiMap):
  """Says of an object that it has one of each."""

  def name(self) -> str:
    """The name it is shared by."""
    return 'hay'

  def typeName(self, *index: int) -> Any:
    """The name of its class, or what a function of it gives."""
    return QByteArray(b'int') if index else 'Stack'

  def enumCount(self) -> int:
    """None."""
    return 0

  def propertyCount(self) -> int:
    """One."""
    return 1

  def signalCount(self) -> int:
    """One."""
    return 1

  def methodCount(self) -> int:
    """One."""
    return 1

  def sourceEnumIndex(self, index: int) -> int:
    """None."""
    return -1

  def sourcePropertyIndex(self, index: int) -> int:
    """Its place."""
    return index

  def sourceSignalIndex(self, index: int) -> int:
    """Its place."""
    return index

  def sourceMethodIndex(self, index: int) -> int:
    """Its place."""
    return index

  def signalParameterCount(self, index: int) -> int:
    """None."""
    return 0

  def signalParameterType(self, index: int, at: int) -> int:
    """None."""
    return 0

  def signalSignature(self, index: int) -> QByteArray:
    """How it is written."""
    return QByteArray(b'told()')

  def signalParameterNames(self, index: int) -> List[QByteArray]:
    """None."""
    return []

  def methodParameterCount(self, index: int) -> int:
    """None."""
    return 0

  def methodParameterType(self, index: int, at: int) -> int:
    """None."""
    return 0

  def methodSignature(self, index: int) -> QByteArray:
    """How it is written."""
    return QByteArray(b'tell()')

  def methodType(self, index: int) -> QMetaMethod.MethodType:
    """A slot."""
    return QMetaMethod.MethodType.Slot

  def methodParameterNames(self, index: int) -> List[QByteArray]:
    """None."""
    return []

  def propertyIndexFromSignal(self, index: int) -> int:
    """Its place."""
    return index

  def propertyRawIndexFromSignal(self, index: int) -> int:
    """Its place."""
    return index

  def objectSignature(self) -> QByteArray:
    """A word for all of it."""
    return QByteArray(b'word')


class TestEndsOfConnections(NotedTest):
  """The factories, the servers and the devices, and SourceApiMap."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def ends(self, address: str) -> tuple:
    """Gives a server at an address, the client that has come, and the
    device the server has for it."""
    parent = QObject()
    server = QtROServerFactory.instance().create(QUrl(address), parent)
    self.assertIsNotNone(server, address)
    self.assertIs(server.parent(), parent)
    self.assertFalse(server.hasPendingConnections())
    come = []
    server.newConnection.connect(lambda: come.append(1))
    self.assertTrue(server.listen(QUrl(address)))
    self.assertEqual(server.serverError(),
                     QAbstractSocket.SocketError.UnknownSocketError)
    client = QtROClientFactory.instance().create(server.address(), parent)
    self.assertIs(client.parent(), parent)
    self.assertEqual(client.url(), server.address())
    client.connectToServer()
    self.until(lambda: come and client.isOpen())
    self.assertTrue(server.hasPendingConnections())
    device = server.nextPendingConnection()
    self.assertFalse(server.hasPendingConnections())
    client.held = parent
    return server, client, device

  def test_which_there_are(self) -> None:
    """An address says by its scheme what is made for it."""
    for one in (QtROClientFactory.instance(), QtROServerFactory.instance()):
      kind = type(one)
      for address, isKnown in (('local:hay', True), ('hay:stack', False),
                               ('tcp://127.0.0.1:0', True)):
        with self.subTest(kind=kind.__name__, address=address):
          self.assertIs(one.isValid(QUrl(address)), isKnown)
          made = one.create(QUrl(address))
          self.assertIs(made is not None, isKnown)
          copy = kind(one)
          self.assertIsNot(copy, one)
          self.assertIs(copy.isValid(QUrl(address)), isKnown)

  def test_both_ways(self) -> None:
    """What one end writes the other one has, by either kind of socket."""
    name = 'local:charon_%d_%d' % (os.getpid(), time.monotonic_ns() % 10**6)
    for address in ('tcp://127.0.0.1:0', name):
      with self.subTest(address=address):
        server, client, device = self.ends(address)
        if address == name:
          self.assertEqual(server.address(), QUrl(name))
        else:
          self.assertGreater(server.address().port(), 0)
        for one, other in ((client, device), (device, client)):
          told = []
          other.readyRead.connect(lambda: told.append(1))
          one.write(QByteArray(b'needle'))
          one.write(QByteArray(b'haystack'), 3)
          self.until(lambda: other.bytesAvailable() == 9)
          self.assertTrue(told)
          self.assertEqual(
              bytes(other.connection().readAll()), b'needlehay')
          self.assertEqual(other.bytesAvailable(), 0)
        gone, again = [], []
        device.disconnected.connect(lambda: gone.append(1))
        client.shouldReconnect.connect(again.append)
        client.disconnectFromServer()
        self.until(lambda: gone)
        self.assertIn(client, again)
        #  Who listens cannot begin to: it has to have ended before.
        where = server.address()
        self.assertFalse(server.listen(where))
        server.close()
        self.assertFalse(server.hasPendingConnections())
        self.assertTrue(server.listen(where))
        server.close()

  def test_closed(self) -> None:
    """A device that closes takes nothing more."""
    for which in (1, 2):
      with self.subTest(which=which):
        one = self.ends('tcp://127.0.0.1:0')[which]
        self.assertTrue(one.isOpen())
        self.assertFalse(one.isClosing())
        self.assertEqual(one.deviceType(), (
            'QtROClientIoDevice', 'QtROServerIoDevice')[which - 1])
        one.close()
        self.assertTrue(one.isClosing())
        self.assertFalse(one.isOpen())
        one.write(QByteArray(b'needle'))
        self.assertEqual(one.connection().bytesToWrite(), 0)

  def test_what_goes_through(self) -> None:
    """A device keeps the names of the objects it carries."""
    one = self.ends('tcp://127.0.0.1:0')[1]
    self.assertEqual({*one.remoteObjects()}, set())
    for name in ('a', 'b', 'a'):
      one.addSource(name)
    self.assertEqual({*one.remoteObjects()}, {'a', 'b'})
    one.removeSource('a')
    self.assertEqual({*one.remoteObjects()}, {'b'})

  def test_parted_by_hand(self) -> None:
    """What the server and the client do inside, a step at a time."""
    for isServer in (False, True):
      with self.subTest(isServer=isServer):
        parent, there = QObject(), QUrl('tcp://127.0.0.1:0')
        server = QtROServerFactory.instance().create(there, parent)
        self.assertTrue(server.listen(there))
        client = QtROClientFactory.instance().create(
            server.address(), parent)
        client.connectToServer()
        self.until(server.hasPendingConnections)
        device = server.configureNewConnection()
        self.assertIsInstance(device, QtROServerIoDevice)
        self.assertFalse(server.hasPendingConnections())
        self.until(client.isOpen)
        gone, again = [], []
        device.disconnected.connect(lambda: gone.append(1))
        client.shouldReconnect.connect(again.append)
        if isServer:
          device.doClose()
        else:
          client.doDisconnectFromServer()
        self.until(lambda: gone and again)
        client.setUrl(QUrl('tcp://127.0.0.1:9'))
        self.assertEqual(client.url(), QUrl('tcp://127.0.0.1:9'))
        self.assertTold(client, 'setError', ERROR.HostUrlInvalid)
        self.assertTold(client, 'shouldReconnect', client)
        self.assertTold(device, 'readyRead')
        self.assertTold(device, 'disconnected')
        self.assertTold(server, 'newConnection')

  def test_of_a_program(self) -> None:
    """A device of a program, whose bytes go into a buffer."""
    for base in (QtROIoDeviceBase, QtROClientIoDevice, QtROServerIoDevice):
      with self.subTest(base=base.__name__):
        one = written(base)
        self.assertTrue(one.isOpen())
        one.write(QByteArray(b'needle'))
        one.write(QByteArray(b'haystack'), 3)
        self.assertNoted(one, 'write', b'needle')
        self.assertNoted(one, 'write', b'haystack', 3)
        self.assertEqual(bytes(one.buffer.data()), b'needlehay')
        one.buffer.seek(5)
        self.assertEqual(one.bytesAvailable(), 4)
        self.assertEqual(
            one.deviceType(),
            'mine' if base is QtROIoDeviceBase else base.__name__)
        one.close()
        self.assertEqual(one.steps, ['close'])
        self.assertFalse(one.isOpen())
        self.assertFalse(one.buffer.isOpen())

  def test_client_of_a_program(self) -> None:
    """A client of a program is told to part, and asks to come again."""
    one, again = written(QtROClientIoDevice), []
    one.shouldReconnect.connect(again.append)
    one.setUrl(QUrl('hay:stack'))
    self.assertEqual(one.url(), QUrl('hay:stack'))
    one.disconnectFromServer()
    self.assertEqual((one.steps, again), (['disconnect'], [one]))

  def test_what_an_object_shares(self) -> None:
    """What need not be written: the name of a class is made of its type,
    and nothing of it is an adapter's."""
    kind = self.noting(Api, 'className', 'isDynamic', 'isAdapterSignal',
                       'isAdapterMethod', 'isAdapterProperty')
    one = kind()
    self.assertEqual(bytes(one.className()), b'StackSource')
    self.assertIs(one.isDynamic(), False)
    for name in ('Signal', 'Method', 'Property'):
      self.assertIs(getattr(one, 'isAdapter' + name)(0), False)
      self.assertNoted(one, 'isAdapter' + name, 0, gives=False)
