"""
TestGaps20261212Core2 tests the gap items of group "core2" of
tmp/keep/stubs/gap_items_20261212.tsv, written by hand on 2026-12-12:
QOperatingSystemVersionBase.isAnyOfType through an object, QUrl.data_ptr,
QMetaType.registerConverterFunction and registerMutableViewFunction,
QStringEncoder.finalize, the walks and values of QAssociativeIterator,
QAssociativeConstIterator and the two of QtMetaContainerPrivate,
QFuture.takeResult, QObjectData() and QAbstractEventDispatcherV2(); and
that each item left a stub says so and names its road. They run against
the real target files. Where a check stands on a ritual written by hand
on 2026-12-12, which the target files here do not have yet, it is
skipped, naming the ritual: the four horsemen build them. Every refusal
that reaches no ritual is checked before.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import os
import sys
import tempfile
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  The words of 'Rituals.callFrom' for a ritual the target files here do
#  not offer: of a part not installed here, of a target file not built
#  here or built before its ritual file last changed, or between Qt's own
#  '#if' lines that do not hold here.
NOT_BUILT = ('is not offered by', 'which is not installed here',
             'was not built here', "between Qt's own '#if' lines")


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


class TestGaps20261212Core2(BaseTest):
  """The gap items of group "core2", by hand."""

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

  def _orSkip(self, call: Callable, *rituals: str) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on one
    of 'rituals', written by hand on 2026-12-12, which the target files
    here do not offer yet, naming it: of a part not installed here, of a
    target file not built here or built before its ritual file last
    changed, or between Qt's own '#if' lines that do not hold here. Any
    other NotImplementedError is raised as it is, and fails the test:
    one of a ritual no sigil file lists, one Summon left out of a target
    file, as the compiler or the linker refused it, or a stub's."""
    try:
      return call()
    except NotImplementedError as missing:
      said = str(missing)
      named = [one for one in rituals if "'%s'" % one in said]
      if not named or not any(words in said for words in NOT_BUILT):
        raise
      self.skipTest('needs %s, which the target files here do not have '
                    'yet: the next four horsemen run builds it' % named[0])

  def _words(self) -> Any:
    """A QMap[str, str] of three words, 'a' to 'x', 'b' to 'y' and 'c' to
    'z', with its QMetaAssociation and its QMetaType."""
    from cutienator.QtCore import QMap, QMetaAssociation, QMetaType
    Map = QMap[str, str]
    words = Map()
    for key, value in (('a', 'x'), ('b', 'y'), ('c', 'z')):
      words.insert(key, value)
    return (
        words, QMetaAssociation.fromContainer(Map), QMetaType.fromType(Map))

  @staticmethod
  def _texts(values: Any) -> list:
    """The texts of cute QVariants."""
    return [value.toString() for value in values]

  def _assertRoad(self, owner: type, name: str) -> None:
    """A stub that stays raises NotImplementedError, and its docstring
    names the road that would cover it."""
    function = getattr(owner, name)
    self.assertIn('road', (function.__doc__ or '').lower())
    with self.assertRaises(NotImplementedError) as caught:
      function()
    self.assertIn("'%s.%s'" % (owner.__name__, name), str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QOperatingSystemVersionBase  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_is_any_of_type_through_an_object(self) -> None:
    """The static 'isAnyOfType(types, type)' is called through an object
    as well, as C++ lets it be; the object itself is not asked."""
    from cutienator.QtCore import QOperatingSystemVersionBase
    OSType = QOperatingSystemVersionBase.OSType
    version = QOperatingSystemVersionBase.current()
    self.assertTrue(
        version.isAnyOfType([OSType.IOS, OSType.MacOS], OSType.IOS))
    self.assertFalse(version.isAnyOfType([OSType.IOS], OSType.MacOS))
    self.assertFalse(version.isAnyOfType([], version.type()))
    self.assertTrue(
        version.isAnyOfType([version.type()], version.type()))
    #  The bound one of a single argument still asks the object.
    self.assertTrue(version.isAnyOfType([version.type()]))
    with self.assertRaises(TypeException):
      version.isAnyOfType([5], OSType.IOS)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QUrl  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_url_data_ptr(self) -> None:
    """'data_ptr' of a QUrl is a stub that says why, as that of QUrlQuery
    and of the other classes (the ledger's P40 and P70, 2026-12-13): Qt
    marks it internal, and its pointer to its own data is nothing for
    Python. A copy still shares until one of the two is changed, which
    their own functions show."""
    from cutienator.QtCore import QUrl
    url = QUrl('https://qt.io/a')
    with self.assertRaises(NotImplementedError) as caught:
      url.data_ptr()
    self.assertIn('Qt marks the function internal', str(caught.exception))
    copy = QUrl(url)
    copy.setPath('/b')
    self.assertEqual(url.path(), '/a')
    self.assertEqual(copy.path(), '/b')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaType  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_register_converter_function(self) -> None:
    """A function of Python Qt calls with the two addresses, writing the
    bytes of the converted value; held until it is unregistered."""
    from cutienator.QtCore import QMetaType, QPoint, QSize, QVariant
    pointType, sizeType = QMetaType.fromType(QPoint), QMetaType.fromType(
        QSize)
    calls = []

    def scale(source: int, target: int) -> bool:
      """QPoint(x, y) to QSize(10 x, 10 y), by their two ints."""
      calls.append((source, target))
      for offset in (0, 4):
        ctypes.c_int.from_address(target + offset).value = 10 * (
            ctypes.c_int.from_address(source + offset).value)
      return True

    self.assertFalse(
        QMetaType.hasRegisteredConverterFunction(pointType, sizeType))
    self.assertTrue(
        QMetaType.registerConverterFunction(scale, pointType, sizeType))
    try:
      self.assertTrue(
          QMetaType.hasRegisteredConverterFunction(pointType, sizeType))
      box = QVariant.fromValue(QPoint(3, 4))
      self.assertTrue(box.convert(sizeType))
      self.assertEqual(box.value(QSize).width(), 30)
      self.assertEqual(box.value(QSize).height(), 40)
      self.assertEqual(len(calls), 1)
      #  Qt keeps the one it has.
      self.assertFalse(
          QMetaType.registerConverterFunction(scale, pointType, sizeType))
    finally:
      QMetaType.unregisterConverterFunction(pointType, sizeType)
    self.assertFalse(
        QMetaType.hasRegisteredConverterFunction(pointType, sizeType))
    self.assertEqual(len(QMetaType.__converter_functions__), 0)

  def test_register_converter_function_refusals(self) -> None:
    """What cannot be called is refused; an answer that is no bool is
    raised where Python was."""
    from cutienator.QtCore import QMetaType, QPoint, QSize, QVariant
    pointType, sizeType = QMetaType.fromType(QPoint), QMetaType.fromType(
        QSize)
    with self.assertRaises(TypeException):
      QMetaType.registerConverterFunction(5, pointType, sizeType)
    QMetaType.registerConverterFunction(
        lambda source, target: 1, pointType, sizeType)
    try:
      with self.assertRaises(TypeException):
        QVariant.fromValue(QPoint(1, 2)).convert(sizeType)
    finally:
      QMetaType.unregisterConverterFunction(pointType, sizeType)

  def test_register_mutable_view_function(self) -> None:
    """A function of Python Qt calls with the address of the value, which
    it may change, and that of the view it writes."""
    from cutienator.QtCore import QMetaType, QPoint, QSize
    pointType, sizeType = QMetaType.fromType(QPoint), QMetaType.fromType(
        QSize)

    def view(source: int, target: int) -> bool:
      """Steps x of the QPoint and views it as QSize(x, 0)."""
      x = ctypes.c_int.from_address(source)
      x.value += 1
      ctypes.c_int.from_address(target).value = x.value
      ctypes.c_int.from_address(target + 4).value = 0
      return True

    self.assertTrue(
        QMetaType.registerMutableViewFunction(view, pointType, sizeType))
    try:
      self.assertTrue(
          QMetaType.hasRegisteredMutableViewFunction(pointType, sizeType))
      point = (ctypes.c_int * 2)(7, 9)
      size = (ctypes.c_int * 2)(-1, -1)
      self.assertTrue(QMetaType.view(pointType, point, sizeType, size))
      self.assertEqual(list(point), [8, 9])
      self.assertEqual(list(size), [8, 0])
      self.assertFalse(
          QMetaType.registerMutableViewFunction(view, pointType, sizeType))
    finally:
      QMetaType.unregisterMutableViewFunction(pointType, sizeType)
    self.assertFalse(
        QMetaType.hasRegisteredMutableViewFunction(pointType, sizeType))
    self.assertEqual(len(QMetaType.__mutable_view_functions__), 0)
    with self.assertRaises(TypeException):
      QMetaType.registerMutableViewFunction(None, pointType, sizeType)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QStringEncoder   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_finalize(self) -> None:
    """The three members of Qt's FinalizeResult, in Qt's order; the
    encoder starts over after it."""
    from cutienator.QtCore import QStringConverter, QStringEncoder
    Error = QStringConverter.FinalizeResultError
    latin = QStringEncoder(QStringConverter.Encoding.Latin1)
    latin.encode('a\u20acb')
    self.assertEqual(
        self._orSkip(latin.finalize, 'ritual_cute_string_encoder_finalize'),
        (None, 1, Error.InvalidCharacters))
    self.assertEqual(latin.finalize(), (None, 0, Error.NoError))
    utf8 = QStringEncoder(QStringConverter.Encoding.Utf8)
    utf8.encode('abc')
    memory = bytearray(8)
    place = ctypes.addressof((ctypes.c_char * 8).from_buffer(memory))
    #  Nothing was kept, so nothing is written, and 'next' is 'out'.
    self.assertEqual(utf8.finalize(memory, 8), (place, 0, Error.NoError))
    self.assertEqual(utf8.finalize(None, 0), (None, 0, Error.NoError))
    self.assertEqual(bytes(memory), bytes(8))

  def test_finalize_refusals(self) -> None:
    """Nothing reaches C++ where Qt would write past the memory."""
    from cutienator.QtCore import QStringConverter, QStringEncoder
    encoder = QStringEncoder(QStringConverter.Encoding.Utf8)
    with self.assertRaises(ValueError):
      encoder.finalize(bytearray(4), 8)
    with self.assertRaises(ValueError):
      encoder.finalize(bytearray(4), -1)
    with self.assertRaises(TypeError):
      encoder.finalize(b'read only', 2)
    #  A bool is no number of bytes, though Python takes it as an int.
    with self.assertRaises(TypeException):
      encoder.finalize(bytearray(4), True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Associative iterators  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_associative_const_iterator_walk(self) -> None:
    """From where the iterator stands to the end, on a copy, of either
    iterable; one standing on none is refused at once."""
    from cutienator.QtCore import (QAssociativeConstIterator,
                                   QAssociativeIterable, QVariant,
                                   QtMetaContainerPrivate)
    words, association, metaType = self._words()
    iterable = QAssociativeIterable(
        association, metaType, words._addressOf(words))
    begin = iterable.constBegin()
    #  Standing on no iterable, its end is not known: refused at once.
    with mock.patch.object(begin, '__stands_on__', None):
      with self.assertRaises(RuntimeError):
        iter(begin)
    self.assertEqual(self._texts(self._orSkip(
        lambda: list(begin), 'ritual_cute_associative_const_iterator_equals',
        'ritual_cute_associative_const_iterator_step')), ['x', 'y', 'z'])
    self.assertEqual(begin.key().toString(), 'a')
    found = iterable.find(QVariant('b'))
    self.assertEqual(self._texts(found), ['y', 'z'])
    self.assertEqual(list(iterable.constEnd()), [])
    meta = QtMetaContainerPrivate.Association(
        association, metaType, words._addressOf(words))
    other = QAssociativeConstIterator(meta.constBegin())
    self.assertEqual(self._texts(other), ['x', 'y', 'z'])

  def test_associative_iterator_value_and_walk(self) -> None:
    """Qt's value() taken as a QVariant; the walk as the const one."""
    from cutienator.QtCore import (QAssociativeIterable,
                                   QAssociativeIterator,
                                   QtMetaContainerPrivate)
    words, association, metaType = self._words()
    iterable = QAssociativeIterable(
        association, metaType, words._addressOf(words))
    begin = iterable.mutableBegin()
    with mock.patch.object(begin, '__stands_on__', None):
      with self.assertRaises(RuntimeError):
        iter(begin)
    self.assertEqual(self._orSkip(
        begin.value, 'ritual_cute_associative_iterator_value').toString(),
        'x')
    self.assertEqual(self._texts(self._orSkip(
        lambda: list(begin), 'ritual_cute_associative_iterator_equals',
        'ritual_cute_associative_iterator_read',
        'ritual_cute_associative_iterator_step')), ['x', 'y', 'z'])
    self.assertEqual(begin.key().toString(), 'a')
    meta = QtMetaContainerPrivate.Association(
        association, metaType, words._addressOf(words))
    other = QAssociativeIterator(meta.mutableBegin())
    self.assertEqual(self._texts(other), ['x', 'y', 'z'])
    self.assertEqual(list(iterable.mutableEnd()), [])

  def test_meta_associative_iterators(self) -> None:
    """QtMetaContainerPrivate's two iterators of an Association."""
    from cutienator.QtCore import QtMetaContainerPrivate
    words, association, metaType = self._words()
    meta = QtMetaContainerPrivate.Association(
        association, metaType, words._addressOf(words))
    constant = meta.constBegin()
    mutable = meta.mutableBegin()
    for one in (constant, mutable):
      with mock.patch.object(one, '__stands_on__', None):
        with self.assertRaises(RuntimeError):
          iter(one)
    self.assertEqual(self._texts(self._orSkip(
        lambda: list(constant),
        'ritual_cute_meta_associative_const_iterator_equals',
        'ritual_cute_meta_associative_const_iterator_step')),
        ['x', 'y', 'z'])
    self.assertEqual(constant.key().toString(), 'a')
    self.assertEqual(self._orSkip(
        mutable.value,
        'ritual_cute_meta_associative_iterator_value').toString(), 'x')
    self.assertEqual(self._texts(self._orSkip(
        lambda: list(mutable),
        'ritual_cute_meta_associative_iterator_equals',
        'ritual_cute_meta_associative_iterator_step')), ['x', 'y', 'z'])
    self.assertEqual(mutable.key().toString(), 'a')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QFuture  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_take_result_of_a_void_future(self) -> None:
    """C++ declares no 'takeResult' for QFuture<void>: TypeError."""
    from cutienator.QtCore import QFuture
    with self.assertRaises(TypeError):
      QFuture().takeResult()

  def test_take_result(self) -> None:
    """The first result moved out; the future is no longer valid."""
    from cutienator.QtCore import QStringList
    from cutienator.QtHelp import QHelpEngineCore
    engine = QHelpEngineCore(os.path.join(self.folder.name, 'take.qhc'))
    self.assertTrue(engine.setupData())
    future = engine.requestIndex('')
    future.waitForFinished()
    self.assertTrue(future.isValid())
    taken = self._orSkip(
        future.takeResult, 'ritual_cute_future_take_result_help_index')
    self.assertIsInstance(taken, QStringList)
    self.assertFalse(future.isValid())
    with self.assertRaises(RuntimeError):
      future.takeResult()

  def test_future_stubs_name_their_road(self) -> None:
    """The function of QFuture left a stub, 'unwrap', says why and
    what covers it; 'then', 'onFailed' and 'onCanceled' are written
    since 2026-12-14 (the ledger's P90)."""
    from cutienator.QtCore import QFuture
    self._assertRoad(QFuture, 'unwrap')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QObjectData  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_object_data(self) -> None:
    """A QObjectData of the Cute++ class, every pointer and bit 0, which
    Python removes."""
    from cutienator.QtCore import QObjectData
    data = self._orSkip(QObjectData, 'ritual_ZN11QObjectDataC1Ev')
    self.assertIsNone(data.q_ptr)
    self.assertIsNone(data.parent)
    self.assertEqual(data.isWidget, 0)
    self.assertEqual(data.blockSig, 0)
    self.assertEqual(data.wasDeleted, 0)
    data.blockSig = 1
    self.assertEqual(data.blockSig, 1)
    #  Its QDynamicMetaObjectData is nullptr, which Qt would read.
    with self.assertRaises(RuntimeError):
      data.dynamicMetaObject()
    self.assertEqual(
        data.uglySide.getDeleteRitual(), 'ritual_ZN11QObjectDataD1Ev')
    del data
    gc.collect()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Stubs that stay   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_reverse_iterators_name_their_road(self) -> None:
    """rbegin, rend, crbegin, crend of the three views stay stubs whose
    road needs the table of late names of QtCore."""
    from cutienator.QtCore import QByteArrayView, QLatin1String, QStringView
    for owner in (QByteArrayView, QLatin1String, QStringView):
      for name in ('rbegin', 'rend', 'crbegin', 'crend'):
        self._assertRoad(owner, name)
    self.assertEqual(
        list(reversed(QByteArrayView.fromArray(b'abc'))), ['c', 'b', 'a'])

  def test_key_value_iterators_name_their_road(self) -> None:
    """QJsonObject's key-value iterators and ranges stay stubs."""
    from cutienator.QtCore import QJsonObject
    for name in ('keyValueBegin', 'keyValueEnd', 'constKeyValueBegin',
                 'constKeyValueEnd', 'asKeyValueRange'):
      self._assertRoad(QJsonObject, name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAbstractEventDispatcherV2   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _dispatchers() -> Tuple[type, type]:
    """Two classes of a program built on QAbstractEventDispatcherV2:
    'HalfDispatcher', writing the abstract methods of
    QAbstractEventDispatcher and of Qt's four new ones 'remainingTime'
    alone, and 'WholeDispatcher', built on it, writing the other three.
    Each call of the four is noted in 'calls' of HalfDispatcher."""
    from worktoy.dispatch import overload
    from cutienator.QtCore import (QAbstractEventDispatcher,
                                   QAbstractEventDispatcherV2, QObject, Qt)
    NoneType = type(None)

    class HalfDispatcher(QAbstractEventDispatcherV2):
      """Leaves three of Qt's four new abstract methods unwritten."""

      calls = []  # type: List[Tuple[Any, ...]]

      def processEvents(self, flags: Any) -> bool:
        """Runs nothing."""
        return False

      def registerSocketNotifier(self, notifier: Any) -> None:
        """Watches nothing."""

      def unregisterSocketNotifier(self, notifier: Any) -> None:
        """Watches nothing."""

      def unregisterTimers(self, object: Any) -> bool:
        """Has no timers to drop."""
        return True

      def wakeUp(self) -> None:
        """Sleeps never."""

      def interrupt(self) -> None:
        """Runs nothing to stop."""

      @overload(Qt.TimerId)
      def remainingTime(self, timerId: Any) -> int:
        """Two milliseconds, as nanoseconds."""
        HalfDispatcher.calls.append(('remainingTime', timerId.value))
        return 2000000

    class WholeDispatcher(HalfDispatcher):
      """Writes every abstract method Qt leaves open."""

      @overload(Qt.TimerId, int, Qt.TimerType, QObject)
      @overload(Qt.TimerId, int, Qt.TimerType, NoneType)
      def registerTimer(self, timerId: Any, interval: int, timerType: Any,
                        object: Any) -> None:
        """Notes the call."""
        HalfDispatcher.calls.append(
            ('registerTimer', timerId.value, interval, timerType, object))

      @overload(Qt.TimerId)
      def unregisterTimer(self, timerId: Any) -> bool:
        """Notes the call."""
        HalfDispatcher.calls.append(('unregisterTimer', timerId.value))
        return True

      @overload(QObject)
      @overload(NoneType)
      def timersForObject(self, object: Any) -> list:
        """One timer, 4711, coarse."""
        info = QAbstractEventDispatcher.TimerInfoV2()
        info.timerId = Qt.TimerId(4711)
        info.timerType = Qt.TimerType.CoarseTimer
        return [info]

    return HalfDispatcher, WholeDispatcher

  def test_event_dispatcher_v2_refusals(self) -> None:
    """No object is made of a class that leaves an abstract method Qt
    leaves open unwritten: worktoy refuses those of
    QAbstractEventDispatcher, '__init__' Qt's four new ones, naming
    each, before any C++ is reached."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtCore import QAbstractEventDispatcherV2
    Half, _ = self._dispatchers()
    with self.assertRaises(MissingImplementation) as caught:
      QAbstractEventDispatcherV2()
    self.assertIn("'wakeUp'", str(caught.exception))
    with self.assertRaises(MissingImplementation) as caught:
      Half()
    for label in ('registerTimer(TimerId, int, TimerType, QObject)',
                  'unregisterTimer(TimerId)', 'timersForObject(QObject)'):
      self.assertIn("'%s'" % label, str(caught.exception))
    self.assertNotIn('remainingTime', str(caught.exception))
    self.assertNotIn('road', QAbstractEventDispatcherV2.__init__.__doc__)

  def test_event_dispatcher_v2_made(self) -> None:
    """A dispatcher of Python: Qt's calls of its four new abstract
    methods reach the class of the program, the old ones of a timer as
    an int, final in Qt, by way of them, a span of time as nanoseconds;
    Python calling one on its own object is refused, as Qt has none; and
    a class writing 'registeredTimers' anew is refused."""
    from cutienator.QtCore import (QAbstractEventDispatcher,
                                   QAbstractEventDispatcherV2, QObject, Qt)
    Half, Whole = self._dispatchers()
    dispatcher = self._orSkip(
        Whole, 'ritual_ZN26QAbstractEventDispatcherV2C1EP7QObject')
    watched = QObject()
    coarse, precise = Qt.TimerType.CoarseTimer, Qt.TimerType.PreciseTimer
    del Half.calls[:]
    #  Qt's 'registerTimer(Qt::TimerId, Duration, ...)' of
    #  QAbstractEventDispatcher, and the old one of an int and milliseconds.
    QAbstractEventDispatcher.registerTimer(
        dispatcher, Qt.TimerId(4711), 250000000, coarse, watched)
    QAbstractEventDispatcherV2.registerTimer(
        dispatcher, 4712, 250, precise, None)
    self.assertEqual(Half.calls, [
        ('registerTimer', 4711, 250000000, coarse, watched),
        ('registerTimer', 4712, 250000000, precise, None)])
    self.assertEqual(QAbstractEventDispatcher.remainingTime(
        dispatcher, Qt.TimerId(4711)), 2000000)
    #  The old one gives whole milliseconds, rounded up by Qt.
    self.assertEqual(
        QAbstractEventDispatcherV2.remainingTime(dispatcher, 4711), 2)
    self.assertTrue(QAbstractEventDispatcher.unregisterTimer(
        dispatcher, Qt.TimerId(4711)))
    self.assertTrue(
        QAbstractEventDispatcherV2.unregisterTimer(dispatcher, 4712))
    self.assertEqual(Half.calls[2:], [
        ('remainingTime', 4711), ('remainingTime', 4711),
        ('unregisterTimer', 4711), ('unregisterTimer', 4712)])
    timers = QAbstractEventDispatcher.timersForObject(dispatcher, watched)
    self.assertEqual([one.timerId.value for one in timers], [4711])
    old = QAbstractEventDispatcherV2.registeredTimers(dispatcher, watched)
    self.assertEqual(
        [(one.timerId, one.timerType) for one in old], [(4711, coarse)])
    #  Qt has no function of its own for an abstract method.
    with self.assertRaises(NotImplementedError):
      QAbstractEventDispatcherV2.remainingTime(dispatcher, Qt.TimerId(1))

    class RefusedDispatcher(Whole):
      """Writes 'registeredTimers' anew, which Qt declares 'final'."""

      def registeredTimers(self, object: Any) -> list:
        """Never called by Qt."""
        return []

    with self.assertRaises(TypeError):
      RefusedDispatcher()
