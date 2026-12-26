"""
TestAskedOfNodes asks what Qt asks of the parts of a node on objects that
pass for such as Qt made: the map of what an object shares, the stores, the
nodes and their hosts. By hand: Charon has no object of a class that is all
abstract, and leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from itertools import count
from typing import Any
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QMetaMethod
from cutienator.QtCore import QObject, QSettings, QTimer, QTimerEvent, QUrl
from cutienator.QtCore import QVariant
from cutienator.QtNetwork import QLocalServer
from cutienator.occult import Rituals

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts
from tests.charon_test import CharonTest
from tests.in_folder import InFolder
from tests.noted_test import plain

if 'QtRemoteObjects' not in Rituals.getInstalledParts():
  raise SkipTest('QtRemoteObjects is not installed here')

from cutienator.QtRemoteObjects import QRemoteObjectAbstractPersistedStore
from cutienator.QtRemoteObjects import QRemoteObjectHost
from cutienator.QtRemoteObjects import QRemoteObjectHostBase
from cutienator.QtRemoteObjects import QRemoteObjectNode
from cutienator.QtRemoteObjects import QRemoteObjectRegistryHost
from cutienator.QtRemoteObjects import QRemoteObjectSettingsStore
from cutienator.QtRemoteObjects import QtROClientFactory, QtROIoDeviceBase
from cutienator.QtRemoteObjects import QtROServerFactory, SourceApiMap

ERROR = QRemoteObjectNode.ErrorCode
KIND = QMetaMethod.MethodType
NUMBERS = count()


def seen(one: Any) -> Any:
  """Gives what is compared of a thing: of a list, all that is in it."""
  if hasattr(one, '__iter__') and not isinstance(
      one, (str, bytes, QByteArray)):
    return [plain(each) for each in one]
  return plain(one)


class TestAskedOfNodes(InFolder, AskedThroughQt, CharonTest):
  """SourceApiMap, the stores, QRemoteObjectNode and its hosts."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def place() -> QUrl:
    """Gives an address on this machine that nobody else has."""
    return QUrl('local:charon_asked_%d_%d' % (os.getpid(), next(NUMBERS)))

  def test_map_of_an_object(self) -> None:
    """Each question about what an object shares comes to the program with
    its places, the first before the second, and the answer to Qt."""
    self.assertAsked(
        SourceApiMap,
        ('name', (), 'hay'), ('typeName', (), 'Stack'),
        ('typeName', (3,), QByteArray(b'double')),
        ('className', (), QByteArray(b'Mine')),
        ('enumCount', (), 11), ('propertyCount', (), 12),
        ('signalCount', (), 13), ('methodCount', (), 14),
        ('sourceEnumIndex', (2,), 21), ('sourcePropertyIndex', (3,), 22),
        ('sourceSignalIndex', (4,), 23), ('sourceMethodIndex', (5,), 24),
        ('signalParameterCount', (6,), 25),
        ('signalParameterType', (7, 1), 26),
        ('signalSignature', (8,), QByteArray(b'told(int)')),
        ('signalParameterNames', (9,), [QByteArray(b'a'), QByteArray(b'b')]),
        ('methodParameterCount', (10,), 27),
        ('methodParameterType', (11, 2), 28),
        ('methodSignature', (12,), QByteArray(b'tell(int)')),
        ('methodType', (13,), KIND.Slot), ('methodType', (14,), KIND.Method),
        ('methodParameterNames', (15,), [QByteArray(b'c')]),
        ('propertyIndexFromSignal', (16,), 29),
        ('propertyRawIndexFromSignal', (17,), 30),
        ('objectSignature', (), QByteArray(b'word')),
        ('isDynamic', (), True), ('isAdapterSignal', (18,), True),
        ('isAdapterMethod', (19,), True), ('isAdapterProperty', (20,), True),
        look=seen)

  def test_map_as_qt_has_it(self) -> None:
    """What Qt answers where the program writes no more than it must: the
    class is that of the type, and nothing is of an adapter."""
    one = self.assertAsked(SourceApiMap, ('typeName', (), 'Stack'))
    with asQts(one):
      self.assertEqual(bytes(SourceApiMap.className(one)), b'StackSource')
      self.assertEqual(one.came[-1], ('typeName',))
      self.assertIs(SourceApiMap.isDynamic(one), False)
      for name in ('Signal', 'Method', 'Property'):
        asked = getattr(SourceApiMap, 'isAdapter' + name)
        self.assertIs(asked(one, 3), False, name)

  def test_store_of_a_program(self) -> None:
    """What an object stood at goes to the store, and comes back."""
    word, values = QByteArray(b'word'), [QVariant(3), QVariant('needle')]
    self.assertAsked(
        QRemoteObjectAbstractPersistedStore,
        ('saveProperties', ('hay', word, values), None),
        ('restoreProperties', ('stack', word), values),
        ('restoreProperties', ('hay', word), []), look=seen)

  def test_store_of_qt(self) -> None:
    """The store Qt has keeps all by the name and the signature, in the
    settings of the program."""
    ini, user = QSettings.Format.IniFormat, QSettings.Scope.UserScope
    before = QSettings.defaultFormat()
    name = QSettings(ini, user, 'charon').fileName()
    names = (self.app.organizationName(), self.app.applicationName())
    self.addCleanup(QSettings.setDefaultFormat, before)
    self.addCleanup(QSettings.setPath, ini, user, os.path.dirname(name))
    self.addCleanup(self.app.setOrganizationName, names[0])
    self.addCleanup(self.app.setApplicationName, names[1])
    QSettings.setDefaultFormat(ini)
    QSettings.setPath(ini, user, self.folder)
    self.app.setOrganizationName('charon')
    self.app.setApplicationName('asked')
    one, word = QRemoteObjectSettingsStore(), QByteArray(b'word')
    self.takeForQts(one)
    one.saveProperties('hay', word, [QVariant('needle'), QVariant('pin')])
    one.saveProperties('stack', word, [QVariant('straw')])
    self.assertIn(b'needle', self.read('charon/asked.ini'))
    for name, sign, wanted in (
        ('hay', word, ['needle', 'pin']), ('stack', word, ['straw']),
        ('hay', QByteArray(b'other'), []), ('none', word, [])):
      with self.subTest(name=name, sign=bytes(sign)):
        self.assertEqual(seen(one.restoreProperties(name, sign)), wanted)

  def test_named(self) -> None:
    """The name of a node is that of the object, also for a host."""
    one, host = QRemoteObjectNode(), QRemoteObjectHost()
    self.takeForQts(one, host)
    one.setName('hay')
    QRemoteObjectHostBase.setName(host, 'stack')
    self.assertEqual((one.objectName(), host.objectName()),
                     ('hay', 'stack'))

  def test_address_of_a_host(self) -> None:
    """Its address is set once, and only one Qt knows, unless it is told
    that a program sees to it."""
    where, other = self.place(), QRemoteObjectHost()
    one = QRemoteObjectHost()
    self.takeForQts(one, other)
    base = QRemoteObjectHostBase
    ask, put, schemes = base.hostUrl, base.setHostUrl, base.AllowedSchemas
    self.assertEqual(ask(one), QUrl())
    self.assertFalse(
        put(one, QUrl('hay:stack'), schemes.BuiltInSchemasOnly))
    self.assertEqual(one.lastError(), ERROR.HostUrlInvalid)
    self.assertTrue(put(one, where))
    self.assertEqual(ask(one), where)
    self.assertFalse(put(one, self.place()))
    self.assertEqual(one.lastError(), ERROR.ServerAlreadyCreated)
    self.assertTrue(
        put(other, QUrl('hay:stack'), schemes.AllowExternalRegistration))
    self.assertEqual(ask(other), QUrl('hay:stack'))
    #  And somebody finds it there.
    node, clock = QRemoteObjectNode(), QTimer()
    self.assertTrue(one.enableRemoting(clock, 'clock'))
    self.assertTrue(node.connectToNode(where))
    there = node.acquireDynamic('clock')
    self.assertTrue(there.waitForSource(30000))

  def test_registry(self) -> None:
    """The host of a registry has it at one address, once."""
    one, told, where = QRemoteObjectRegistryHost(), [], self.place()
    self.takeForQts(one)
    one.registryUrlChanged.connect(told.append)
    self.assertTrue(one.setRegistryUrl(where))
    self.assertEqual((one.registryUrl(), told), (where, [where]))
    self.assertFalse(one.setRegistryUrl(self.place()))
    self.assertEqual(one.lastError(), ERROR.ServerAlreadyCreated)
    self.assertEqual(one.registryUrl(), where)

  def test_asked_again(self) -> None:
    """With each turn of its clock a node knocks where nobody was before:
    here at once, for no other turn can come between."""
    node, where, server = QRemoteObjectNode(), self.place(), QLocalServer()
    self.takeForQts(node)
    self.assertTrue(node.connectToNode(where))
    self.assertTrue(server.listen(where.path()))
    self.addCleanup(server.close)
    self.assertFalse(server.hasPendingConnections())
    node.timerEvent(QTimerEvent(12345))
    self.assertTrue(server.waitForNewConnection(5000)[0])
    self.assertTrue(server.hasPendingConnections())

  def test_devices(self) -> None:
    """The two devices Qt makes for an address say what they are, by the
    name of the class they are both built on."""
    parent, where = QObject(), self.place()
    server = QtROServerFactory.instance().create(where, parent)
    client = QtROClientFactory.instance().create(where, parent)
    self.assertTrue(server.listen(where))
    client.connectToServer()
    self.until(lambda: server.hasPendingConnections() and client.isOpen())
    device = server.nextPendingConnection()
    self.assertEqual(
        [QtROIoDeviceBase.deviceType(each) for each in (client, device)],
        ['QtROClientIoDevice', 'QtROServerIoDevice'])
