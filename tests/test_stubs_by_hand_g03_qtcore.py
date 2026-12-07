"""
TestStubsByHandG03QtCore tests the functions of QtCore written by hand on
2026-12-06 in the place of their stubs: the callbacks of
QFutureInterfaceBase.setContinuation and QProcess.setChildProcessModifier,
the pairs of QArrayData.reallocateUnaligned and of QUrlQuery.queryItems and
setQueryItems, and the references to pointers of
QAbstractConcatenable.convertFromAscii, convertFromUtf8 and
QBasicReadWriteLock.fastTryLockForRead, fastTryLockForWrite. They run
against the real target files. Where a check stands on a ritual written by
hand on 2026-12-06, which the target files here do not have yet, it is
skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import os
import sys
import tempfile
import weakref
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


class _Counted:
  """A callable counting its calls and keeping what it was given."""

  def __init__(self) -> None:
    """Nothing called yet."""
    self.given = []

  def __call__(self, *args: Any) -> None:
    """Notes the call."""
    self.given.append(args)


class TestStubsByHandG03QtCore(BaseTest):
  """The stubs of group g03-qtcore, written by hand."""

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

  #  QBasicReadWriteLock

  def test_fast_try_lock_for_read(self) -> None:
    """Readers join a lock held for reading; the state comes back."""
    from cutienator.QtCore import QBasicReadWriteLock
    lock = QBasicReadWriteLock()
    self.assertEqual(lock.fastTryLockForRead(None), (True, None))
    #  Seen as free, but held by one reader: Qt writes the state it found.
    self.assertEqual(lock.fastTryLockForRead(None), (False, 1))
    self.assertEqual(lock.fastTryLockForRead(1), (True, 1))
    self.assertEqual(lock.fastTryLockForWrite(None), (False, 0x11))
    lock.unlock()
    lock.unlock()
    self.assertEqual(lock.fastTryLockForRead(0), (True, None))
    lock.unlock()

  def test_fast_try_lock_for_write(self) -> None:
    """A writer takes only a free lock."""
    from cutienator.QtCore import QBasicReadWriteLock
    lock = QBasicReadWriteLock()
    self.assertEqual(lock.fastTryLockForWrite(None), (True, None))
    self.assertEqual(lock.fastTryLockForWrite(None), (False, 2))
    self.assertEqual(lock.fastTryLockForRead(2), (False, 2))
    #  A state not free: Qt does not try, and writes nothing.
    self.assertEqual(lock.fastTryLockForWrite(2), (False, 2))
    lock.unlock()
    self.assertEqual(lock.fastTryLockForWrite(None), (True, None))
    lock.unlock()

  def test_fast_try_lock_refusals(self) -> None:
    """A number no address can be never reaches C++."""
    from cutienator.QtCore import QBasicReadWriteLock
    lock = QBasicReadWriteLock()
    for number in (-1, 1 << (8 * ctypes.sizeof(ctypes.c_void_p))):
      with self.assertRaises(OverflowError):
        lock.fastTryLockForRead(number)
      with self.assertRaises(OverflowError):
        lock.fastTryLockForWrite(number)
    with self.assertRaises(TypeError):
      lock.fastTryLockForRead('free')
    #  A bool is no pointer, though worktoy takes it where an int goes.
    for flag in (True, False):
      with self.assertRaises(TypeError):
        lock.fastTryLockForRead(flag)
      with self.assertRaises(TypeError):
        lock.fastTryLockForWrite(flag)
    self.assertEqual(lock.fastTryLockForWrite(None), (True, None))
    lock.unlock()

  #  QAbstractConcatenable

  def test_convert_from_ascii(self) -> None:
    """One letter written into a QString, the place after it given."""
    from cutienator.QtCore import QAbstractConcatenable, QString
    text = QString('hello')
    begin = text.data()
    after = QAbstractConcatenable.convertFromAscii('J', begin)
    self.assertEqual(after.unicode(), ord('e'))
    after = QAbstractConcatenable.convertFromAscii('\xe9', after)
    self.assertEqual(after.unicode(), ord('l'))
    self.assertEqual(
        [chr(text.at(i).unicode()) for i in range(text.size())],
        list('J\xe9llo'))
    for wrong in ('ab', '', 'Ā'):
      with self.assertRaises(ValueError):
        QAbstractConcatenable.convertFromAscii(wrong, begin)
    with self.assertRaises(TypeError):
      QAbstractConcatenable.convertFromAscii('a', None)

  def test_convert_from_utf8(self) -> None:
    """Bytes of UTF-8 written into a QString as letters."""
    from cutienator.QtCore import (QAbstractConcatenable, QByteArrayView,
                                   QString)
    text = QString('..........')
    begin = text.data()
    after = QAbstractConcatenable.convertFromUtf8(b'caf\xc3\xa9', begin)
    after = QAbstractConcatenable.convertFromUtf8(
        bytearray(b'\xe2\x82\xac'), after)
    view = QByteArrayView.fromArray(b'!')
    after = QAbstractConcatenable.convertFromUtf8(view, after)
    self.assertEqual(after.unicode(), ord('.'))
    self.assertEqual(
        ''.join(chr(text.at(i).unicode()) for i in range(text.size())),
        'caf\xe9€!....')
    same = QAbstractConcatenable.convertFromUtf8(b'', after)
    self.assertEqual(same.unicode(), ord('.'))
    with self.assertRaises(TypeError):
      QAbstractConcatenable.convertFromUtf8('text', begin)

  #  QArrayData

  def test_reallocate_unaligned(self) -> None:
    """A block made, grown and moved, its elements kept."""
    from cutienator.QtCore import QArrayData
    option = QArrayData.AllocationOption
    header, begin = QArrayData.reallocateUnaligned(
        None, None, 4, 10, option.KeepSize)
    self.assertIsInstance(header, QArrayData)
    self.assertIsInstance(begin, int)
    self.assertEqual(header.alloc, 10)
    ctypes.memmove(begin, b'abcd' * 10, 40)
    #  A header made of None has the count 0, which Qt asserts against.
    with self.assertRaises(ValueError):
      QArrayData.reallocateUnaligned(header, begin, 4, 20, option.Grow)
    header.ref()
    grown, moved = QArrayData.reallocateUnaligned(
        header, begin, 4, 1000, option.Grow)
    self.assertGreaterEqual(grown.alloc, 1000)
    self.assertEqual(ctypes.string_at(moved, 40), b'abcd' * 10)
    with self.assertRaises(ValueError):
      QArrayData.reallocateUnaligned(grown, moved, 0, 10, option.Grow)
    with self.assertRaises(ValueError):
      QArrayData.reallocateUnaligned(grown, 8, 4, 10, option.Grow)
    with self.assertRaises(OverflowError):
      QArrayData.reallocateUnaligned(grown, moved, 1 << 63, 1, option.Grow)
    #  An address too large is refused, not cut to the bits of one.
    with self.assertRaises(OverflowError):
      QArrayData.reallocateUnaligned(
          grown, 1 << (8 * ctypes.sizeof(ctypes.c_void_p)), 4, 10,
          option.Grow)
    with self.assertRaises(TypeError):
      QArrayData.reallocateUnaligned(None, moved, 4, 10, option.Grow)
    QArrayData.deallocate(grown, 4, 8)

  def test_reallocate_unaligned_too_large(self) -> None:
    """No room for more than C++ can count: (None, None)."""
    from cutienator.QtCore import QArrayData
    option = QArrayData.AllocationOption
    self.assertEqual(QArrayData.reallocateUnaligned(
        None, None, 8, 1 << 62, option.KeepSize), (None, None))

  #  QUrlQuery

  def test_query_items(self) -> None:
    """The pairs of a query, as tuples of two str."""
    from cutienator.QtCore import QUrl, QUrlQuery
    query = QUrlQuery('a=1&b=two%20words&a=3&empty=')
    items = self._orSkip(query.queryItems)
    self.assertEqual(items, [('a', '1'), ('b', 'two words'), ('a', '3'),
                             ('empty', '')])
    encoded = query.queryItems(QUrl.ComponentFormattingOptions.FullyEncoded)
    self.assertEqual(encoded[1], ('b', 'two%20words'))
    self.assertEqual(QUrlQuery().queryItems(), [])

  def test_set_query_items(self) -> None:
    """Any iterable of pairs sets the query."""
    from cutienator.QtCore import QUrlQuery
    query = QUrlQuery('old=1')
    self._orSkip(lambda: query.setQueryItems([('a', '1'), ['b', '2']]))
    self.assertEqual(query.query(), 'a=1&b=2')
    query.setQueryItems(iter([('x', 'y z')]))
    self.assertEqual(query.queryItems(), [('x', 'y z')])
    query.setQueryItems([])
    self.assertTrue(query.isEmpty())

  def test_set_query_items_refusals(self) -> None:
    """What is no list of pairs of str never reaches C++."""
    from cutienator.QtCore import QUrlQuery
    query = QUrlQuery('a=1')
    for wrong in (5, ['ab'], [b'ab'], [('a',)], [('a', 'b', 'c')],
                  [('a', 1)], [(None, 'b')]):
      with self.assertRaises(TypeError):
        query.setQueryItems(wrong)
    self.assertEqual(query.query(), 'a=1')

  #  QProcess

  def _process(self) -> Any:
    """A QProcess, on a system Qt has a child process modifier on."""
    if sys.platform.startswith('win'):
      self.skipTest('Qt has setChildProcessModifier on Unix only')
    from cutienator.QtCore import QProcess
    return QProcess()

  def test_child_process_modifier_runs_in_the_child(self) -> None:
    """The function of Python runs in the child, before the program."""
    process = self._process()
    with tempfile.TemporaryDirectory() as folder:
      mark = os.path.join(folder, 'mark.txt')
      parent = os.getpid()

      def modifier() -> None:
        """Writes down which process it ran in."""
        with open(mark, 'w') as file:
          file.write(str(os.getpid()))

      self._orSkip(lambda: process.setChildProcessModifier(modifier))
      process.start('/bin/sh', ['-c', 'exit 0'])
      self.assertTrue(process.waitForFinished(10000))
      self.assertEqual(process.exitCode(), 0)
      with open(mark) as file:
        child = int(file.read())
      self.assertNotEqual(child, parent)

  def test_child_process_modifier_raising(self) -> None:
    """What the function raises fails the start, with its text."""
    from cutienator.QtCore import QProcess
    process = self._process()

    def modifier() -> None:
      """Fails."""
      raise ValueError('no child today')

    self._orSkip(lambda: process.setChildProcessModifier(modifier))
    process.start('/bin/sh', ['-c', 'exit 0'])
    self.assertFalse(process.waitForStarted(10000))
    self.assertEqual(process.error(), QProcess.ProcessError.FailedToStart)
    self.assertIn('ValueError: no child today', process.errorString())

  def test_child_process_modifier_none_and_held(self) -> None:
    """None takes the function away, and Python lets go of it."""
    from cutienator.QtCore import _q_process
    process = self._process()
    modifier = _Counted()
    watched = weakref.ref(modifier)
    self._orSkip(lambda: process.setChildProcessModifier(modifier))
    del modifier
    gc.collect()
    self.assertIsNotNone(watched())
    process.setChildProcessModifier(None)
    gc.collect()
    self.assertIsNone(watched())
    self.assertEqual(
        vars(_q_process)['__child_process_modifiers__'][0], {})
    process.start('/bin/sh', ['-c', 'exit 3'])
    self.assertTrue(process.waitForFinished(10000))
    self.assertEqual(process.exitCode(), 3)
    with self.assertRaises(TypeError):
      process.setChildProcessModifier(5)

  #  QFutureInterfaceBase

  def test_continuation_runs_with_the_future(self) -> None:
    """The function runs with the future, and is held until cleaned."""
    from cutienator.QtCore import QFutureInterfaceBase
    kind = QFutureInterfaceBase.ContinuationType
    future = QFutureInterfaceBase()
    future.reportStarted()
    function = _Counted()
    watched = weakref.ref(function)
    self._orSkip(lambda: future.setContinuation(function, None, kind.Then))
    self.assertEqual(function.given, [])
    future.reportFinished()
    future.runContinuation()
    self.assertEqual(len(function.given), 1)
    given, = function.given[0]
    self.assertIsInstance(given, QFutureInterfaceBase)
    self.assertTrue(given.isFinished())
    self.assertTrue(given == future)
    del function, given
    gc.collect()
    self.assertIsNotNone(watched())
    future.cleanContinuation()
    gc.collect()
    self.assertIsNone(watched())

  def test_continuation_on_a_finished_future(self) -> None:
    """On a future finished already, the function runs at once."""
    from cutienator.QtCore import QFutureInterfaceBase
    kind = QFutureInterfaceBase.ContinuationType
    future = QFutureInterfaceBase()
    future.reportStarted()
    future.reportFinished()
    function = _Counted()
    self._orSkip(lambda: future.setContinuation(function, None, kind.Then))
    self.assertEqual(len(function.given), 1)
    future.cleanContinuation()

  def test_continuation_raising(self) -> None:
    """What the function raises is raised where Python comes back."""
    from cutienator.QtCore import QFutureInterfaceBase
    kind = QFutureInterfaceBase.ContinuationType
    future = QFutureInterfaceBase()
    future.reportStarted()

    def function(parent: Any) -> None:
      """Fails."""
      raise KeyError('continued')

    self._orSkip(lambda: future.setContinuation(function, None, kind.Then))
    future.reportFinished()
    with self.assertRaises(KeyError):
      future.runContinuation()
    future.cleanContinuation()

  def test_continuation_linked_to_a_future(self) -> None:
    """The data of the next future is linked, so cancelChain reaches
    it."""
    from cutienator.QtCore import QFutureInterfaceBase
    kind = QFutureInterfaceBase.ContinuationType
    future = QFutureInterfaceBase()
    following = QFutureInterfaceBase()
    future.reportStarted()
    following.reportStarted()
    function = _Counted()
    self._orSkip(lambda: future.setContinuation(
        function, following.d, kind.Then))
    following.cancelChain()
    self.assertTrue(future.isCanceled())
    with self.assertRaises(ValueError):
      future.setContinuation(function, following.d, kind.Unknown)
    future.cleanContinuation()

  def test_continuation_with_a_context(self) -> None:
    """The form with a context runs the function with nothing, and lets
    go of it after."""
    from cutienator.QtCore import (QCoreApplication, QFutureInterfaceBase,
                                   QObject, QVariant)
    from cutienator.QtCore import _q_future_interface_base as module
    kind = QFutureInterfaceBase.ContinuationType
    future = QFutureInterfaceBase()
    future.reportStarted()
    context = QObject()
    function = _Counted()
    watched = weakref.ref(function)
    self._orSkip(lambda: future.setContinuation(
        context, function, QVariant(), kind.Then))
    future.reportFinished()
    future.runContinuation()
    QCoreApplication.processEvents()
    self.assertEqual(function.given, [()])
    del function
    gc.collect()
    self.assertIsNone(watched())
    self.assertEqual(vars(module)['__continuation_functions__'][0], {})
    future.cleanContinuation()

  def test_continuation_refusals(self) -> None:
    """What Qt cannot take never reaches C++."""
    from cutienator.QtCore import QFutureInterfaceBase, QObject, QVariant
    kind = QFutureInterfaceBase.ContinuationType
    future = QFutureInterfaceBase()
    context = QObject()
    with self.assertRaises(TypeError):
      future.setContinuation(5, None, kind.Then)
    with self.assertRaises(TypeError):
      future.setContinuation(lambda parent: None, context, kind.Then)
    with self.assertRaises(TypeError):
      future.setContinuation(lambda: None, None, kind.Then)
    with self.assertRaises(TypeError):
      future.setContinuation(None, lambda: None, QVariant(), kind.Then)
    with self.assertRaises(TypeError):
      future.setContinuation(
          context, lambda parent: None, QVariant(), kind.Then)
    with self.assertRaises(TypeError):
      future.setContinuation(context, lambda: None, QVariant(5), kind.Then)
