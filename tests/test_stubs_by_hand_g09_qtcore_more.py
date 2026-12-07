"""
TestStubsByHandG09QtCoreMore tests the stubs of QtCore and QtCore5Compat
written by hand on 2026-12-06: the constructors of the iterators of Qt's
iterables taking another iterator moved in, 'QNativeIpcKey.move_internal',
'QThread.createThreadImpl' and 'QXmlEntityResolver.resolveEntity'. Where
C++ moves a value in, Python hands Qt a copy and keeps its own as it was.
They run against the real target files. Where a check stands on a ritual
the target files here do not have yet (one written by hand on
2026-12-06), or on a target file that cannot be loaded here, it is
skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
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


class TestStubsByHandG09QtCoreMore(BaseTest):
  """Values moved in, and a pointer Qt writes, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet, or on a target file
    that cannot be loaded here."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])
    except OSError as unloaded:
      self.skipTest('the target file cannot be loaded here: %s'
                    % str(unloaded)[:120])

  def _remove(self, gone: Any) -> None:
    """Has Qt remove a QObject now, as 'delete' of C++ does."""
    from cutienator.QtCore import QCoreApplication, QEvent
    gone.deleteLater()
    QCoreApplication.sendPostedEvents(
        gone, QEvent.Type.DeferredDelete.value)

  @staticmethod
  def _map() -> Any:
    """Gives a QMap of text to text with two entries."""
    from cutienator.QtCore import QMap
    mapped = QMap[str, str]()
    mapped.insert('a', 'one')
    mapped.insert('b', 'two')
    return mapped

  @staticmethod
  def _list() -> Any:
    """Gives a QList of int holding 3, 4, 5."""
    from cutienator.QtCore import QList
    numbers = QList[int]()
    for number in (3, 4, 5):
      numbers.append(number)
    return numbers

  @staticmethod
  def _constValue(iterator: Any) -> Any:
    """Gives what a QSequentialConstIterator stands at, by the ritual of
    its 'operator*', which Python has no name for."""
    from cutienator.QtCore import QVariant
    from cutienator.occult import Rituals
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZNK24QSequentialConstIteratordeEv',
        iterator.uglySide.getAddress())
    return QVariant._cuteOwning(address).value()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Iterators moved in   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_associative_iterator_of_an_iterator(self) -> None:
    """A copy of either class of iterator Qt builds on
    QIterator<QMetaAssociation>; the iterator given stays as it was."""
    from cutienator.QtCore import (QAssociativeIterable,
                                   QAssociativeIterator, QMap,
                                   QMetaAssociation, QMetaType,
                                   QtMetaContainerPrivate)
    mapped = self._map()
    meta = QMetaAssociation.fromContainer(QMap[str, str])
    metaType = QMetaType.fromType(QMap[str, str])
    iterable = QAssociativeIterable(
        meta, metaType, mapped.uglySide.getAddress())
    given = iterable.mutableBegin()
    made = self._orSkip(lambda: QAssociativeIterator(given))
    self.assertIsInstance(made, QAssociativeIterator)
    self.assertEqual(made.key().value(), 'a')
    self.assertEqual(given.key().value(), 'a')
    self.assertNotEqual(
        made.uglySide.getAddress(), given.uglySide.getAddress())
    association = QtMetaContainerPrivate.Association(
        meta, metaType, mapped.uglySide.getAddress())
    metaGiven = association.mutableBegin()
    fromMeta = QAssociativeIterator(metaGiven)
    self.assertEqual(fromMeta.key().value(), 'a')
    self.assertEqual(metaGiven.key().value(), 'a')
    del made, fromMeta
    self.assertEqual(given.key().value(), 'a')

  def test_an_association_let_go_of_before_its_iterators(self) -> None:
    """The C++ Association its iterators stand on is removed after them,
    also when its Ugly goes first, as Python's collector may have it in
    a cycle: here its watch is run first, by hand, and its C++ object
    stays until both iterators are removed."""
    import gc
    from unittest import mock
    from cutienator.occult import Rituals
    from cutienator.QtCore import (QAssociativeIterator, QMap,
                                   QMetaAssociation, QMetaType,
                                   QtMetaContainerPrivate)
    removing = (
        'ritual_ZN22QtMetaContainerPrivate11AssociationD1Ev',
        'ritual_drop_QtMetaContainerPrivate_Association__QtMetaContainer'
        'Private_Association_Iterator',
        'ritual_ZN20QAssociativeIteratorD1Ev',
    )
    mapped = self._map()
    #  What earlier tests left to the collector goes first, so that only
    #  the removals of this test are seen.
    gc.collect()
    with mock.patch.object(
        Rituals, 'callFrom', wraps=Rituals.callFrom) as callFrom:
      association = QtMetaContainerPrivate.Association(
          QMetaAssociation.fromContainer(QMap[str, str]),
          QMetaType.fromType(QMap[str, str]), mapped.uglySide.getAddress())
      given = association.mutableBegin()
      made = QAssociativeIterator(given)
      self.assertEqual(given.__stands_on__, (association,))
      self.assertEqual(made.__stands_on__, (association,))
      association.uglySide.__delete_watch__()
      self.assertEqual(made.key().value(), 'a')
      self.assertEqual(given.key().value(), 'a')
      del made, given, association
      gc.collect()
      removed = [call[0][1] for call in callFrom.call_args_list
                 if call[0][1] in removing]
    self.assertEqual(sorted(removed), sorted(removing))
    self.assertEqual(removed[-1], removing[0])

  def test_associative_iterator_refusals(self) -> None:
    """Nothing but an iterator built on QIterator<QMetaAssociation>."""
    from cutienator.QtCore import (QAssociativeIterable,
                                   QAssociativeIterator, QMap,
                                   QMetaAssociation, QMetaType)
    mapped = self._map()
    iterable = QAssociativeIterable(
        QMetaAssociation.fromContainer(QMap[str, str]),
        QMetaType.fromType(QMap[str, str]), mapped.uglySide.getAddress())
    for wrong in (None, 5, 'a', iterable, iterable.constBegin()):
      with self.assertRaises(TypeException):
        QAssociativeIterator(wrong)
    with self.assertRaises(TypeError):
      QAssociativeIterator()

  def test_sequential_iterators_of_an_iterator(self) -> None:
    """A copy of either class of iterator Qt builds on QIterator and on
    QConstIterator of QMetaSequence; the one given stays as it was."""
    from cutienator.QtCore import (QList, QMetaSequence, QMetaType,
                                   QSequentialConstIterator,
                                   QSequentialIterable,
                                   QSequentialIterator,
                                   QtMetaContainerPrivate)
    numbers = self._list()
    meta = QMetaSequence.fromContainer(QList[int])
    metaType = QMetaType.fromType(QList[int])
    iterable = QSequentialIterable(
        meta, metaType, numbers.uglySide.getAddress())
    given = iterable.begin()
    made = self._orSkip(lambda: QSequentialConstIterator(given))
    self.assertIsInstance(made, QSequentialConstIterator)
    self.assertEqual(self._constValue(made), 3)
    self.assertEqual(self._constValue(given), 3)
    sequence = QtMetaContainerPrivate.Sequence(
        meta, metaType, numbers.uglySide.getAddress())
    fromMeta = QSequentialConstIterator(sequence.begin())
    self.assertEqual(self._constValue(fromMeta), 3)
    mutable = iterable.mutableBegin()
    copied = QSequentialIterator(mutable)
    self.assertIsInstance(copied, QSequentialIterator)
    self.assertNotEqual(
        copied.uglySide.getAddress(), mutable.uglySide.getAddress())
    metaCopied = QSequentialIterator(sequence.mutableBegin())
    self.assertIsInstance(metaCopied, QSequentialIterator)
    del made, fromMeta, copied, metaCopied
    self.assertEqual(self._constValue(given), 3)

  def test_sequential_iterator_refusals(self) -> None:
    """A const iterator is no QIterator, and a mutable one no
    QConstIterator, as C++ says."""
    from cutienator.QtCore import (QList, QMetaSequence, QMetaType,
                                   QSequentialConstIterator,
                                   QSequentialIterable,
                                   QSequentialIterator)
    numbers = self._list()
    iterable = QSequentialIterable(
        QMetaSequence.fromContainer(QList[int]),
        QMetaType.fromType(QList[int]), numbers.uglySide.getAddress())
    with self.assertRaises(TypeException):
      QSequentialIterator(iterable.begin())
    with self.assertRaises(TypeException):
      QSequentialConstIterator(iterable.mutableBegin())
    for wrong in (None, 3, numbers):
      with self.assertRaises(TypeException):
        QSequentialIterator(wrong)
      with self.assertRaises(TypeException):
        QSequentialConstIterator(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QNativeIpcKey  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_native_ipc_key_move_internal(self) -> None:
    """Qt's own does nothing; the key given stays as it was."""
    from cutienator.QtCore import QNativeIpcKey
    key = QNativeIpcKey('alpha')
    other = QNativeIpcKey('beta')
    self.assertIsNone(key.move_internal(other))
    self.assertEqual(key.nativeKey(), 'alpha')
    self.assertEqual(other.nativeKey(), 'beta')
    self.assertFalse(other.isEmpty())
    #  Text is made a key, as C++ makes one of a QString unasked; a Type
    #  is not, as Qt's constructor taking one is explicit.
    key.move_internal('gamma')
    self.assertEqual(key.nativeKey(), 'alpha')
    for wrong in (None, 5, QNativeIpcKey.Type.SystemV):
      with self.assertRaises(TypeError):
        key.move_internal(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QThread  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_thread_of_a_future(self) -> None:
    """The thread waits for the future; what the future raises is raised
    where Python next comes back from Qt."""
    from concurrent.futures import Future
    from cutienator.QtCore import QThread
    future = Future()
    thread = self._orSkip(lambda: QThread.createThreadImpl(future))
    self.assertIsInstance(thread, QThread)
    thread.start()
    self.assertFalse(thread.wait(200))
    self.assertTrue(thread.isRunning())
    future.set_result(None)
    self.assertTrue(thread.wait(10000))
    self.assertTrue(thread.isFinished())
    self.assertTrue(future.done())
    self._remove(thread)
    failing = Future()
    failed = QThread.createThreadImpl(failing)
    failing.set_exception(KeyError('gone'))
    failed.start()
    with self.assertRaises(KeyError):
      failed.wait(10000)
    self.assertTrue(failed.wait(10000))
    self._remove(failed)
    for wrong in (None, 5, lambda: None):
      with self.assertRaises(TypeException):
        QThread.createThreadImpl(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QXmlEntityResolver   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_resolve_entity(self) -> None:
    """Qt's QXmlDefaultHandler writes no input source and gives True,
    reached through the part of it that is a QXmlEntityResolver."""
    from cutienator.QtCore5Compat import (QXmlDefaultHandler,
                                          QXmlEntityResolver)
    handler = QXmlDefaultHandler()
    self.assertIsInstance(handler, QXmlEntityResolver)
    done, source = self._orSkip(
        lambda: handler.resolveEntity('-//W3C//DTD X//EN', 'x.dtd'))
    self.assertIs(done, True)
    self.assertIsNone(source)
    self.assertEqual(handler.resolveEntity('', ''), (True, None))
    for wrong in ((None, 'x'), ('x', None), (b'x', 'x'), ('x', 5)):
      with self.assertRaises(TypeException):
        handler.resolveEntity(*wrong)
