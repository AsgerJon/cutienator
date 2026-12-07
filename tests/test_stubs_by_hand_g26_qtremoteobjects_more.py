"""
TestStubsByHandG26 tests the stubs of QtRemoteObjects and QtTaskTree
written by hand on 2026-12-06: the callbacks Qt keeps ('proxy',
'reverseProxy', 'registerExternalSchema', 'withTimeout',
'setupStorageHandler'), the list C++ moves in ('setProperties') and the
private getters whose code Qt's library carries under no name ('children',
'body', 'condition', 'iterator'). They run against the real target files.
Where a check stands on a ritual the target files here do not have yet (one
written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import functools
import gc
import sys
import time
from datetime import timedelta
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _keptForQt() -> int:
  """Gives how many functions of Python the functors of QtTaskTree's
  rituals written by hand hold."""
  from cutienator.QtTaskTree import _qt_task_tree__executable_item as ei
  return len(ei.__dict__.get('__kept_for_qt__', ({},))[0])


def _keptForRemoting() -> int:
  """Gives how many functions of Python the functors of QtRemoteObjects'
  rituals written by hand hold."""
  from cutienator.QtRemoteObjects import _q_remote_object_node as node
  return len(node.__dict__.get('__kept_for_remoting__', ({},))[0])


def _removeLater(qObject: Any) -> None:
  """Has Qt remove a QObject now, as its 'deleteLater' at a loop."""
  from cutienator.QtCore import QCoreApplication, QEvent
  qObject.deleteLater()
  QCoreApplication.sendPostedEvents(
      None, QEvent.Type.DeferredDelete.value)
  gc.collect()


def _clearQuitMark() -> None:
  """Clears the mark 'Rituals.keepException' leaves in Qt by its
  'QCoreApplication::exit' when a loop ran as the exception was kept,
  which ends every loop started later at once, until the application's
  own loop has run: a moment of it, so the tests after run their loops."""
  from cutienator.QtCore import QCoreApplication, QTimer
  QTimer.singleShot(0, QCoreApplication.quit)
  QCoreApplication.exec()


def _orSkipAll(test: Callable) -> Callable:
  """Runs a test, skipping it where it stands on a ritual the target
  files here do not have: neither QtTaskTree nor QtRemoteObjects may be
  in the Qt of this machine, and every ritual of a part not installed
  raises 'NotImplementedError'."""

  @functools.wraps(test)
  def run(self: TestStubsByHandG26) -> None:
    """Runs the test, or skips it."""
    self._orSkip(lambda: test(self))

  return run


class TestStubsByHandG26(BaseTest):
  """The stubs of group g26, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  #  The private getters

  @_orSkipAll
  def test_conditions(self) -> None:
    """If.condition and ElseIf.condition give a copy of the item."""
    from cutienator.QtTaskTree import QtTaskTree
    item = QtTaskTree.QSyncTask(lambda: True)
    got = self._orSkip(lambda: QtTaskTree.If(item).condition())
    self.assertIsInstance(got, QtTaskTree.ExecutableItem)
    got = QtTaskTree.ElseIf(item).condition()
    self.assertIsInstance(got, QtTaskTree.ExecutableItem)
    done = QtTaskTree.QTaskTree.runBlocking(got.withLog('g26'))
    self.assertEqual(done, QtTaskTree.DoneWith.Success)

  @_orSkipAll
  def test_for_iterator(self) -> None:
    """For.iterator gives a copy Python owns, which For takes back."""
    from cutienator.QtTaskTree import QtTaskTree
    found = self._orSkip(lambda: QtTaskTree.For(5).iterator())
    self.assertIsInstance(found, QtTaskTree.Iterator)
    again = QtTaskTree.For(found).iterator()
    self.assertIsInstance(again, QtTaskTree.Iterator)
    del found, again
    gc.collect()

  @_orSkipAll
  def test_do_else_then(self) -> None:
    """Do.children, Else.body and Then.body, on objects made by Qt's
    constructors from an empty list (24 bytes of zero, as Qt 6 lays out
    an empty QList): Python has no list of GroupItem to make one of."""
    from cutienator.QtTaskTree import QtTaskTree
    from cutienator.occult import Rituals
    empty = (ctypes.c_char * 24)()
    made = {
        'Do': 'ritual_ZN10QtTaskTree2DoC1ERK5QListINS_9GroupItemEE',
        'Else': 'ritual_ZN10QtTaskTree4ElseC1ERK5QListINS_9GroupItemEE',
        'Then': 'ritual_ZN10QtTaskTree4ThenC1ERK5QListINS_9GroupItemEE',
    }
    for name, giving in (('Do', 'children'), ('Else', 'body'),
                         ('Then', 'body')):
      cls = getattr(QtTaskTree, name)
      address = Rituals.callFrom(
          'QtTaskTree', made[name], ctypes.addressof(empty))
      part = self._orSkip(lambda: getattr(cls._cuteAnew(address), giving)())
      self.assertIsInstance(part, QtTaskTree.GroupItem)
      if name != 'Do':
        self.assertIsInstance(part, QtTaskTree.Group)
        self.assertEqual(QtTaskTree.QTaskTree.runBlocking(part),
                         QtTaskTree.DoneWith.Success)

  #  withTimeout

  @_orSkipAll
  def test_with_timeout(self) -> None:
    """The handler is called once the time runs out, not before, and is
    let go with the last copy of the group."""
    from cutienator.QtCore import QTimer
    from cutienator.QtTaskTree import QtTaskTree
    calls = []
    timer = QTimer()
    waiting = QtTaskTree.QSyncTask(lambda: True).withAccept(
        lambda: timer.timeout)
    recipe = self._orSkip(lambda: waiting.withTimeout(
        timedelta(milliseconds=20), lambda: calls.append('t')))
    held = _keptForQt()
    self.assertEqual(QtTaskTree.QTaskTree.runBlocking(recipe),
                     QtTaskTree.DoneWith.Error)
    self.assertEqual(calls, ['t'])
    quick = waiting.withTimeout(timedelta(seconds=5), None)
    self.assertIsInstance(quick, QtTaskTree.Group)
    plain = waiting.withTimeout(timedelta(milliseconds=10))
    self.assertEqual(QtTaskTree.QTaskTree.runBlocking(plain),
                     QtTaskTree.DoneWith.Error)
    self.assertEqual(_keptForQt(), held)
    del recipe
    gc.collect()
    self.assertEqual(_keptForQt(), held - 1)

  @_orSkipAll
  def test_with_timeout_raising(self) -> None:
    """What the handler raises is raised where Python was."""
    from cutienator.QtCore import QTimer
    from cutienator.QtTaskTree import QtTaskTree
    timer = QTimer()
    waiting = QtTaskTree.QSyncTask(lambda: True).withAccept(
        lambda: timer.timeout)

    def boom() -> None:
      """Raises."""
      raise KeyError('from the handler')

    recipe = self._orSkip(
        lambda: waiting.withTimeout(timedelta(milliseconds=10), boom))
    self.addCleanup(_clearQuitMark)
    with self.assertRaises(KeyError):
      QtTaskTree.QTaskTree.runBlocking(recipe)

  @_orSkipAll
  def test_with_timeout_refused(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtTaskTree import QtTaskTree
    item = QtTaskTree.QSyncTask(lambda: True)
    with self.assertRaises(ValueError):
      item.withTimeout(timedelta(microseconds=1500))
    with self.assertRaises(TypeError):
      item.withTimeout(5)
    with self.assertRaises(TypeError):
      item.withTimeout(timedelta(seconds=1), lambda x: None)
    with self.assertRaises(TypeError):
      item.withTimeout(timedelta(seconds=1), 5)

  #  setupStorageHandler

  @_orSkipAll
  def test_setup_storage_handler_refused(self) -> None:
    """No StorageBase can be made in Python yet; what is no StorageBase
    is refused before C++."""
    from cutienator.QtTaskTree import QtTaskTree
    tree = QtTaskTree.QTaskTree()
    with self.assertRaises(TypeError):
      tree.setupStorageHandler(5, None, None)
    with self.assertRaises(TypeError):
      tree.setupStorageHandler(object(), lambda: None, None)

  @_orSkipAll
  def test_setup_storage_handler_kept(self) -> None:
    """Each handler is held while the tree keeps it and let go when it
    is replaced or the tree goes. The storage is one of 8 bytes of zero,
    a StorageBase with no data: Python has no way yet to make one, and
    the tree only compares and copies it here."""
    from cutienator.QtTaskTree import QtTaskTree
    zero = (ctypes.c_char * 8)()
    storage = QtTaskTree.StorageBase._cuteAnew(ctypes.addressof(zero))
    tree = QtTaskTree.QTaskTree()
    held = _keptForQt()
    first = lambda address: None
    self._orSkip(lambda: tree.setupStorageHandler(storage, first, None))
    self.assertEqual(_keptForQt(), held + 1)
    tree.setupStorageHandler(storage, None, lambda address: None)
    self.assertEqual(_keptForQt(), held + 2)
    tree.setupStorageHandler(storage, lambda address: None, None)
    self.assertEqual(_keptForQt(), held + 2)
    from cutienator.QtTaskTree import _qt_task_tree__executable_item as ei
    kept = [each for each, _ in ei.__dict__['__kept_for_qt__'][0].values()]
    self.assertNotIn(first, kept)
    tree.setupStorageHandler(storage, None, None)
    self.assertEqual(_keptForQt(), held + 2)
    _removeLater(tree)
    self.assertEqual(_keptForQt(), held)

  #  registerExternalSchema

  @_orSkipAll
  def test_register_external_schema(self) -> None:
    """Qt calls the handler with the URL in the place of connecting, and
    lets go of it with the node or for another handler of the schema."""
    from cutienator.QtCore import QUrl
    from cutienator.QtRemoteObjects import QRemoteObjectNode
    seen = []
    node = QRemoteObjectNode()
    held = _keptForRemoting()
    self._orSkip(lambda: node.registerExternalSchema(
        'cutie', lambda url: seen.append(url)))
    self.assertEqual(_keptForRemoting(), held + 1)
    self.assertTrue(node.connectToNode(QUrl('cutie://somewhere:5')))
    self.assertEqual([url.toString() for url in seen],
                     ['cutie://somewhere:5'])
    node.registerExternalSchema('cutie', lambda url: None)
    self.assertEqual(_keptForRemoting(), held + 1)
    node.registerExternalSchema('other', lambda url: 1 / 0)
    with self.assertRaises(ZeroDivisionError):
      node.connectToNode(QUrl('other://x'))
    _removeLater(node)
    self.assertEqual(_keptForRemoting(), held)

  @_orSkipAll
  def test_register_external_schema_refused(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtRemoteObjects import QRemoteObjectNode
    node = QRemoteObjectNode()
    with self.assertRaises(TypeError):
      node.registerExternalSchema(5, lambda url: None)
    with self.assertRaises(TypeError):
      node.registerExternalSchema('x', lambda a, b: None)
    with self.assertRaises(TypeError):
      node.registerExternalSchema('x', None)

  #  proxy and reverseProxy

  @_orSkipAll
  def test_proxy(self) -> None:
    """The filter is asked about the object of the registry, held while
    the proxy lives, and let go where Qt refuses or the node goes."""
    from cutienator.QtCore import QCoreApplication, QObject, QUrl
    from cutienator.QtRemoteObjects import (QRemoteObjectHost,
                                            QRemoteObjectRegistryHost)
    asked = []
    registry = QRemoteObjectRegistryHost(QUrl('local:g26t_registry'))
    source = QRemoteObjectHost(
        QUrl('local:g26t_source'), QUrl('local:g26t_registry'))
    thing = QObject()
    source.enableRemoting(thing, 'G26Thing')
    host = QRemoteObjectHost(QUrl('local:g26t_proxy'))
    held = _keptForRemoting()

    def nameFilter(name: str, typeName: str) -> bool:
      """Notes what Qt asks about, and forwards everything."""
      asked.append(name)
      return True

    self.assertTrue(self._orSkip(lambda: host.proxy(
        QUrl('local:g26t_registry'), QUrl(), nameFilter)))
    self.assertEqual(_keptForRemoting(), held + 1)
    start = time.monotonic()
    while 'G26Thing' not in asked and time.monotonic() - start < 3:
      QCoreApplication.processEvents()
      time.sleep(0.01)
    self.assertIn('G26Thing', asked)
    self.assertFalse(host.proxy(
        QUrl('local:g26t_registry'), QUrl(), nameFilter))
    self.assertEqual(_keptForRemoting(), held + 1)
    other = QRemoteObjectHost(QUrl('local:g26t_other'))
    self.assertFalse(other.proxy(QUrl('bogus:x'), QUrl(), nameFilter))
    self.assertFalse(other.reverseProxy(nameFilter))
    self.assertFalse(other.reverseProxy())
    self.assertEqual(_keptForRemoting(), held + 1)
    _removeLater(host)
    self.assertEqual(_keptForRemoting(), held)
    for each in (other, source, registry):
      _removeLater(each)

  @_orSkipAll
  def test_proxy_refused(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtCore import QUrl
    from cutienator.QtRemoteObjects import QRemoteObjectHost
    host = QRemoteObjectHost(QUrl('local:g26t_refused'))
    with self.assertRaises(TypeError):
      host.proxy(QUrl('local:a'), QUrl(), None)
    with self.assertRaises(TypeError):
      host.proxy(QUrl('local:a'), QUrl(), lambda name: True)
    with self.assertRaises(TypeError):
      host.reverseProxy(lambda a, b, c: True)
    _removeLater(host)

  #  setProperties

  @_orSkipAll
  def test_set_properties(self) -> None:
    """Qt is handed a copy; the list of Python stays as it was."""
    from cutienator.QtCore import QList, QVariant
    from cutienator.QtRemoteObjects import QRemoteObjectReplica
    replica = QRemoteObjectReplica()
    values = QList[QVariant]([QVariant(7), QVariant('seven')])
    self._orSkip(lambda: replica.setProperties(values))
    self.assertEqual(replica.propAsVariant(0).value(), 7)
    self.assertEqual(replica.propAsVariant(1).value(), 'seven')
    self.assertEqual(len(values), 2)
    second = QRemoteObjectReplica()
    second.setProperties([QVariant(1.5)])
    self.assertEqual(second.propAsVariant(0).value(), 1.5)
    withNode = QRemoteObjectReplica(
        QRemoteObjectReplica.ConstructorType.ConstructWithNode)
    with self.assertRaises(RuntimeError):
      withNode.setProperties([QVariant(1)])
