"""
TestLedgerP90FutureThen tests the ledger's P90, written by hand on
2026-12-14: 'then', 'onFailed' and 'onCanceled' of the cute QFuture take
a function of Python, which Qt calls once the work of the future has
ended, on the eight rituals 'ritual_cute_future_then...',
'ritual_cute_future_on_failed...' and 'ritual_cute_future_on_canceled...'
of 'q_future.cpp'. They run against the real target files. Where the
target file of QtCore here does not have those rituals yet, each test is
skipped, saying so: Summon makes them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import tempfile
import threading
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerP90FutureThen(BaseTest):
  """'then', 'onFailed' and 'onCanceled' of a QFuture, by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a context and QHelpEngineCore want, and a
    folder for the collection file of the help engine."""
    cls.app = _app()
    cls.folder = tempfile.TemporaryDirectory()

  @classmethod
  def tearDownClass(cls) -> None:
    """Removes the folder of the collection file."""
    cls.folder.cleanup()

  def setUp(self) -> None:
    """Skips where the target file of QtCore has not the rituals."""
    from cutienator.occult import Rituals
    if 'ritual_cute_future_then' not in Rituals.getSigils('QtCore'):
      self.skipTest('the sigil file of QFuture has no '
                    "'ritual_cute_future_then'")
    try:
      self._ended().then(lambda future: None)
    except NotImplementedError as missing:
      self.skipTest('needs a Summon of QtCore: %s' % str(missing)[:120])
    self.assertEqual(self._held(), 0)

  def tearDown(self) -> None:
    """Every function of the test is let go of, as its future went."""
    gc.collect()
    self.assertEqual(self._held(), 0)

  @staticmethod
  def _held() -> int:
    """How many functions the cute QFuture holds for Qt."""
    from cutienator.QtCore import QFuture
    gc.collect()
    return len(QFuture.__future_functions__)

  @staticmethod
  def _pending() -> Tuple[Any, Any]:
    """Gives a state of work that has started and not ended, a cute
    QFutureInterfaceBase, and a QFuture<void> of it, as Qt's
    'QFuture<void>::QFuture(QFutureInterfaceBase *)' makes one."""
    from cutienator.QtCore import QFuture, QFutureInterfaceBase
    from cutienator.occult import Rituals
    base = QFutureInterfaceBase()
    base.reportStarted()
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_future_void_of', base.uglySide.getAddress())
    return base, QFuture._cuteFuture(
        address, 'ritual_cute_future_void_drop', 'QtCore', 'void', 'void')

  @staticmethod
  def _end(base: Any) -> None:
    """Ends the work of a state, as Qt's 'QFutureInterface<T>::
    reportFinished' does: finished, then what goes on from it."""
    base.reportFinished()
    base.runContinuation()

  def _ended(self) -> Any:
    """Gives a QFuture<void> whose work has ended."""
    base, future = self._pending()
    self._end(base)
    return future

  #  then

  def test_then_is_called_when_the_work_ends(self) -> None:
    """The function of 'then' is called once, with the cute QFuture
    itself, when the work ends, and not before; the QFuture given ends
    with it. Python lets go of the function then."""
    from cutienator.QtCore import QFuture
    seen = []  # type: List[Any]
    base, future = self._pending()
    child = future.then(seen.append)
    self.assertIsInstance(child, QFuture)
    self.assertIsNot(child, future)
    self.assertEqual(seen, [])
    self.assertIs(child.isFinished(), False)
    self.assertEqual(self._held(), 1)
    self._end(base)
    self.assertEqual(len(seen), 1)
    self.assertIs(seen[0], future)
    self.assertIs(child.isFinished(), True)
    self.assertIs(child.isCanceled(), False)
    self.assertEqual(self._held(), 0)
    self.assertIsNone(child.waitForFinished())

  def test_then_is_called_at_once_where_the_work_has_ended(self) -> None:
    """Where the work has ended already, 'then' calls the function
    before it comes back; what the function gives back is not used."""
    seen = []  # type: List[Any]
    future = self._ended()
    child = future.then(lambda given: seen.append(given) or 5)
    self.assertEqual(seen, [future])
    self.assertIs(child.isFinished(), True)
    self.assertEqual(self._held(), 0)
    with self.assertRaises(TypeError):
      child.result()

  def test_then_holds_a_future_nothing_else_holds(self) -> None:
    """A QFuture nothing else names lives until its function is called,
    and is the one handed."""
    seen = []  # type: List[Any]
    base, future = self._pending()
    number = id(future)
    future.then(lambda given: seen.append(id(given)))
    del future
    gc.collect()
    self._end(base)
    self.assertEqual(seen, [number])

  def test_then_reads_the_results_of_real_work(self) -> None:
    """The function of 'then' of a QFuture<QStringList> a help engine
    gives reads its result, in the thread that ends the work."""
    from cutienator.QtCore import QStringList
    try:
      from cutienator.QtHelp import QHelpEngineCore
      engine = QHelpEngineCore(os.path.join(self.folder.name, 'then.qhc'))
      self.assertTrue(engine.setupData())
      future = engine.requestIndex('')
    except NotImplementedError as missing:
      self.skipTest('needs QtHelp: %s' % str(missing)[:120])
    seen = []  # type: List[Any]
    child = future.then(lambda given: seen.append(
        (given is future, given.result(), given.resultCount())))
    child.waitForFinished()
    self.assertEqual(len(seen), 1)
    self.assertIs(seen[0][0], True)
    self.assertIsInstance(seen[0][1], QStringList)
    self.assertEqual(seen[0][2], 1)
    seen.clear()
    engine.requestIndex('').then(
        lambda given: seen.append(given.isFinished())).waitForFinished()
    self.assertEqual(seen, [True])

  def test_then_is_not_called_for_canceled_work(self) -> None:
    """Where the work was canceled, the function of 'then' is never
    called and the QFuture given is canceled, so that its 'onCanceled'
    is called; 'onFailed' after that one is not."""
    seen = []  # type: List[str]
    base, future = self._pending()
    child = future.then(lambda given: seen.append('then'))
    grand = child.onCanceled(lambda: seen.append('canceled'))
    last = grand.onFailed(lambda: seen.append('failed'))
    base.cancel()
    self._end(base)
    self.assertEqual(seen, ['canceled'])
    self.assertIs(child.isCanceled(), True)
    self.assertIs(grand.isCanceled(), False)
    self.assertIs(grand.isFinished(), True)
    self.assertIs(last.isFinished(), True)
    del base, future, child, grand, last

  def test_a_second_function_takes_the_place_of_the_first(self) -> None:
    """Qt keeps one function for a future: the first is let go of and
    never called, and the QFuture it gave ends canceled."""
    seen = []  # type: List[str]
    base, future = self._pending()
    first = future.then(lambda given: seen.append('first'))
    self.assertEqual(self._held(), 1)
    second = future.then(lambda given: seen.append('second'))
    self.assertEqual(self._held(), 1)
    self._end(base)
    self.assertEqual(seen, ['second'])
    self.assertIs(first.isCanceled(), True)
    self.assertIs(second.isCanceled(), False)
    self.assertIs(second.isFinished(), True)

  def test_what_the_function_raises_is_raised(self) -> None:
    """What the function raises is kept and raised where Python comes
    back from Qt: from 'then' itself where the work has ended."""
    future = self._ended()
    with self.assertRaises(ZeroDivisionError):
      future.then(lambda given: 1 / 0)
    base, future = self._pending()
    future.then(lambda given: [][1])
    with self.assertRaises(IndexError):
      self._end(base)

  #  then, with a policy, a pool, a context

  def test_then_with_a_policy(self) -> None:
    """'QtFuture.Launch.Sync' calls the function here, at once; 'Async'
    in a thread of Qt's pool. The pool is waited for, not the QFuture
    given: Qt's 'waitForFinished' may run in the waiting thread what
    the pool has not begun."""
    from cutienator.QtCore import QtFuture, QThreadPool
    here = threading.get_ident()
    seen = []  # type: List[Any]
    future = self._ended()
    child = future.then(
        QtFuture.Launch.Sync,
        lambda given: seen.append(threading.get_ident()))
    self.assertEqual(seen, [here])
    self.assertIs(child.isFinished(), True)
    seen.clear()
    child = future.then(
        QtFuture.Launch.Async,
        lambda given: seen.append((given is future, threading.get_ident())))
    self.assertTrue(QThreadPool.globalInstance().waitForDone(20000))
    self.assertIsNone(child.waitForFinished())
    self.assertEqual(len(seen), 1)
    self.assertIs(seen[0][0], True)
    self.assertNotEqual(seen[0][1], here)

  def test_then_with_a_pool(self) -> None:
    """Given a QThreadPool first, the function runs in a thread of it;
    the pool is waited for, as for a policy."""
    from cutienator.QtCore import QThreadPool
    here = threading.get_ident()
    seen = []  # type: List[Any]
    future = self._ended()
    pool = QThreadPool()
    child = future.then(
        pool, lambda given: seen.append((given, threading.get_ident())))
    self.assertTrue(pool.waitForDone(20000))
    self.assertIsNone(child.waitForFinished())
    self.assertEqual(len(seen), 1)
    self.assertIs(seen[0][0], future)
    self.assertNotEqual(seen[0][1], here)
    seen.clear()

  def test_then_with_a_context(self) -> None:
    """Given a QObject first, the function is called for it: at once
    where the work has ended in its thread."""
    from cutienator.QtCore import QObject
    seen = []  # type: List[Any]
    future = self._ended()
    context = QObject()
    child = future.then(context, seen.append)
    for _ in range(5):
      self.app.processEvents()
    self.assertEqual(seen, [future])
    self.assertIs(child.isFinished(), True)
    seen.clear()
    base, future = self._pending()
    child = future.then(context, seen.append)
    self.assertEqual(seen, [])
    self._end(base)
    for _ in range(5):
      self.app.processEvents()
    self.assertEqual(seen, [future])
    self.assertIs(child.isFinished(), True)
    seen.clear()

  def test_a_context_removed_first(self) -> None:
    """Where Qt removes the context before the work ends, the function
    is never called, Python lets go of it at once, and the QFuture given
    is canceled."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject
    seen = []  # type: List[Any]
    base, future = self._pending()
    context = QObject()
    child = future.then(context, seen.append)
    self.assertEqual(self._held(), 1)
    context.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(self._held(), 0)
    self.assertIs(child.isCanceled(), True)
    self._end(base)
    self.assertEqual(seen, [])

  #  onFailed

  def _failed(self) -> Tuple[Any, Any]:
    """Gives a state and a QFuture<void> of work that is to end with an
    exception of C++, a QException; '_end' ends it."""
    from cutienator.QtCore import QException
    base, future = self._pending()
    base.reportException(QException())
    return base, future

  def test_on_failed_is_called_for_an_exception(self) -> None:
    """Where the work ended with an exception of C++, 'then' is not
    called and its QFuture holds the exception; 'onFailed' of that one
    is called, with nothing, and what goes on after it runs."""
    seen = []  # type: List[str]
    base, future = self._failed()
    child = future.then(lambda given: seen.append('then'))
    grand = child.onFailed(lambda: seen.append('failed'))
    last = grand.then(lambda given: seen.append('after'))
    self.assertEqual(seen, [])
    self._end(base)
    self.assertEqual(seen, ['failed', 'after'])
    with self.assertRaises(RuntimeError):
      child.waitForFinished()
    self.assertIsNone(grand.waitForFinished())
    self.assertIs(grand.isCanceled(), False)
    self.assertIs(last.isFinished(), True)
    del base, future, child, grand, last

  def test_on_failed_of_the_future_itself(self) -> None:
    """'onFailed' of the future whose work failed is called, at once
    where it has ended already; with a context first too."""
    from cutienator.QtCore import QObject
    seen = []  # type: List[str]
    base, future = self._failed()
    self._end(base)
    child = future.onFailed(lambda: seen.append('failed'))
    self.assertEqual(seen, ['failed'])
    self.assertIsNone(child.waitForFinished())
    context = QObject()
    child = future.onFailed(context, lambda: seen.append('context'))
    for _ in range(5):
      self.app.processEvents()
    self.assertEqual(seen, ['failed', 'context'])
    self.assertIs(child.isFinished(), True)
    del base, future, child

  def test_on_failed_is_not_called_for_results(self) -> None:
    """Where the work ended with its results, the function of
    'onFailed' is never called, and the QFuture given ends."""
    seen = []  # type: List[str]
    child = self._ended().onFailed(lambda: seen.append('failed'))
    self.assertEqual(seen, [])
    self.assertIs(child.isFinished(), True)
    self.assertIs(child.isCanceled(), False)

  #  onCanceled

  def test_on_canceled_is_called_for_canceled_work(self) -> None:
    """'QFuture()' is canceled: its 'onCanceled' is called at once, with
    nothing, and the QFuture given ends, not canceled; with a context
    first too."""
    from cutienator.QtCore import QFuture, QObject
    seen = []  # type: List[str]
    child = QFuture().onCanceled(lambda: seen.append('canceled'))
    self.assertEqual(seen, ['canceled'])
    self.assertIs(child.isFinished(), True)
    self.assertIs(child.isCanceled(), False)
    context = QObject()
    child = QFuture().onCanceled(context, lambda: seen.append('context'))
    for _ in range(5):
      self.app.processEvents()
    self.assertEqual(seen, ['canceled', 'context'])
    self.assertIs(child.isFinished(), True)

  def test_on_canceled_is_not_called_for_results(self) -> None:
    """Where the work ended with its results, the function of
    'onCanceled' is never called; Python holds it for as long as the
    future lives, as Qt does, and lets go of it then."""
    seen = []  # type: List[str]
    base, future = self._pending()
    child = future.onCanceled(lambda: seen.append('canceled'))
    self._end(base)
    self.assertEqual(seen, [])
    self.assertIs(child.isFinished(), True)
    self.assertIs(child.isCanceled(), False)
    self.assertEqual(self._held(), 1)
    del base, future, child
    self.assertEqual(self._held(), 0)

  #  What is refused

  def test_a_function_that_cannot_be_called_so_is_refused(self) -> None:
    """A function that cannot be called with the QFuture ('then') or
    with nothing ('onFailed', 'onCanceled') is refused in Python, and
    nothing is held for it."""
    from cutienator.QtCore import QFuture
    future = QFuture()
    for name, wrong in (
        ('then', lambda: None), ('then', lambda first, second: None),
        ('onFailed', lambda given: None),
        ('onCanceled', lambda given: None)):
      with self.assertRaises(TypeError) as caught:
        getattr(future, name)(wrong)
      self.assertIn("'QFuture<T>::%s'" % name, str(caught.exception))
    self.assertEqual(self._held(), 0)

  def test_wrong_arguments_are_refused(self) -> None:
    """What is no function, and None in the place of a context or of a
    pool, never reaches C++."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QFuture
    future = QFuture()
    for name in ('then', 'onFailed', 'onCanceled'):
      for wrong in ((), (5,), (None, lambda *args: None), ('a', 'b')):
        with self.assertRaises(DispatchException):
          getattr(future, name)(*wrong)
    with self.assertRaises(DispatchException):
      future.onFailed(5, lambda: None)
    self.assertEqual(self._held(), 0)

  def test_unwrap_stays_a_stub(self) -> None:
    """Qt's 'unwrap' is only for a QFuture of a QFuture, which no
    function of Qt gives: it says so."""
    from cutienator.QtCore import QFuture
    with self.assertRaises(NotImplementedError):
      QFuture().unwrap()


if __name__ == '__main__':
  from unittest import main
  main()
