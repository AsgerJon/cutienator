"""
TestNodesJoined joins nodes of this program over sockets it has itself, and
over a registry, keeps what objects stood at, and asks a model that lies in
another node. By hand: Charon leaves what works on the network to it, and
has no node, no store and no such model to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication
from cutienator.QtCore import QItemSelectionModel, QModelIndex
from cutienator.QtCore import QModelRoleData, QModelRoleDataSpan, QSettings
from cutienator.QtCore import QTimer, QTimerEvent, QUrl, QVariant, Qt
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtNetwork import QHostAddress, QLocalServer, QTcpServer
from cutienator.QtNetwork import QTcpSocket
from cutienator.cute import ClassInfo
from cutienator.occult import Rituals

from tests.in_folder import InFolder
from tests.noted_test import NotedTest

if 'QtRemoteObjects' not in Rituals.getInstalledParts():
  raise SkipTest('QtRemoteObjects is not installed here')

from cutienator.QtRemoteObjects import InitialAction
from cutienator.QtRemoteObjects import QRemoteObjectAbstractPersistedStore
from cutienator.QtRemoteObjects import QRemoteObjectHost
from cutienator.QtRemoteObjects import QRemoteObjectHostBase
from cutienator.QtRemoteObjects import QRemoteObjectNode
from cutienator.QtRemoteObjects import QRemoteObjectPendingCall
from cutienator.QtRemoteObjects import QRemoteObjectPendingCallWatcher
from cutienator.QtRemoteObjects import QRemoteObjectRegistry
from cutienator.QtRemoteObjects import QRemoteObjectRegistryHost
from cutienator.QtRemoteObjects import QRemoteObjectReplica
from cutienator.QtRemoteObjects import QRemoteObjectSettingsStore

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
SHOWN, EDIT = Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole
ERROR = QRemoteObjectNode.ErrorCode


class Store(QRemoteObjectAbstractPersistedStore):
  """Keeps in Python what objects stood at."""

  def __init__(self) -> None:
    """Nothing yet."""
    super().__init__()
    self.kept = {}  # type: Any

  def saveProperties(self, name: str, signature: QByteArray,
                     values: List[QVariant]) -> None:
    """Keeps them."""
    self.kept[name, bytes(signature)] = [each.value() for each in values]

  def restoreProperties(self, name: str,
                        signature: QByteArray) -> List[QVariant]:
    """Gives them."""
    found = self.kept.get((name, bytes(signature)), [])
    return [QVariant(each) for each in found]


@ClassInfo({'RemoteObject Type': 'Clock'})
class Clock(QTimer):
  """A clock that says of what type it is for nodes elsewhere."""


class Mirror(QRemoteObjectReplica):
  """An object of a program that stands for one elsewhere."""


class TestNodesJoined(InFolder, NotedTest):
  """QRemoteObjectNode, its hosts, stores, registry and models."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def place(word: str = 'a') -> QUrl:
    """Gives an address on this machine that nobody else has."""
    return QUrl('local:charon_%s_%d_%d' % (
        word, os.getpid(), time.monotonic_ns() % 10 ** 6))

  def test_over_sockets_of_the_program(self) -> None:
    """Two nodes speak over a connection somebody else has opened."""
    server, near = QTcpServer(), QTcpSocket()
    self.assertTrue(server.listen(HERE))
    near.connectToHost(HERE, server.serverPort())
    self.until(server.hasPendingConnections)
    far = server.nextPendingConnection()
    self.until(near.isOpen)
    host, node, clock = QRemoteObjectHost(), QRemoteObjectNode(), Clock()
    self.assertEqual(host.hostUrl(), QUrl())
    self.assertFalse(host.setHostUrl(QUrl('hay:stack')))
    self.assertEqual(host.lastError(), ERROR.HostUrlInvalid)
    self.assertTrue(host.setHostUrl(
        QUrl('hay:stack'),
        QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration))
    self.assertEqual(host.hostUrl(), QUrl('hay:stack'))
    self.assertTrue(host.enableRemoting(clock, 'clock'))
    plain = QTimer()
    plain.setInterval(700)
    self.assertTrue(host.enableRemoting(plain, 'plain'))
    self.assertEqual([*node.instances('Clock')], [])
    host.addHostSideConnection(far)
    node.addClientSideConnection(near)
    self.until(lambda: [*node.instances('Clock')])
    self.assertEqual([*node.instances('Clock')], ['clock'])
    self.assertEqual([*node.instances('QTimer')], [])
    there = node.acquireDynamic('plain')
    self.until(there.isInitialized)
    self.assertEqual(there.property('interval').value(), 700)
    self.assertTrue(there.isReplicaValid())
    #  It has a node: a second one is not taken.
    other = QRemoteObjectNode()
    there.setNode(other)
    self.assertIs(there.node(), node)
    near.abort()

  def test_named(self) -> None:
    """The name of a node, and of what is inside it."""
    for base in (QRemoteObjectNode, QRemoteObjectHost,
                 QRemoteObjectRegistryHost):
      with self.subTest(base=base.__name__):
        one = self.noting(base, 'setName')()
        one.setName('hay')
        self.assertEqual(one.objectName(), 'hay')
        self.assertNoted(one, 'setName', 'hay')

  def test_comes_later(self) -> None:
    """A node asks again and again until the other one is there."""
    kind, where = self.noting(QRemoteObjectNode, 'timerEvent'), self.place()
    node, clock = kind(), QTimer()
    self.assertTrue(node.connectToNode(where))
    self.until(lambda: len(kind.notes) >= 2)
    self.assertEqual(kind.notes[0], ('timerEvent', ('QTimerEvent',), None))
    host = QRemoteObjectHost(where)
    self.assertTrue(host.enableRemoting(clock, 'clock'))
    there = node.acquireDynamic('clock')
    self.assertTrue(there.waitForSource(30000))
    before = len(kind.notes)
    node.timerEvent(QTimerEvent(12345))
    self.assertEqual(len(kind.notes), before + 1)

  def test_registry(self) -> None:
    """One node knows where all the objects are, and tells the others."""
    where, clock = self.place('registry'), Clock()
    kind = self.noting(QRemoteObjectRegistryHost, 'setRegistryUrl')
    first, told = kind(), []
    first.registryUrlChanged.connect(told.append)
    self.assertTrue(first.setRegistryUrl(where))
    self.assertEqual(told, [where])
    self.assertEqual(first.registryUrl(), where)
    self.assertFalse(first.setRegistryUrl(self.place('second')))
    self.assertEqual(first.lastError(), ERROR.ServerAlreadyCreated)
    #  Two more, one that has an object and one that looks for it.
    owner = QRemoteObjectHost(self.place('owner'), where)
    seeker = QRemoteObjectNode(where)
    self.assertTrue(owner.waitForRegistry(30000))
    self.assertTrue(seeker.waitForRegistry(30000))
    self.assertTrue(owner.enableRemoting(clock, 'clock'))
    QRemoteObjectRegistry.registerMetatypes()
    registry = seeker.registry()
    self.assertIsInstance(registry, QRemoteObjectRegistry)
    self.until(lambda: 'clock' in registry.sourceLocations())
    found = registry.sourceLocations()['clock']
    self.assertEqual((found.typeName, found.hostUrl),
                     ('Clock', owner.hostUrl()))
    there = seeker.acquireDynamic('clock')
    self.assertTrue(there.waitForSource(30000))
    #  It tells again only what it hosts itself: this one has nothing.
    registry.pushToRegistryIfNeeded()
    self.assertEqual([*registry.sourceLocations()], ['clock'])
    registry.initialize()
    self.assertEqual([*registry.sourceLocations()], [])

  def test_host_of_a_registry(self) -> None:
    """Its address as a host is that of the registry."""
    where = self.place()
    one = self.noting(QRemoteObjectRegistryHost, 'setHostUrl', 'hostUrl')()
    self.assertEqual(one.hostUrl(), QUrl())
    schemes = QRemoteObjectHostBase.AllowedSchemas
    self.assertFalse(one.setHostUrl(QUrl('hay:stack'),
                                    schemes.BuiltInSchemasOnly))
    self.assertEqual(one.lastError(), ERROR.HostUrlInvalid)
    self.assertTrue(one.setHostUrl(where))
    self.assertEqual(one.hostUrl(), where)

  def test_who_may_come(self) -> None:
    """Only the same person may open the socket, where it is said so."""
    if os.name == 'nt':
      self.skipTest('a socket of Windows has no file')
    options = QLocalServer.SocketOption
    self.addCleanup(
        QRemoteObjectHost.setLocalServerOptions, options.NoOptions)
    QRemoteObjectHost.setLocalServerOptions(options.UserAccessOption)
    where = self.place()
    host = QRemoteObjectHost(where)
    self.assertEqual(host.hostUrl(), where)
    probe = QLocalServer()
    self.assertTrue(probe.listen(where.path() + '_'))
    self.addCleanup(QLocalServer.removeServer, where.path() + '_')
    path = probe.fullServerName()[:-1]
    self.assertEqual(os.stat(path).st_mode & 0o077, 0)

  def test_kept_by_a_program(self) -> None:
    """A node hands what an object stood at to a store of a program."""
    node, store, told = QRemoteObjectNode(), Store(), []
    self.assertIsNone(node.persistedStore())
    node.persistedStoreChanged.connect(told.append)
    node.setPersistedStore(store)
    self.assertIs(node.persistedStore(), store)
    self.assertEqual(told, [store])
    node.setPersistedStore(store)
    self.assertEqual(len(told), 1)
    self.assertTold(node, 'persistedStoreChanged', store)
    one = Mirror()
    one.initializeNode(node, 'hay')
    self.assertIs(one.node(), node)
    self.assertFalse(one.isReplicaValid())
    values = [QVariant(3), QVariant('needle')]
    one.persistProperties('hay', QByteArray(b'word'), values)
    self.assertEqual(store.kept, {('hay', b'word'): [3, 'needle']})
    found = one.retrieveProperties('hay', QByteArray(b'word'))
    self.assertEqual([each.value() for each in found], [3, 'needle'])
    self.assertEqual(
        [*one.retrieveProperties('hay', QByteArray(b'other'))], [])

  def test_given_a_node(self) -> None:
    """An object of a program that is given its node later, once."""
    node, other = QRemoteObjectNode(), QRemoteObjectNode()
    one = self.noting(Mirror, 'setNode')()
    self.assertIsNone(one.node())
    one.setNode(node)
    self.assertIs(one.node(), node)
    one.setNode(other)
    self.assertIs(one.node(), node)
    self.assertNoted(one, 'setNode', 'QRemoteObjectNode')

  def test_kept_in_a_file(self) -> None:
    """The store Qt has: the settings of the program."""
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
    self.app.setApplicationName('stack')
    kind = self.noting(
        QRemoteObjectSettingsStore, 'saveProperties', 'restoreProperties')
    one, word = kind(), QByteArray(b'word')
    self.assertEqual([*one.restoreProperties('hay', word)], [])
    one.saveProperties('hay', word, [QVariant('needle'), QVariant('pin')])
    self.assertIn(b'needle', self.read('charon/stack.ini'))
    self.assertEqual(
        [each.value() for each in one.restoreProperties('hay', word)],
        ['needle', 'pin'])
    self.assertEqual([*one.restoreProperties('other', word)], [])
    self.assertEqual([note[1][:2] for note in kind.notes], [
        ('hay', b'word'), ('hay', b'word'), ('hay', b'word'),
        ('other', b'word')])

  def test_waited_for(self) -> None:
    """Who watches a call hears of its end with the watcher itself."""
    one = QRemoteObjectPendingCallWatcher(QRemoteObjectPendingCall())
    self.assertTold(one, 'finished', one)

  def tree(self) -> tuple:
    """Gives a model with something below its first row, shared by a host,
    who has chosen what in it, and the model another node has of it."""
    model, first = QStandardItemModel(), QStandardItem('hay')
    first.appendRow(QStandardItem('needle'))
    model.appendRow([first, QStandardItem('straw')])
    model.appendRow([QStandardItem('stack'), QStandardItem('pin')])
    chosen, where = QItemSelectionModel(model), self.place()
    host, node = QRemoteObjectHost(where), QRemoteObjectNode()
    self.assertTrue(host.enableRemoting(
        model, 'tree', [SHOWN.value, EDIT.value], chosen))
    self.assertTrue(node.connectToNode(where))
    there = node.acquireModel('tree', InitialAction.PrefetchData,
                              [SHOWN.value])
    told = []
    there.initialized.connect(lambda: told.append(1))
    self.until(lambda: there.isInitialized() and there.rowCount() == 2)
    self.assertEqual(told, [1])
    self.until(lambda: there.hasData(there.index(1, 1), SHOWN.value))
    self.held = (host, node, model, first)
    return model, chosen, there

  def test_model_elsewhere(self) -> None:
    """What lies below what, in a model of another node."""
    model, _, there = self.tree()
    self.assertEqual({*there.availableRoles()}, {SHOWN.value, EDIT.value})
    self.assertEqual(there.roleNames()[SHOWN.value], b'display')
    self.assertEqual(there.columnCount(), 2)
    first = there.index(0, 0)
    self.assertTrue(there.hasChildren())
    self.assertTrue(there.hasChildren(first))
    self.assertFalse(there.hasChildren(there.index(1, 0)))
    self.until(lambda: there.rowCount(first) == 1)
    below = there.index(0, 0, first)
    self.until(lambda: there.data(below, SHOWN.value).value() == 'needle')
    self.assertEqual(there.parent(below), first)
    self.assertFalse(there.parent(first).isValid())
    self.assertEqual(there.flags(first), model.flags(model.index(0, 0)))
    self.assertEqual(there.flags(QModelIndex()), Qt.ItemFlag.NoItemFlags)
    for role, wanted in ((SHOWN, 'pin'), (Qt.ItemDataRole.UserRole, None)):
      one = QModelRoleData(role)
      there.multiData(there.index(1, 1), QModelRoleDataSpan(one))
      self.assertEqual(one.data().value(), wanted)
    there.setRootCacheSize(50)
    self.assertEqual(there.rootCacheSize(), 50)
    self.assertTold(there, 'initialized')

  def test_model_changed_from_elsewhere(self) -> None:
    """A word set there is set here, and who is chosen here is there."""
    model, chosen, there = self.tree()
    self.assertFalse(there.setData(QModelIndex(), QVariant('x')))
    self.assertTrue(
        there.setData(there.index(1, 0), QVariant('changed'), EDIT.value))
    self.until(lambda: model.item(1, 0).text() == 'changed')
    self.until(lambda: there.data(
        there.index(1, 0), SHOWN.value).value() == 'changed')
    picked = there.selectionModel()
    self.assertIsInstance(picked, QItemSelectionModel)
    chosen.setCurrentIndex(
        model.index(1, 1), QItemSelectionModel.SelectionFlag.Current)
    self.until(lambda: picked.currentIndex().isValid())
    self.assertEqual((picked.currentIndex().row(),
                      picked.currentIndex().column()), (1, 1))
