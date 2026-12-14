"""
TestLedgerByHandFuture tests the cute QFuture, written by hand on
2026-12-07 for Qt's class template QFuture<T>, and the items of the ledger
of group "future" written on it, or beside it: QFutureInterfaceBase.get,
QHelpEngineCore.requestContent, requestContentForCurrentFilter,
requestIndex, requestIndexForCurrentFilter, and
QtTaskTree.QThreadFunctionBase.storeFuture and d_func. They run against
the real target files. Where a check stands on a ritual written by hand
on 2026-12-07,
which the target files here do not have yet, it is skipped, saying so:
the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import tempfile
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


class TestLedgerByHandFuture(BaseTest):
  """The cute QFuture and the items of group "future", by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which QHelpEngineCore wants, and a folder for
    the collection file of the help engine."""
    cls.app = _app()
    cls.folder = tempfile.TemporaryDirectory()

  @classmethod
  def tearDownClass(cls) -> None:
    """Removes the folder of the collection file."""
    cls.folder.cleanup()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _engine(self, name: str) -> Any:
    """A help engine on a new, empty collection file, set up."""
    from cutienator.QtHelp import QHelpEngineCore
    engine = QHelpEngineCore(os.path.join(self.folder.name, name))
    self.assertTrue(engine.setupData())
    return engine

  #  QFuture<void>, made in Python

  def test_void_future(self) -> None:
    """QFuture() is Qt's QFuture<void>(): canceled, finished, empty."""
    from cutienator.QtCore import QFuture
    future = QFuture()
    self.assertTrue(self._orSkip(future.isCanceled))
    self.assertTrue(future.isFinished())
    self.assertTrue(future.isStarted())
    self.assertFalse(future.isRunning())
    self.assertFalse(future.isSuspending())
    self.assertFalse(future.isSuspended())
    self.assertFalse(future.isPaused())
    self.assertFalse(future.isValid())
    self.assertEqual(future.resultCount(), 0)
    self.assertEqual(future.progressValue(), 0)
    self.assertEqual(future.progressMinimum(), 0)
    self.assertEqual(future.progressMaximum(), 0)
    self.assertEqual(future.progressText(), '')
    self.assertIsNone(future.waitForFinished())

  def test_void_future_has_no_results(self) -> None:
    """C++ declares no result function for QFuture<void>: TypeError."""
    from cutienator.QtCore import QFuture
    future = QFuture()
    with self.assertRaises(TypeError):
      future.result()
    with self.assertRaises(TypeError):
      future.resultAt(0)
    with self.assertRaises(TypeError):
      future.results()
    with self.assertRaises(TypeError):
      future.isResultReadyAt(0)

  def test_void_future_of_another(self) -> None:
    """QFuture(other) shares the state of 'other', of any type."""
    from cutienator.QtCore import QFuture
    first = QFuture()
    second = self._orSkip(lambda: QFuture(first))
    self.assertTrue(second.isCanceled())
    engine = self._engine('void_of.qhc')
    index = self._orSkip(lambda: engine.requestIndex(''))
    index.waitForFinished()
    shared = QFuture(index)
    self.assertTrue(shared.isFinished())
    self.assertFalse(shared.isCanceled())
    self.assertEqual(shared.resultCount(), 1)
    with self.assertRaises(TypeError):
      shared.result()
    with self.assertRaises(TypeError):
      QFuture(3)

  def test_wait_catches_what_qt_throws_again(self) -> None:
    """The ritual of 'waitForFinished' gives false where Qt throws the
    exception the state holds again, and true where it holds none."""
    from cutienator.QtCore import QException, QFutureInterfaceBase
    from cutienator.occult import Rituals
    state = QFutureInterfaceBase()
    state.reportStarted()
    state.reportFinished()
    waited = self._orSkip(lambda: Rituals.callFrom(
        'QtCore', 'ritual_cute_future_wait_for_finished',
        state.uglySide.getAddress()))
    self.assertTrue(waited)
    thrown = QFutureInterfaceBase()
    thrown.reportStarted()
    thrown.reportException(QException())
    thrown.reportFinished()
    self.assertTrue(thrown.hasException())
    self.assertFalse(Rituals.callFrom(
        'QtCore', 'ritual_cute_future_wait_for_finished',
        thrown.uglySide.getAddress()))

  def test_void_of_typed_outlives_results(self) -> None:
    """A QFuture<void> made of a typed one shares its state; as in C++,
    Qt clears the results when the last typed QFuture goes."""
    from cutienator.QtCore import QFuture
    engine = self._engine('outlives.qhc')
    index = self._orSkip(lambda: engine.requestIndex(''))
    self._orSkip(index.waitForFinished)
    shared = QFuture(index)
    self.assertEqual(shared.resultCount(), 1)
    del index
    gc.collect()
    self.assertTrue(shared.isFinished())
    self.assertEqual(shared.resultCount(), 0)

  def test_what_is_not_written(self) -> None:
    """Qt's function of QFuture with no cute function, 'unwrap', says
    so; 'takeResult' is written since 2026-12-12, 'begin', 'constBegin',
    'end' and 'constEnd' since 2026-12-14, which a QFuture<void> has
    none of, as in C++; 'then', 'onFailed' and 'onCanceled' since
    2026-12-14 too (the ledger's P90), see
    'test_ledger_p90_future_then.py'."""
    from cutienator.QtCore import QFuture
    future = QFuture()
    with self.assertRaises(NotImplementedError):
      future.unwrap()
    for name in ('then', 'onFailed', 'onCanceled'):
      self.assertNotIsInstance(vars(QFuture)[name], staticmethod)
    for name in ('begin', 'constBegin', 'end', 'constEnd'):
      with self.assertRaises(TypeError) as caught:
        getattr(future, name)()
      self.assertIn(name, str(caught.exception))

  #  QFuture.const_iterator (the ledger's P56)

  def test_iterator_reads_the_results(self) -> None:
    """'begin' stands at the first result and 'end' past the last;
    'it[0]' reads, 'it += 1' and 'it + 1' step, and 'for result in it'
    gives each result, the iterator staying where it stands."""
    from cutienator.QtCore import QFuture
    engine = self._engine('iterate.qhc')
    future = self._orSkip(lambda: engine.requestIndex(''))
    begin = self._orSkip(future.begin)
    end = future.end()
    self.assertIsInstance(begin, QFuture.const_iterator)
    self.assertEqual(future.resultCount(), 1)
    self.assertIs(begin == end, False)
    self.assertIs(begin != end, True)
    self.assertEqual(list(begin[0]), list(future.resultAt(0)))
    self.assertEqual([list(each) for each in begin], [[]])
    self.assertIs(begin == future.constBegin(), True)
    self.assertIs(end == future.constEnd(), True)
    one = begin + 1
    self.assertIs(one == end, True)
    self.assertIs(begin == end, False)
    self.assertIs(1 + begin == end, True)
    self.assertIs(begin + 0 == begin, True)
    self.assertIsNot(begin + 0, begin)
    begin += 1
    self.assertIs(begin == end, True)
    begin += 1
    self.assertIs(begin == end, True)
    self.assertEqual([*begin], [])

  def test_iterator_refuses(self) -> None:
    """No result to read is an IndexError; a step back has no ritual
    and says so; anything that is no iterator is not equal, and adding
    one is refused by Python."""
    engine = self._engine('refuse.qhc')
    future = self._orSkip(lambda: engine.requestIndex(''))
    begin = self._orSkip(future.begin)
    with self.assertRaises(IndexError):
      future.end()[0]
    with self.assertRaises(IndexError):
      begin[1]
    for back in (lambda: begin - 1, lambda: begin[-1],
                 lambda: begin.__isub__(1), lambda: begin + -1):
      with self.assertRaises(NotImplementedError) as caught:
        back()
      self.assertIn('ritual_cute_future_iterator_back_help_index',
                    str(caught.exception))
    self.assertIs(begin - 0 == begin, True)
    self.assertIs(begin == 5, False)
    self.assertIs(begin != 'x', True)
    with self.assertRaises(TypeError):
      begin + 'x'
    future.takeResult()
    with self.assertRaises(IndexError):
      begin[0]

  def test_iterator_of_each_type(self) -> None:
    """An iterator of a future of shared pointers gives each as
    'resultAt' does; iterators of futures of two types are not equal;
    the iterator keeps its future alive."""
    from cutienator.QtHelp import QHelpContentItem
    engine = self._engine('types.qhc')
    index = self._orSkip(lambda: engine.requestIndex(''))
    content = self._orSkip(engine.requestContentForCurrentFilter)
    first = self._orSkip(content.begin)
    self.assertEqual(
        [type(each) for each in first], [QHelpContentItem])
    self.assertIs(first == index.begin(), False)
    self.assertIs(content.end() == index.end(), False)
    del content, index
    gc.collect()
    self.assertIsInstance(first[0], QHelpContentItem)
    self.assertIs(first + 1 == first, False)

  #  QFutureInterfaceBase.get

  def test_get(self) -> None:
    """The state of a QFuture of any type, a copy sharing it."""
    from cutienator.QtCore import QFuture, QFutureInterfaceBase
    state = self._orSkip(lambda: QFutureInterfaceBase.get(QFuture()))
    self.assertIsInstance(state, QFutureInterfaceBase)
    self.assertTrue(state.isCanceled())
    engine = self._engine('get.qhc')
    index = engine.requestIndex('')
    index.waitForFinished()
    state = QFutureInterfaceBase.get(index)
    self.assertTrue(state.isFinished())
    self.assertEqual(state.resultCount(), 1)
    self.assertTrue(state.isResultReadyAt(0))
    with self.assertRaises(TypeError):
      QFutureInterfaceBase.get(3)

  #  QHelpEngineCore

  def test_request_index(self) -> None:
    """A QFuture<QStringList>: one result, the index, empty here."""
    from cutienator.QtCore import QFuture, QList, QStringList
    engine = self._engine('index.qhc')
    future = engine.requestIndex('')
    self.assertIsInstance(future, QFuture)
    self.assertIsNone(self._orSkip(future.waitForFinished))
    self.assertTrue(future.isFinished())
    self.assertTrue(future.isStarted())
    self.assertFalse(future.isRunning())
    self.assertFalse(future.isCanceled())
    self.assertTrue(future.isValid())
    self.assertEqual(future.resultCount(), 1)
    self.assertEqual(future.progressValue(), 1)
    self.assertEqual(future.progressText(), '')
    found = future.result()
    self.assertIsInstance(found, QStringList)
    self.assertEqual(list(found), [])
    self.assertEqual(list(future.resultAt(0)), [])
    every = future.results()
    self.assertIsInstance(every, QList[QStringList])
    self.assertEqual([list(names) for names in every], [[]])
    self.assertTrue(future.isResultReadyAt(0))
    self.assertFalse(future.isResultReadyAt(3))
    with self.assertRaises(IndexError):
      future.resultAt(1)
    with self.assertRaises(IndexError):
      future.resultAt(-1)
    with self.assertRaises(OverflowError):
      future.resultAt(2 ** 31)
    with self.assertRaises(OverflowError):
      future.resultAt(-2 ** 31 - 1)
    with self.assertRaises(OverflowError):
      future.isResultReadyAt(-2 ** 31 - 1)
    with self.assertRaises(TypeError):
      engine.requestIndex(3)

  def test_a_copy_shares_the_state(self) -> None:
    """'copy.copy' and 'copy.deepcopy' of a future give a new QFuture
    of the same type that shares the state, as Qt's copy constructor
    does (the ledger's P50): of a QFuture<void>, and of a
    QFuture<QStringList>, whose copy gives the results after the first
    is gone."""
    import copy
    from cutienator.QtCore import QFuture, QStringList
    plain = QFuture()
    for copier in (copy.copy, copy.deepcopy):
      with self.subTest(copier=copier.__name__):
        made = copier(plain)
        self.assertIsInstance(made, QFuture)
        self.assertIsNot(made, plain)
        self.assertTrue(made.isCanceled())
        self.assertTrue(made.isFinished())
    engine = self._engine('index_copy.qhc')
    future = engine.requestIndex('')
    self.assertIsNone(self._orSkip(future.waitForFinished))
    for copier in (copy.copy, copy.deepcopy):
      with self.subTest(copier=copier.__name__):
        made = self._orSkip(lambda: copier(future))
        self.assertIsInstance(made, QFuture)
        self.assertIsNot(made, future)
        self.assertNotEqual(made.uglySide.getAddress(),
                            future.uglySide.getAddress())
        self.assertTrue(made.isFinished())
        self.assertEqual(made.resultCount(), 1)
    made = copy.copy(future)
    del future
    found = made.result()
    self.assertIsInstance(found, QStringList)
    self.assertEqual(list(found), [])

  def test_request_index_for_current_filter(self) -> None:
    """The same, for the filter the engine has."""
    from cutienator.QtCore import QStringList
    engine = self._engine('index_current.qhc')
    future = engine.requestIndexForCurrentFilter()
    found = self._orSkip(future.result)
    self.assertIsInstance(found, QStringList)
    self.assertEqual(list(found), [])
    self.assertTrue(future.isFinished())

  def test_request_content(self) -> None:
    """A QFuture<std::shared_ptr<QHelpContentItem>>: the root item,
    which lives as long as Python holds it."""
    from cutienator.QtHelp import QHelpContentItem
    engine = self._engine('content.qhc')
    future = engine.requestContent('')
    self._orSkip(future.waitForFinished)
    self.assertEqual(future.resultCount(), 1)
    item = future.result()
    self.assertIsInstance(item, QHelpContentItem)
    self.assertEqual(item.childCount(), 0)
    self.assertEqual(item.title(), '')
    self.assertEqual(future.resultAt(0).childCount(), 0)
    with self.assertRaises(IndexError):
      future.resultAt(1)
    with self.assertRaises(NotImplementedError):
      future.results()
    del future
    gc.collect()
    self.assertEqual(item.childCount(), 0)
    self.assertEqual(item.title(), '')
    with self.assertRaises(TypeError):
      engine.requestContent(None)

  def test_request_content_for_current_filter(self) -> None:
    """The same, for the filter the engine has; and a cancel."""
    from cutienator.QtHelp import QHelpContentItem
    engine = self._engine('content_current.qhc')
    future = engine.requestContentForCurrentFilter()
    item = self._orSkip(future.result)
    self.assertIsInstance(item, QHelpContentItem)
    self.assertEqual(item.childCount(), 0)
    future.cancel()
    self.assertTrue(future.isCanceled())

  #  QtTaskTree.QThreadFunctionBase

  def test_store_future(self) -> None:
    """Qt keeps a QFuture<void>, made of a QFuture of any type."""
    from cutienator.QtCore import QFuture
    from cutienator import QtTaskTree
    function = QtTaskTree.QThreadFunctionBase()
    self.assertIsNone(self._orSkip(lambda: function.storeFuture(QFuture())))
    engine = self._engine('store.qhc')
    index = self._orSkip(lambda: engine.requestIndex(''))
    self.assertIsNone(function.storeFuture(index))
    with self.assertRaises(TypeError):
      function.storeFuture(3)
