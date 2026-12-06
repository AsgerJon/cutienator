"""
TestFunctionTemplatesRest3DRemote tests the templates of Qt3DCore and
QtRemoteObjects written by hand on 2026-12-06: 'functor_cast',
'componentsOfType', 'registerBackendType' of Qt3DCore, and 'acquire' and
the two 'registerType' of QtRemoteObjects. The type is an argument after
the others, as 'componentsOfType<Qt3DCore::QTransform>()' is
'componentsOfType(Qt3DCore.QTransform)'. They run against the real target
files. Where a check stands on a ritual the target files here do not have
(one written by hand on 2026-12-06, or a part of Qt not installed here),
it is skipped, saying so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict


#  What the tests hold until the process ends; see
#  'test_register_backend_type_called_by_qt'.
_KEPT = []


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _functorClasses() -> Any:
  """Gives three classes of functor of a program: F, G built on F with an
  'id' of its own, and H built on F with none."""
  from cutienator.Qt3DCore import Qt3DCore

  class F(Qt3DCore.QAbstractFunctor):
    """A functor whose class has a number of its own."""

    def id(self) -> int:
      """The number of F, as QT3D_FUNCTOR(F)."""
      return id(F)

  class G(F):
    """Another class of functor, built on F."""

    def id(self) -> int:
      """The number of G, as QT3D_FUNCTOR(G)."""
      return id(G)

  class H(F):
    """A class built on F that writes no 'id': a functor of F still."""

  return F, G, H


def _mapperClasses() -> Any:
  """Gives a class of mapper of a program, which notes each call Qt makes
  on it in 'calls', and one built on it whose 'create' raises."""
  from cutienator.Qt3DCore import Qt3DCore

  class Mapper(Qt3DCore.QBackendNodeMapper):
    """Notes the calls, and makes no backend node."""

    calls = []

    @overload(Qt3DCore.QNodeId)
    def create(self, id: Any) -> Any:
      """Notes the call."""
      Mapper.calls.append(('create', id.id()))
      return None

    @overload(Qt3DCore.QNodeId)
    def get(self, id: Any) -> Any:
      """Notes the call."""
      Mapper.calls.append(('get', id.id()))
      return None

    @overload(Qt3DCore.QNodeId)
    def destroy(self, id: Any) -> None:
      """Notes the call."""
      Mapper.calls.append(('destroy', id.id()))

  class Raising(Mapper):
    """Raises where Qt asks for a backend node."""

    @overload(Qt3DCore.QNodeId)
    def create(self, id: Any) -> Any:
      """Raises."""
      raise ValueError('no backend node today')

  return Mapper, Raising


def _ioClasses() -> Any:
  """Gives a class of server and one of client device of a program, a
  client device whose making raises, and one leaving abstract methods
  unwritten. 'log' notes what Qt asks of them."""
  from cutienator.QtCore import QObject, QUrl
  from cutienator.QtNetwork import QAbstractSocket
  from cutienator.QtRemoteObjects import (QConnectionAbstractServer,
                                          QtROClientIoDevice)
  log = []

  class Server(QConnectionAbstractServer):
    """A server that is always listening and never connected to."""

    def hasPendingConnections(self) -> bool:
      """None waits."""
      return False

    def address(self) -> Any:
      """The address it listens at."""
      return QUrl('cute://here')

    @overload(QUrl)
    def listen(self, address: Any) -> bool:
      """Notes the address."""
      log.append(('listen', address.toString()))
      return True

    def serverError(self) -> Any:
      """No error to tell of."""
      return QAbstractSocket.SocketError.UnknownSocketError

    def close(self) -> None:
      """Notes the call."""
      log.append(('close',))

    def configureNewConnection(self) -> Any:
      """No connection."""
      return None

  class Client(QtROClientIoDevice):
    """A client device that notes what Qt asks of it."""

    def connectToServer(self) -> None:
      """Notes the address."""
      log.append(('connectToServer', self.url().toString()))

    def doDisconnectFromServer(self) -> None:
      """Notes the call."""
      log.append(('doDisconnect',))

    def connection(self) -> Any:
      """No connection."""
      return None

    def deviceType(self) -> str:
      """The type of device."""
      return 'cute'

    def doClose(self) -> None:
      """Notes the call."""
      log.append(('doClose',))

  class Raising(Client):
    """A client device whose making raises."""

    @overload()
    @overload(QObject)
    @overload(type(None))
    def __init__(self, parent: Any = None) -> None:
      """Raises."""
      raise ValueError('no device today')

  class Half(QtROClientIoDevice):
    """A client device leaving abstract methods unwritten."""

    def connectToServer(self) -> None:
      """Does nothing."""

  return Server, Client, Raising, Half, log


class TestFunctionTemplatesRest3DRemote(BaseTest):
  """The templates of Qt3DCore and QtRemoteObjects."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('stands on a ritual the target files here do not '
                    'have: %s' % str(missing)[:160])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt3DCore.QAbstractFunctor.functor_cast
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_functor_cast(self) -> None:
    """A functor is given back where its 'id' is that of the class, as
    Qt compares the numbers; else None."""
    F, G, H = _functorClasses()
    f, g, h = F(), G(), H()
    self.assertIs(f.functor_cast(f, F), f)
    self.assertIs(f.functor_cast(g, G), g)
    self.assertIs(f.functor_cast(h, F), h)
    self.assertIsNone(f.functor_cast(g, F))
    self.assertIsNone(f.functor_cast(f, G))
    from cutienator.Qt3DCore import Qt3DCore
    #  QAbstractFunctor writes no 'id': no functor is of it alone.
    self.assertIsNone(f.functor_cast(f, Qt3DCore.QAbstractFunctor))

  def test_functor_cast_refusals(self) -> None:
    """A class not built on QAbstractFunctor, and no functor."""
    F, _, _ = _functorClasses()
    f = F()
    with self.assertRaises(TypeError):
      f.functor_cast(f, int)
    with self.assertRaises(TypeError):
      f.functor_cast(3, F)
    with self.assertRaises(TypeError):
      f.functor_cast(None, F)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt3DCore.QEntity.componentsOfType
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_components_of_type(self) -> None:
    """The components of a class or built on it, in Qt's order; a class
    of a program by 'isinstance'."""
    from cutienator.QtCore import QObject
    from cutienator.Qt3DCore import Qt3DCore
    entity = self._orSkip(lambda: Qt3DCore.QEntity())

    class MyTransform(Qt3DCore.QTransform):
      """A class of a program."""

    first = Qt3DCore.QTransform()
    mine = MyTransform()
    entity.addComponent(first)
    entity.addComponent(mine)
    found = entity.componentsOfType(Qt3DCore.QTransform)
    self.assertEqual(len(found), 2)
    self.assertIs(found[0], first)
    self.assertIs(found[1], mine)
    self.assertEqual(entity.componentsOfType(MyTransform), [mine])
    self.assertEqual(len(entity.componentsOfType(QObject)), 2)
    self.assertEqual(entity.componentsOfType(Qt3DCore.QEntity), [])
    with self.assertRaises(TypeError):
      entity.componentsOfType(int)
    del entity

  def test_components_of_type_made_by_cpp(self) -> None:
    """Components C++ made, which Python has as QComponent, are given as
    objects of the class asked for."""
    try:
      from cutienator.Qt3DExtras import Qt3DExtras
      from cutienator.Qt3DRender import Qt3DRender
    except ImportError as missing:
      self.skipTest('Qt3DExtras: %s' % missing)
    sky = self._orSkip(lambda: Qt3DExtras.QSkyboxEntity())
    found = sky.componentsOfType(Qt3DRender.QMaterial)
    self.assertEqual(len(found), 1)
    self.assertIsInstance(found[0], Qt3DRender.QMaterial)
    self.assertEqual(found[0].metaObject().className(),
                     'Qt3DRender::QMaterial')
    from cutienator.Qt3DCore import Qt3DCore
    self.assertEqual(sky.componentsOfType(Qt3DCore.QTransform), [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt3DCore.QAbstractAspect.registerBackendType
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _heldMappers() -> Dict[int, int]:
    """The mappers QAbstractAspect holds, each with its count."""
    from cutienator.Qt3DCore import Qt3DCore
    held = vars(Qt3DCore.QAbstractAspect).get(
        '__backend_node_mappers__', dict())
    return dict((key, entry[1]) for key, entry in held.items())

  def test_register_backend_type_holds_and_lets_go(self) -> None:
    """Python holds the mapper for as long as Qt holds it, and lets go
    when Qt does: registered anew, unregistered."""
    from cutienator.QtCore import QMetaObject
    from cutienator.Qt3DCore import Qt3DCore
    Mapper, _ = _mapperClasses()
    aspect = self._orSkip(lambda: Qt3DCore.QAbstractAspect())
    first = Mapper()
    firstRef = weakref.ref(first)
    self._orSkip(lambda: aspect.registerBackendType(
        first, Qt3DCore.QTransform))
    del first
    gc.collect()
    self.assertIsNotNone(firstRef())
    second = Mapper()
    secondRef = weakref.ref(second)
    aspect.registerBackendType(second, Qt3DCore.QTransform)
    gc.collect()
    self.assertIsNone(firstRef())
    aspect.registerBackendType(second, Qt3DCore.QEntity)
    address = second.uglySide.getAddress()
    self.assertEqual(self._heldMappers()[address], 2)
    entityMeta = QMetaObject.staticMetaObject(Qt3DCore.QEntity)
    aspect.registerBackendType(entityMeta, None)
    self.assertEqual(self._heldMappers()[address], 1)
    aspect.unregisterBackendType(
        QMetaObject.staticMetaObject(Qt3DCore.QTransform))
    del second
    gc.collect()
    self.assertIsNone(secondRef())
    self.assertNotIn(address, self._heldMappers())

  def test_register_backend_type_refusals(self) -> None:
    """A class Qt has no meta-object of, a mapper whose class writes
    no abstract method, and what is no mapper."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.Qt3DCore import Qt3DCore
    Mapper, _ = _mapperClasses()
    aspect = self._orSkip(lambda: Qt3DCore.QAbstractAspect())
    before = self._heldMappers()
    with self.assertRaises(TypeError):
      aspect.registerBackendType(Mapper(), int)
    with self.assertRaises(MissingImplementation):
      self._orSkip(lambda: aspect.registerBackendType(
          Qt3DCore.QBackendNodeMapper(), Qt3DCore.QTransform))
    with self.assertRaises(TypeError):
      aspect.registerBackendType('mapper', Qt3DCore.QTransform)
    self._orSkip(lambda: aspect.registerBackendType(
        None, Qt3DCore.QTransform))
    self.assertEqual(self._heldMappers(), before)

  def test_register_backend_type_called_by_qt(self) -> None:
    """An aspect engine asks the mapper for the backend node of each
    node of the class; what the mapper raises is raised where Python
    was."""
    from cutienator.Qt3DCore import Qt3DCore
    Mapper, Raising = _mapperClasses()
    aspect = self._orSkip(lambda: Qt3DCore.QAbstractAspect())
    self._orSkip(lambda: aspect.registerBackendType(
        Mapper(), Qt3DCore.QTransform))
    engine = Qt3DCore.QAspectEngine()
    engine.registerAspect(aspect)
    root = Qt3DCore.QEntity()
    transform = Qt3DCore.QTransform()
    root.addComponent(transform)
    del Mapper.calls[:]
    engine.setRootEntity(root)
    number = transform.id().id()
    self.assertIn(('get', number), Mapper.calls)
    self.assertIn(('create', number), Mapper.calls)
    other = Qt3DCore.QAbstractAspect()
    other.registerBackendType(Raising(), Qt3DCore.QEntity)
    otherEngine = Qt3DCore.QAspectEngine()
    otherEngine.registerAspect(other)
    otherRoot = Qt3DCore.QEntity()
    with self.assertRaises(ValueError):
      otherEngine.setRootEntity(otherRoot)
    #  An aspect engine with a root entity that Python lets go of while
    #  the program runs ends the process as Qt removes them, with or
    #  without a mapper (Qt removes the root after the engine's scene).
    #  So they are held to the end, as a program holds its engine.
    _KEPT.extend((engine, root, transform, otherEngine, otherRoot))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRemoteObjectNode.acquire
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_acquire(self) -> None:
    """A new replica of the class, from the node and the name, the name
    left out as Qt fills it in."""
    from cutienator.QtRemoteObjects import (QRemoteObjectDynamicReplica,
                                            QRemoteObjectNode,
                                            QRemoteObjectRegistry)
    node = self._orSkip(lambda: QRemoteObjectNode())
    self._orSkip(lambda: node.uglySide)
    registry = node.acquire(QRemoteObjectRegistry)
    self.assertIsInstance(registry, QRemoteObjectRegistry)
    replica = node.acquire('cute', QRemoteObjectDynamicReplica)
    self.assertIsInstance(replica, QRemoteObjectDynamicReplica)
    self.assertIs(replica.node(), node)

  def test_acquire_refusals(self) -> None:
    """A class not built on QRemoteObjectReplica, and one that cannot be
    made from a node and a name."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtRemoteObjects import (QRemoteObjectNode,
                                            QRemoteObjectReplica)
    node = self._orSkip(lambda: QRemoteObjectNode())
    with self.assertRaises(TypeError):
      node.acquire('cute', int)
    with self.assertRaises(DispatchException):
      self._orSkip(lambda: node.acquire('cute', QRemoteObjectReplica))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtROServerFactory.registerType and QtROClientFactory.registerType
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_register_type(self) -> None:
    """Qt makes a server and a client device of the classes for an
    address of the scheme, with the parent, and takes them over."""
    from cutienator.QtCore import QObject, QUrl
    from cutienator.QtRemoteObjects import (QtROClientFactory,
                                            QtROServerFactory)
    Server, Client, _, _, log = _ioClasses()
    servers = self._orSkip(lambda: QtROServerFactory.instance())
    clients = QtROClientFactory.instance()
    self.assertFalse(servers.isValid(QUrl('cutea://x')))
    self._orSkip(lambda: servers.registerType('cutea', Server))
    clients.registerType('cutea', Client)
    self.assertTrue(servers.isValid(QUrl('cutea://x')))
    self.assertTrue(clients.isValid(QUrl('cutea://x')))
    parent = QObject()
    server = servers.create(QUrl('cutea://x'), parent)
    self.assertIsInstance(server, Server)
    self.assertIs(server.parent(), parent)
    self.assertIsNone(servers.create(QUrl('cutea://x')).parent())
    device = clients.create(QUrl('cutea://there:5'), parent)
    self.assertIsInstance(device, Client)
    self.assertEqual(device.url().toString(), 'cutea://there:5')
    from cutienator.QtRemoteObjects import QRemoteObjectNode
    node = QRemoteObjectNode()
    del log[:]
    self.assertTrue(node.connectToNode(QUrl('cutea://server:1')))
    self.assertIn(('connectToServer', 'cutea://server:1'), log)

  def test_register_type_raising(self) -> None:
    """What making a device raises is raised where Python was, and the
    factory goes on working."""
    from cutienator.QtCore import QUrl
    from cutienator.QtRemoteObjects import QtROClientFactory
    _, Client, Raising, _, _ = _ioClasses()
    clients = self._orSkip(lambda: QtROClientFactory.instance())
    self._orSkip(lambda: clients.registerType('cuteb', Raising))
    clients.registerType('cutec', Client)
    with self.assertRaises(ValueError):
      clients.create(QUrl('cuteb://x'))
    self.assertIsInstance(clients.create(QUrl('cutec://x')), Client)

  def test_register_type_copy(self) -> None:
    """A copy of a factory has its own table."""
    from cutienator.QtCore import QUrl
    from cutienator.QtRemoteObjects import QtROServerFactory
    Server, _, _, _, _ = _ioClasses()
    servers = self._orSkip(lambda: QtROServerFactory.instance())
    copy = QtROServerFactory(servers)
    self._orSkip(lambda: copy.registerType('cuted', Server))
    self.assertTrue(copy.isValid(QUrl('cuted://x')))
    self.assertFalse(servers.isValid(QUrl('cuted://x')))

  def test_register_type_refusals(self) -> None:
    """What is no class of the right kind, or leaves abstract methods
    unwritten, is refused before Qt."""
    from worktoy.waitaminute.dispatch import DispatchException
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtCore import QUrl
    from cutienator.QtRemoteObjects import (QConnectionAbstractServer,
                                            QtROClientFactory,
                                            QtROServerFactory)
    _, Client, _, Half, _ = _ioClasses()
    servers = self._orSkip(lambda: QtROServerFactory.instance())
    clients = QtROClientFactory.instance()
    with self.assertRaises(TypeError):
      servers.registerType('cutee', int)
    with self.assertRaises(TypeError):
      servers.registerType('cutee', Client)
    with self.assertRaises(MissingImplementation):
      servers.registerType('cutee', QConnectionAbstractServer)
    with self.assertRaises(MissingImplementation):
      clients.registerType('cutee', Half)
    from cutienator.QtNetwork import QAbstractSocket

    class NoListen(QConnectionAbstractServer):
      """Writes every abstract method but 'listen', one of '@overload',
      which worktoy's record of what is missing leaves out."""

      def hasPendingConnections(self) -> bool:
        """None waits."""
        return False

      def address(self) -> Any:
        """The address it listens at."""
        return QUrl('cute://here')

      def serverError(self) -> Any:
        """No error to tell of."""
        return QAbstractSocket.SocketError.UnknownSocketError

      def close(self) -> None:
        """Nothing to close."""

      def configureNewConnection(self) -> Any:
        """No connection."""
        return None

    with self.assertRaises(MissingImplementation):
      servers.registerType('cutee', NoListen)
    with self.assertRaises(DispatchException):
      clients.registerType(Client)
    self.assertFalse(servers.isValid(QUrl('cutee://x')))
    self.assertFalse(clients.isValid(QUrl('cutee://x')))
