"""
TestGaps20261212Core1 tests the gaps of group "core1" of the list of
2026-12-12 (tmp/keep/stubs/gap_items_20261212.tsv), covered by hand on
2026-12-12: the constructors of QStringConverterBase.State,
QFutureWatcherBase made from Python on a Cute++ class that hands
'futureInterface' to Python, the walk of QSequentialIterator and of
QtMetaContainerPrivate.SequentialIterator ('*it' and '->' read as
'__iter__'), QVariant.Private.get, and the 31 functions of
QRangeModelImplBase that Qt's QRangeModelImpl fills in; the bytes of
QBitArray.bits and the bits QBitArray.fromBits reads; and the stubs that
stay, each saying what would cover it.

They run against the real target files. Where a check stands on a ritual
written by hand on 2026-12-12, which the target file of QtCore here does
not offer yet because it was made before its ritual file, it is skipped,
naming that ritual: Summon makes the target file again. Any other
NotImplementedError fails the test: a ritual the compiler refused ('was
left out of'), a ritual no sigil file lists, and a stub. No QRangeModel can be made from Python (its constructors are templates), so
no QRangeModelImplBase Qt filled in reaches a test: the functions it
fills in are checked on the Python side, through a stand-in for the C++
object that notes each ritual called, and on a QRangeModelImplBase
Python made, which they refuse.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Tuple


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none is made yet, as the tests of widgets run after these in the same
  process want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


#  What 'Rituals' says when a ritual is not built here yet: its target
#  file is older than its ritual file, its part is not installed here,
#  its target file was not built here, or it stands between Qt's own
#  '#if' lines that do not hold here. Anything else, as a ritual the
#  compiler refused ('was left out of'), one no sigil file lists, or a
#  stub, fails the test.
NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
    "between Qt's own '#if' lines",
)


class _Stopped(Exception):
  """Raised by '_NotedUgly' in the place of a ritual giving an address,
  which the stand-in has no C++ object for."""


class _NotedUgly:
  """Stands for the C++ object of a QRangeModelImplBase Qt filled in:
  notes each ritual called and what it was given, writes 'version' where
  the ritual of 'interfaceVersion' is handed its 'int', gives a number
  where a ritual gives one, and stops a ritual giving an address."""

  #  The rituals that give the address of a new C++ object, which Python
  #  would take over.
  __giving_addresses__ = tuple(
      'ritual_cute_range_model_impl_%s' % name for name in (
          'data', 'header_data', 'index', 'item_data', 'match',
          'mime_types', 'parent', 'sibling'))

  def __init__(self, version: int) -> None:
    """Nothing called yet; the implementation tells 'version'."""
    self.version = version
    self.calls = []  # type: List[Tuple[str, tuple]]

  def call(self, ritual: str, *args: Any) -> Any:
    """Notes the call, and gives what the stand-in gives for it."""
    self.calls.append((ritual, args))
    if ritual.endswith('_interface_version'):
      ctypes.c_int.from_address(args[0]).value = self.version
      return None
    if ritual.endswith(('_flags', '_actions', '_count')):
      return 3
    if ritual in self.__giving_addresses__:
      raise _Stopped
    return None


class TestGaps20261212Core1(BaseTest):
  """The gaps of group core1, covered by hand on 2026-12-12."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _needs(self, *names: str) -> None:
    """
    Skips the test where the target file of QtCore here does not offer
    one of the rituals named because it is not built yet, naming it:
    the target file is older than the ritual file, or the ritual stands
    between Qt's own '#if' lines that do not hold here. A ritual the
    compiler refused here, which 'Rituals.getLeftOut' lists ('was left
    out of'), is no skip: the test calls it and fails. A name no sigil
    file of QtCore lists, as a misspelt one, fails the test at once.
    """
    from cutienator.occult import Rituals
    sigils = Rituals.getSigils('QtCore')
    unknown = [name for name in names if name not in sigils]
    if unknown:
      self.fail('no sigil file of QtCore lists %s' % ', '.join(unknown))
    missing = Rituals.getMissing('QtCore')
    leftOut = Rituals.getLeftOut('QtCore')
    for name in names:
      if name in missing and name not in leftOut:
        self.skipTest('needs the target files of the next four horsemen '
                      'run: %s' % name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QStringConverterBase.State  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _stateFlags(state: Any) -> int:
    """Gives the number of the flags a State holds, by the ritual of the
    data member, which the cute class has no attribute for."""
    return state.uglySide.call(
        'ritual_get_20QStringConverterBase5State5flags')

  def test_state_made_with_flags(self) -> None:
    """'State()' holds Qt's default flags and nothing else; 'State(f)'
    holds the flags given, a member or a combination."""
    from cutienator.QtCore import QStringConverterBase
    flag = QStringConverterBase.Flag
    state = QStringConverterBase.State()
    self.assertEqual(self._stateFlags(state), 0)
    self.assertEqual(state.internalState, 0)
    self.assertEqual(state.remainingChars, 0)
    self.assertEqual(state.invalidChars, 0)
    self.assertIsNone(state.clearFn)
    self.assertTrue(state.uglySide.isOwned())
    both = QStringConverterBase.State(flag.Stateless | flag.WriteBom)
    self.assertEqual(self._stateFlags(both), 5)
    one = QStringConverterBase.State(flag.ConvertInvalidToNull)
    self.assertEqual(self._stateFlags(one), 2)

  def test_state_moved_in(self) -> None:
    """'State(other)' takes over what 'other' holds, as C++ moves it:
    all but 'internalState', which Qt's move constructor leaves at 0;
    'other' keeps its flags and numbers."""
    from cutienator.QtCore import QStringConverterBase
    flag = QStringConverterBase.Flag
    other = QStringConverterBase.State(flag.Stateless)
    other.remainingChars = 3
    other.internalState = 7
    moved = QStringConverterBase.State(other)
    self.assertEqual(self._stateFlags(moved), 1)
    self.assertEqual(moved.remainingChars, 3)
    self.assertEqual(moved.internalState, 0)
    self.assertEqual(other.internalState, 7)
    self.assertEqual(other.remainingChars, 3)
    self.assertNotEqual(
        moved.uglySide.getAddress(), other.uglySide.getAddress())

  def test_state_refuses(self) -> None:
    """Flags of another enum, and anything but a State to move in, are
    refused; None, a number and text reach no form."""
    from cutienator.QtCore import Qt, QStringConverterBase, QVariant
    for wrong in (None, 5, 'x'):
      with self.assertRaises(DispatchException):
        QStringConverterBase.State(wrong)
    with self.assertRaises(TypeException):
      QStringConverterBase.State(Qt.AlignmentFlag.AlignLeft)
    with self.assertRaises(TypeException):
      QStringConverterBase.State(QVariant())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QCoreApplication.compressEvent  # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_compress_event_left_out(self) -> None:
    """'compressEvent' stays out, as it was taken out on 2026-12-08: it
    takes Qt's QPostEventList, a class Qt keeps out of its public API. The
    table of what is left out names it, so a class of Python writing it
    anew is refused, and no cute application has a function of the name."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QGuiApplication
    from cutienator.QtWidgets import QApplication
    self.assertIn('compressEvent',
                  QCoreApplication.__dict__['__virtual_left_out__'])
    self.assertNotIn('compressEvent', QCoreApplication.__virtual_functions__)
    for cls in (QCoreApplication, QGuiApplication, QApplication):
      self.assertNotIn('compressEvent', vars(cls))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QFutureWatcherBase  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _watcherClass() -> type:
    """Gives a class of Python built on QFutureWatcherBase, watching the
    QFutureInterfaceBase it is made with, as QFutureWatcher<T> watches
    its QFuture<T>."""
    from cutienator.QtCore import QFutureWatcherBase

    class Watcher(QFutureWatcherBase):
      """Watches one QFutureInterfaceBase."""

      def __init__(self, state: Any) -> None:
        """Keeps the future watched."""
        self.state = state
        QFutureWatcherBase.__init__(self)

      def futureInterface(self) -> Any:
        """Gives the future watched."""
        return self.state

    return Watcher

  def test_future_watcher_base_abstract(self) -> None:
    """QFutureWatcherBase itself is refused by worktoy: 'futureInterface'
    is an abstract method. Its Cute++ class takes it over."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtCore import QFutureWatcherBase
    with self.assertRaises(MissingImplementation):
      QFutureWatcherBase()
    self.assertIsNone(
        QFutureWatcherBase.__dict__.get('__virtual_left_out__', None))
    self.assertEqual(QFutureWatcherBase.__take_ritual__,
                     'ritual_take_QFutureWatcherBase')
    keys = [key for key, _, _ in
            QFutureWatcherBase.__virtual_functions__['futureInterface']]
    self.assertEqual(keys, [
        '_ZNK18QFutureWatcherBase15futureInterfaceEv',
        '_ZN18QFutureWatcherBase15futureInterfaceEv'])

  def test_future_watcher_watches(self) -> None:
    """A watcher of Python reads the future its 'futureInterface' gives,
    and tells what it reports, once connected to it."""
    self._needs(
        'ritual_ZN18QFutureWatcherBaseC1EP7QObject',
        'ritual_take_QFutureWatcherBase',
        'ritual_method_list_QFutureWatcherBase')
    from cutienator.QtCore import (QCoreApplication,
                                   QFutureInterfaceBase)
    state = QFutureInterfaceBase()
    watcher = self._watcherClass()(state)
    self.assertFalse(watcher.isStarted())
    self.assertFalse(watcher.isFinished())
    heard = []
    watcher.started.connect(lambda: heard.append('started'))
    watcher.finished.connect(lambda: heard.append('finished'))
    watcher.connectOutputInterface()
    state.reportStarted()
    state.reportFinished()
    QCoreApplication.sendPostedEvents(watcher, 0)
    self.assertEqual(heard, ['started', 'finished'])
    self.assertTrue(watcher.isStarted())
    self.assertTrue(watcher.isFinished())
    watcher.disconnectOutputInterface()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSequentialIterator, QtMetaContainerPrivate.SequentialIterator  # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _numbers() -> Any:
    """Gives a QList of int holding 3, 4, 5."""
    from cutienator.QtCore import QList
    numbers = QList[int]()
    for number in (3, 4, 5):
      numbers.append(number)
    return numbers

  def test_sequential_iterator_walks(self) -> None:
    """'for value in it' reads '*it' and steps to the end of the
    iterable it came from, on a copy: 'it' stays where it is."""
    self._needs(
        'ritual_cute_sequential_iterator_value',
        'ritual_cute_sequential_iterator_step',
        'ritual_cute_sequential_iterator_equals_iterator',
        'ritual_cute_sequential_iterator_equals_meta_iterator')
    from cutienator.QtCore import (QList, QMetaSequence, QMetaType,
                                   QSequentialIterable,
                                   QSequentialIterator,
                                   QtMetaContainerPrivate)
    numbers = self._numbers()
    meta = QMetaSequence.fromContainer(QList[int])
    metaType = QMetaType.fromType(QList[int])
    iterable = QSequentialIterable(
        meta, metaType, numbers.uglySide.getAddress())
    begin = iterable.mutableBegin()
    walked = [each.value() for each in begin]
    self.assertEqual(walked, [3, 4, 5])
    self.assertEqual([each.value() for each in begin], [3, 4, 5])
    self.assertEqual([each.value() for each in iterable.mutableEnd()], [])
    sequence = QtMetaContainerPrivate.Sequence(
        meta, metaType, numbers.uglySide.getAddress())
    fromMeta = QSequentialIterator(sequence.mutableBegin())
    walked = [each.value() for each in fromMeta]
    self.assertEqual(walked, [3, 4, 5])

  def test_meta_sequential_iterator_walks(self) -> None:
    """As for QSequentialIterator, on a QtMetaContainerPrivate.Sequence."""
    self._needs(
        'ritual_cute_meta_sequential_iterator_value',
        'ritual_cute_meta_sequential_iterator_step',
        'ritual_cute_meta_sequential_iterator_equals')
    from cutienator.QtCore import (QList, QMetaSequence, QMetaType,
                                   QtMetaContainerPrivate)
    numbers = self._numbers()
    sequence = QtMetaContainerPrivate.Sequence(
        QMetaSequence.fromContainer(QList[int]),
        QMetaType.fromType(QList[int]), numbers.uglySide.getAddress())
    begin = sequence.mutableBegin()
    walked = [each.value() for each in begin]
    self.assertEqual(walked, [3, 4, 5])
    copied = QtMetaContainerPrivate.SequentialIterator(begin)
    self.assertEqual([each.value() for each in copied], [3, 4, 5])
    self.assertEqual([each.value() for each in sequence.mutableEnd()], [])

  def test_iterators_with_no_iterable_refused(self) -> None:
    """An iterator Python knows no iterable of has no known end: its walk
    is refused at once, with a RuntimeError, as the associative iterators
    refuse theirs."""
    from cutienator.QtCore import (QList, QMetaSequence, QMetaType,
                                   QSequentialIterable,
                                   QSequentialIterator,
                                   QtMetaContainerPrivate)
    numbers = self._numbers()
    meta = QMetaSequence.fromContainer(QList[int])
    metaType = QMetaType.fromType(QList[int])
    iterable = QSequentialIterable(
        meta, metaType, numbers.uglySide.getAddress())
    begin = iterable.mutableBegin()
    loose = QSequentialIterator._cuteAnew(begin.uglySide.getAddress())
    with self.assertRaises(RuntimeError):
      iter(loose)
    sequence = QtMetaContainerPrivate.Sequence(
        meta, metaType, numbers.uglySide.getAddress())
    metaBegin = sequence.mutableBegin()
    metaLoose = QtMetaContainerPrivate.SequentialIterator._cuteAnew(
        metaBegin.uglySide.getAddress())
    with self.assertRaises(RuntimeError):
      iter(metaLoose)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QVariant.Private  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _private(variant: Any) -> Any:
    """Gives the cute QVariant::Private inside 'variant', by 'data_ptr'."""
    return variant.data_ptr()

  def test_data_ptr_reads_private_in_place(self) -> None:
    """'data_ptr()' gives a QVariant::Private, not the QVariant at the
    same address, standing for the one inside, holding the QVariant."""
    import gc
    from cutienator.QtCore import QMetaType, QVariant
    variant = QVariant(5)
    inside = variant.data_ptr()
    self.assertIsInstance(inside, QVariant.Private)
    self.assertIsNot(inside, variant)
    self.assertEqual(
        inside.uglySide.getAddress(), variant.uglySide.getAddress())
    self.assertFalse(inside.uglySide.isOwned())
    self.assertTrue(inside.type() == QMetaType.fromType(int))
    del variant
    gc.collect()
    self.assertEqual(inside.get(int), 5)

  def test_private_get(self) -> None:
    """'get(T)' gives a copy of the value held, as 'get<T>()' reads it."""
    from cutienator.QtCore import QList, QPoint, QVariant
    whole, text, number = QVariant(5), QVariant('abc'), QVariant(2.5)
    truth = QVariant(True)
    self.assertEqual(self._private(whole).get(int), 5)
    self.assertEqual(self._private(text).get(str), 'abc')
    self.assertEqual(self._private(number).get(float), 2.5)
    self.assertIs(self._private(truth).get(bool), True)
    point = QVariant.fromValue(QPoint(3, 4))
    got = self._private(point).get(QPoint)
    self.assertIsInstance(got, QPoint)
    self.assertEqual((got.x(), got.y()), (3, 4))
    numbers = QList[int]()
    numbers.append(7)
    held = QVariant.fromValue(numbers)
    self.assertEqual(list(self._private(held).get(QList[int])), [7])

  def test_private_get_refuses(self) -> None:
    """Another type than the one held, nothing held, and no class are
    refused, where C++ would read memory as what it is not."""
    from cutienator.QtCore import QPoint, QVariant
    whole, empty = QVariant(5), QVariant()
    for wrong in (float, str, bool, QPoint):
      with self.assertRaises(TypeError):
        self._private(whole).get(wrong)
    with self.assertRaises(TypeError):
      self._private(empty).get(int)
    with self.assertRaises(TypeException):
      self._private(whole).get(5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRangeModelImplBase  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _filledInCalls() -> Dict[str, Callable]:
    """Gives a call of each of the 31 functions Qt's QRangeModelImpl
    fills in, by name, each taking the QRangeModelImplBase."""
    from cutienator.QtCore import QList, QMap, QModelIndex
    from cutienator.QtCore import QModelRoleDataSpan, Qt, QVariant
    index, value = QModelIndex(), QVariant(1)
    action, order = Qt.DropAction.CopyAction, Qt.SortOrder.AscendingOrder
    actions = Qt.DropAction.CopyAction | Qt.DropAction.MoveAction
    flags = Qt.MatchFlag.MatchExactly
    horizontal = Qt.Orientation.Horizontal
    return {
        'adjustSupportedDragActions':
            lambda impl: impl.adjustSupportedDragActions(actions),
        'adjustSupportedDropActions':
            lambda impl: impl.adjustSupportedDropActions(actions),
        'canDropMimeData':
            lambda impl: impl.canDropMimeData(None, action, 0, 0, index),
        'clearItemData': lambda impl: impl.clearItemData(index),
        'columnCount': lambda impl: impl.columnCount(index),
        'data': lambda impl: impl.data(index, Qt.ItemDataRole.ToolTipRole),
        'dropMimeData':
            lambda impl: impl.dropMimeData(None, action, 0, 0, index),
        'flags': lambda impl: impl.flags(index),
        'headerData': lambda impl: impl.headerData(0, horizontal, 0),
        'index': lambda impl: impl.index(1, 2, index),
        'insertColumns': lambda impl: impl.insertColumns(0, 1, index),
        'insertRows': lambda impl: impl.insertRows(0, 1, index),
        'interfaceVersion': lambda impl: impl.interfaceVersion(),
        'invalidateCaches': lambda impl: impl.invalidateCaches(),
        'itemData': lambda impl: impl.itemData(index),
        'match': lambda impl: impl.match(index, 0, value, 1, flags),
        'mimeData': lambda impl: impl.mimeData(QList[QModelIndex]()),
        'mimeTypes': lambda impl: impl.mimeTypes(),
        'moveColumns': lambda impl: impl.moveColumns(index, 0, 1, index, 2),
        'moveRows': lambda impl: impl.moveRows(index, 0, 1, index, 2),
        'multiData':
            lambda impl: impl.multiData(index, QModelRoleDataSpan()),
        'parent': lambda impl: impl.parent(index),
        'removeColumns': lambda impl: impl.removeColumns(0, 1, index),
        'removeRows': lambda impl: impl.removeRows(0, 1, index),
        'rowCount': lambda impl: impl.rowCount(index),
        'setAutoConnectPolicy': lambda impl: impl.setAutoConnectPolicy(),
        'setData': lambda impl: impl.setData(index, value, 2),
        'setHeaderData':
            lambda impl: impl.setHeaderData(0, horizontal, value, 0),
        'setItemData':
            lambda impl: impl.setItemData(index, QMap[int, QVariant]()),
        'sibling': lambda impl: impl.sibling(1, 2, index),
        'sort': lambda impl: impl.sort(0, order),
    }

  def _noted(self, version: int, call: Callable) -> Tuple[Any, list]:
    """Gives what 'call' gives on a QRangeModelImplBase Qt filled in,
    standing for one that tells 'version', and the rituals it reached."""
    from cutienator.QtCore import QRangeModelImplBase
    impl = object.__new__(QRangeModelImplBase)
    ugly = _NotedUgly(version)
    given = None
    with mock.patch.object(QRangeModelImplBase, 'uglySide',
                           new_callable=mock.PropertyMock,
                           return_value=ugly):
      try:
        given = call(impl)
      except _Stopped:
        pass
    return given, ugly.calls

  def test_range_model_impl_made_by_python_refuses(self) -> None:
    """Each of the 31 functions is refused on a QRangeModelImplBase
    Python made, which no QRangeModelImpl filled in, before C++."""
    from cutienator.QtCore import QRangeModelImplBase
    calls = self._filledInCalls()
    self.assertEqual(len(calls), 31)
    bare = QRangeModelImplBase(None)
    for name, call in calls.items():
      with self.assertRaises(TypeError, msg=name):
        call(bare)

  def test_range_model_impl_reaches_its_rituals(self) -> None:
    """On one Qt filled in, each function reaches its own ritual; one Qt
    added in 6.11 or 6.12 asks 'interfaceVersion' first."""
    later = ('adjustSupportedDragActions', 'adjustSupportedDropActions',
             'canDropMimeData', 'dropMimeData', 'match', 'mimeData',
             'mimeTypes', 'multiData', 'sort')
    for name, call in self._filledInCalls().items():
      _, calls = self._noted(0x060C00, call)
      reached = [ritual for ritual, _ in calls]
      snake = ''.join(
          '_' + letter.lower() if letter.isupper() else letter
          for letter in name)
      own = 'ritual_cute_range_model_impl_%s' % snake
      if name in later:
        self.assertEqual(reached, [
            'ritual_cute_range_model_impl_interface_version', own], name)
      else:
        self.assertEqual(reached, [own], name)

  def test_range_model_impl_numbers_handed(self) -> None:
    """Enums and flags reach the ritual as their numbers, and come back
    as members; 'interfaceVersion' gives what Qt wrote."""
    from cutienator.QtCore import QModelIndex, Qt
    calls = self._filledInCalls()
    given, noted = self._noted(0x060C00, calls['flags'])
    self.assertEqual(given, Qt.ItemFlags(3))
    given, noted = self._noted(
        0x060C00, calls['adjustSupportedDragActions'])
    self.assertEqual(given, Qt.DropActions(3))
    self.assertEqual(noted[-1][1], (3,))
    given, noted = self._noted(0x060C00, calls['sort'])
    self.assertEqual(noted[-1][1], (0, 0))
    given, _ = self._noted(0x060B05, calls['interfaceVersion'])
    self.assertEqual(given, 0x060B05)
    index = QModelIndex()
    given, noted = self._noted(0x060C00, lambda impl: impl.data(index, 263))
    self.assertEqual(noted[-1][1][1], 263)
    given, noted = self._noted(
        0x060C00, lambda impl: impl.data(index, Qt.ItemDataRole.UserRole))
    self.assertEqual(noted[-1][1][1], 256)

  def test_range_model_impl_older_refuses_later(self) -> None:
    """On an implementation written for an older Qt, a function Qt added
    to the table later is refused; the others run."""
    calls = self._filledInCalls()
    for name in ('sort', 'match', 'mimeTypes', 'canDropMimeData'):
      with self.assertRaises(RuntimeError, msg=name):
        self._noted(-1, calls[name])
    with self.assertRaises(RuntimeError):
      self._noted(0x060A00, calls['multiData'])
    self._noted(0x060B00, calls['multiData'])
    _, noted = self._noted(-1, calls['rowCount'])
    self.assertEqual(len(noted), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QBitArray.bits and QBitArray.fromBits  # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_bit_array_bits_whole(self) -> None:
    """'bits()' gives every byte of the bits, '(size() + 7) // 8' of
    them, a zero byte among them included, and None for an empty array;
    'fromBits(data, size)' reads 'size' bits back."""
    from cutienator.QtCore import QBitArray
    odd = QBitArray(11)
    for at in (0, 9, 10):
      odd.setBit(at)
    self.assertEqual(odd.bits(), b'\x01\x06')
    high = QBitArray(16)
    high.setBit(15)
    self.assertEqual(high.bits(), b'\x00\x80')
    self.assertIsNone(QBitArray().bits())
    for one in (odd, high):
      back = QBitArray.fromBits(one.bits(), one.size())
      self.assertEqual(back.size(), one.size())
      self.assertTrue(back == one)
    made = QBitArray.fromBits(b'\xff\x01', 16)
    self.assertEqual(made.size(), 16)
    self.assertEqual([made.testBit(at) for at in range(16)],
                     [True] * 9 + [False] * 7)
    self.assertEqual(QBitArray.fromBits(b'', 0).size(), 0)

  def test_bit_array_from_bits_refuses(self) -> None:
    """Fewer bytes than the bits asked for, and a number of bits below
    0, are refused before C++; so are the form with no number of bits,
    None for the bytes and a number of bits that is no whole number."""
    from cutienator.QtCore import QBitArray
    for data, size in ((b'\x01', 9), (b'', 1), (b'', -1)):
      with self.assertRaises(ValueError):
        QBitArray.fromBits(data, size)
    for args in ((b'\x01',), (None, 8), (b'\x01', 1.5)):
      with self.assertRaises(DispatchException):
        QBitArray.fromBits(*args)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Stubs that stay  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_stubs_say_what_would_cover_them(self) -> None:
    """The items that stay stubs raise NotImplementedError saying what
    would cover them."""
    from cutienator.QtCore import (QBitArray, QRangeModel,
                                   QRangeModelImplBase, QVariant)
    for call, word in (
        (lambda: QRangeModel(), 'What would cover it'),
        (lambda: QRangeModel(), "'QRangeModel(QList[str](...))'"),
        (lambda: QVariant.Private.hasAlwaysBeenAbleToUseInternalSpace(
            int), 'What would cover it'),
        (lambda: QRangeModelImplBase.blockDataChangedDispatch(),
         'What would cover it'),
        (lambda: QRangeModelImplBase.blockDataChangedDispatch(),
         "'_requireFilledIn'"),
        (lambda: QBitArray.data_ptr(), 'QArrayDataPointer<char>'),
    ):
      with self.assertRaises(NotImplementedError) as caught:
        call()
      self.assertIn(word, str(caught.exception))
