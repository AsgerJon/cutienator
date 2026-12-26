"""
TestLastParts asks what was left of QtCore: timers by a number of one's own,
methods by their place in the list, a thread that is ended from outside, a
map through its meta-types, and small classes that are made and copied. By
hand: the lot of them take what Charon has not. What ends a program, or
changes it for good, runs in one of its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import os
import platform
import signal
import subprocess
import sys
import unittest
from typing import Any, List

from cutienator.QtCore import QAbstractEventDispatcher, QAbstractItemModel
from cutienator.QtCore import QAbstractProxyModel, QAbstractTableModel
from cutienator.QtCore import QBuffer, QByteArray, QCborArray, QCborMap
from cutienator.QtCore import QCborSimpleType, QCborValue
from cutienator.QtCore import QCborValueConstRef, QContiguousCacheData
from cutienator.QtCore import QCoreApplication
from cutienator.QtCore import QDebug, QDirListing, QFactoryInterface
from cutienator.QtCore import QIODevice, QJsonArray, QJsonObject
from cutienator.QtCore import QJsonParseError, QJsonValue
from cutienator.QtCore import QJsonValueConstRef, QJsonValueRef
from cutienator.QtCore import QLocationPermission, QMap, QMetaAssociation
from cutienator.QtCore import QMetaMethod, QMetaObject, QMetaSequence
from cutienator.QtCore import QMetaType, QModelIndex, QNoDebug, QObject
from cutienator.QtCore import QPermission, QPersistentModelIndex
from cutienator.QtCore import QPropertyNotifier, QPropertyObserver
from cutienator.QtCore import QRangeModelDetails, QSemaphore
from cutienator.QtCore import QSemaphoreReleaser, QStorageInfo, QString
from cutienator.QtCore import QStringConverter
from cutienator.QtCore import QStringConverterBase, QStringDecoder
from cutienator.QtCore import QStringEncoder, QStringList
from cutienator.QtCore import QTemporaryFile, QThread, QThreadStorageData
from cutienator.QtCore import QTextStream, QTextStreamManipulator, QTimer
from cutienator.QtCore import QUnhandledException, QUrl, QVariant
from cutienator.QtCore import QtMetaContainerPrivate, QtSharedPointer, Qt
from cutienator.QtCore import q20, qSetFieldWidth, qfloat16
from cutienator.cute import Slot
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

#  A dispatcher of a program is set before the application is there.
DISPATCHER = """
from cutienator.QtCore import QAbstractEventDispatcher, QCoreApplication
from tests.QtCore.test_dispatched import Own
own = Own()
QCoreApplication.setEventDispatcher(own)
app = QCoreApplication([])
print(QAbstractEventDispatcher.instance() is own)
"""
#  A type that is forgotten.
FORGOTTEN = """
from cutienator.QtCore import QCborKnownTags, QMetaType
one = QMetaType.fromType(QCborKnownTags)
print(one.isRegistered(), one.id() > 0, one.isRegistered())
print(QMetaType.fromName(b'QCborKnownTags').isValid())
QMetaType.unregisterMetaType(one)
print(QMetaType.fromName(b'QCborKnownTags').isValid())
"""
#  The last words of a program.
FATAL = """
import ctypes
from cutienator.QtCore import QLoggingCategory, QMessageLogger
hay = QLoggingCategory('hay')
make = ctypes.CFUNCTYPE(ctypes.c_void_p)(
    lambda: hay.uglySide.getAddress())
QMessageLogger().fatal(ctypes.cast(make, ctypes.c_void_p).value) << 'over'
"""


class Hearer(QObject):
  """Has a function named after a signal of what is inside of it."""

  def __init__(self) -> None:
    """Nothing is heard yet."""
    super().__init__()
    self.heard = []  # type: List[Any]

  @Slot(str)
  def on_inside_objectNameChanged(self, name: str) -> None:
    """The one inside has another name."""
    self.heard.append(name)


class Table(QAbstractTableModel):
  """Two rows of one."""

  def rowCount(self, parent: Any = None) -> int:
    """Two."""
    return 2

  def columnCount(self, parent: Any = None) -> int:
    """One."""
    return 1

  def data(self, index: QModelIndex, role: int = 0) -> Any:
    """Its place."""
    return QVariant(index.row())


class Through(QAbstractProxyModel):
  """Shows another model as it is."""

  def __init__(self, parent: Any) -> None:
    """It is in something."""
    super().__init__(parent)

  def mapToSource(self, index: QModelIndex) -> QModelIndex:
    """The same place there."""
    if not index.isValid():
      return QModelIndex()
    return self.createSourceIndex(
        index.row(), index.column(), index.internalPointer())

  def mapFromSource(self, index: QModelIndex) -> QModelIndex:
    """The same place here."""
    return self.createIndex(index.row(), index.column())

  def index(self, row: int, column: int, parent: Any = None) -> QModelIndex:
    """A place."""
    return self.createIndex(row, column)

  def parent(self, index: QModelIndex) -> QModelIndex:
    """Nothing is in anything."""
    return QModelIndex()

  def rowCount(self, parent: Any = None) -> int:
    """As many as there."""
    return self.sourceModel().rowCount()

  def columnCount(self, parent: Any = None) -> int:
    """As many as there."""
    return self.sourceModel().columnCount()


class TestLastParts(KeptTest):
  """What was left of QtCore."""

  @classmethod
  def setUpClass(cls) -> None:
    """Timers and events need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def program(self, text: str) -> Any:
    """Runs a program of its own, and gives how it ended and what it
    said."""
    done = subprocess.run(
        [sys.executable, '-B', '-c', text], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=60, env=dict(
            os.environ, PYTHONPATH=os.pathsep.join(filter(None, sys.path))))
    return done.returncode, done.stdout.decode(), done.stderr.decode()

  def test_timers_by_number(self) -> None:
    """The dispatcher Qt made, asked as before Qt 6.8: by plain numbers."""
    one, holder = QAbstractEventDispatcher.instance(), QObject()
    coarse = Qt.TimerType.CoarseTimer
    #  By then the time is given in billionths of a second.
    number = int(one.registerTimer(15 * 10 ** 9, coarse, holder).value)
    self.assertLessEqual(one.remainingTime(number), 16000)
    self.assertGreater(one.remainingTime(number), 0)
    info, = one.registeredTimers(holder)
    self.assertEqual(
        (info.timerId, info.interval, info.timerType),
        (number, 15000, coarse))
    self.assertTrue(one.unregisterTimer(number))
    self.assertEqual([*one.registeredTimers(holder)], [])
    one.registerTimer(number, 70000, coarse, holder)
    self.assertEqual(
        [each.interval for each in one.registeredTimers(holder)], [70000])
    self.assertTrue(one.unregisterTimers(holder))
    self.assertFalse(one.unregisterTimers(holder))
    empty = QAbstractEventDispatcher.TimerInfo()
    self.assertIsNotNone(empty.uglySide.getAddress())

  def test_dispatcher_set_before(self) -> None:
    """An application takes the dispatcher of the program."""
    code, said, wrong = self.program(DISPATCHER)
    self.assertEqual((code, said), (0, 'True\n'), wrong)

  def test_type_forgotten(self) -> None:
    """The name of a type is known until it is taken out."""
    code, said, wrong = self.program(FORGOTTEN)
    self.assertEqual(
        (code, said), (0, 'False True True\nTrue\nFalse\n'), wrong)

  @unittest.skipIf(os.name != 'posix', 'only here a signal ends it')
  def test_last_words(self) -> None:
    """What is fatal is said, and ends the program."""
    code, said, wrong = self.program(FATAL)
    self.assertEqual((code, said), (-signal.SIGABRT, ''))
    self.assertIn('hay: "over"', wrong)

  def test_methods_by_place(self) -> None:
    """Signals and slots by their places in the lists of their classes."""
    one, clock = QObject(), QTimer()
    clock.setInterval(50000)
    told = QMetaObject.staticMetaObject(QObject).indexOfSignal(
        'objectNameChanged(QString)')
    about = QMetaObject.staticMetaObject(QTimer)
    starts, stops = about.indexOfSlot('start()'), about.indexOfSlot('stop()')
    self.assertTrue(QMetaObject.connect(one, told, clock, starts))
    self.assertFalse(clock.isActive())
    one.setObjectName('x')
    self.assertTrue(clock.isActive())
    #  A number below 0 says that a class took it.
    call = QMetaObject.Call.InvokeMetaMethod
    self.assertLess(QMetaObject.metacall(
        clock, call, stops, (ctypes.c_void_p * 1)()), 0)
    self.assertFalse(clock.isActive())
    self.assertTrue(QMetaObject.disconnect(one, told, clock, starts))
    one.setObjectName('y')
    self.assertFalse(clock.isActive())

  def test_named_after_a_signal(self) -> None:
    """'on_inside_objectNameChanged' hears the one called 'inside'."""
    one, inside = Hearer(), QObject()
    inside.setParent(one)
    inside.setObjectName('inside')
    QMetaObject.connectSlotsByName(one)
    inside.setObjectName('other')
    self.assertEqual(one.heard, ['other'])

  def test_joined_by_methods(self) -> None:
    """Joined and parted by what 'QMetaMethod' stands for."""
    one, other = QObject(), QObject()
    about = QMetaObject.staticMetaObject(QObject)
    told = about.method(about.indexOfSignal('objectNameChanged(QString)'))
    ends = about.method(about.indexOfSlot('deleteLater()'))
    self.assertEqual(ends.methodType(), QMetaMethod.MethodType.Slot)
    self.assertTrue(QObject.connect(one, told, other, ends))
    self.assertTrue(QObject.disconnect(one, told, other, ends))
    self.assertFalse(QObject.disconnect(one, told, other, ends))

  def test_thread_ended(self) -> None:
    """A thread that only waits in Qt, more or less wanted, and ended from
    outside."""
    QThread.setTerminationEnabled(True)
    one = QThread()
    one.start()
    self.until(lambda: one.isRunning() and one.eventDispatcher())
    one.setPriority(QThread.Priority.LowPriority)
    self.assertEqual(one.priority(), QThread.Priority.LowPriority)
    one.terminate()
    self.assertTrue(one.wait(20000))
    self.assertTrue(one.isFinished())

  def test_models_asked_as_a_table(self) -> None:
    """A table has nothing below its rows; a proxy makes places of the model
    behind it."""
    table, holder = Table(), QObject()
    place = table.index(1, 0)
    kind = QAbstractTableModel
    self.assertFalse(kind.parent(table, place).isValid())
    self.assertFalse(kind.hasChildren(table, place))
    self.assertTrue(kind.hasChildren(table, QModelIndex()))
    one = Through(holder)
    self.assertIs(one.parent.__self__, one)
    one.setSourceModel(table)
    behind = one.mapToSource(one.index(1, 0))
    self.assertIs(behind.model(), table)
    self.assertEqual((behind.row(), behind.column()), (1, 0))
    self.assertEqual(one.data(one.index(1, 0)), 1)
    self.assertIsInstance(one, QAbstractItemModel)
    held = QPersistentModelIndex(place)
    self.assertEqual(
        held.constInternalPointer(), place.internalPointer())

  def test_map_through_its_types(self) -> None:
    """A map gone through and looked into by its QMetaAssociation, and a
    list by its QMetaSequence."""
    held = QMap[int, int]({1: 10, 2: 20})
    one = QtMetaContainerPrivate.Association(
        QMetaAssociation.fromContainer(QMap[int, int]),
        QMetaType.fromType(QMap[int, int]), held.uglySide.getAddress())
    first = one.begin()
    self.assertEqual((first.key(), first.value()), (1, 10))
    self.assertIsNotNone(one.end())
    self.assertEqual(one.find(QVariant(2)).value(), 20)
    self.assertEqual(one.constFind(QVariant(2)).value(), 20)
    items = QStringList(['a', 'b'])
    other = QtMetaContainerPrivate.Sequence(
        QMetaSequence.fromContainer(QStringList),
        QMetaType.fromType(QStringList), items.uglySide.getAddress())
    self.assertIsNotNone(other.end())
    self.assertEqual([*other.constBegin()][:1], ['a'])

  def test_values_said_and_read(self) -> None:
    """Small forms of classes that are well known."""
    letters = array.array('H', [72, 105, 0])
    held = QByteArray()
    buffer = QBuffer(held)
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    debug = QDebug(buffer)
    debug << letters
    permission = QPermission(QLocationPermission())
    permission.__rlshift__(debug)
    QStorageInfo.root().__rlshift__(debug)
    del debug
    self.assertTrue(bytes(held).startswith(b'Hi '))
    self.assertIn(b'QLocationPermission', bytes(held))
    self.assertIn(b'QStorageInfo', bytes(held))
    fault = QJsonParseError()
    self.assertEqual(QJsonValue.fromJson(b'[1, 2]', fault),
                     QJsonValue(QJsonArray([1, 2])))
    self.assertEqual(fault.error, QJsonParseError.ParseError.NoError)
    QJsonValue.fromJson(b'[1, 2', fault)
    self.assertNotEqual(fault.error, QJsonParseError.ParseError.NoError)
    value = QCborValue(QCborSimpleType.Null)
    self.assertTrue(value.isSimpleType(QCborSimpleType.Null))
    self.assertFalse(value.isSimpleType(QCborSimpleType.Undefined))
    self.assertIsInstance(
        qfloat16(Qt.Initialization.Uninitialized), qfloat16)
    before = QUrl.idnWhitelist()
    QUrl.setIdnWhitelist(QStringList(['hay']))
    self.assertEqual([*QUrl.idnWhitelist()], ['hay'])
    QUrl.setIdnWhitelist(before)
    self.assertEqual(QUrl.idnWhitelist(), before)

  def test_map_beside_a_value_in_place(self) -> None:
    """A map of CBOR against one where it stands in an array."""
    one = QCborMap()
    one.insert(QCborValue('a'), QCborValue(1))
    held = QCborArray()
    held.append(QCborValue(one))
    held.append(QCborValue(5))
    place = held.constBegin()[0]
    self.assertIsInstance(place, QCborValueConstRef)
    self.assertTrue(one == QCborValue(place))
    self.assertFalse(one == held.constBegin()[1])
    #  Qt 6.12 itself says no here: it takes the map for an array.
    self.assertIsInstance(one == place, bool)
    array_, other = QJsonArray([1, 2]), QJsonArray([3, 4, 5])
    place = QJsonValueConstRef(array_, 1)
    place.rebind(QJsonValueConstRef(other, 2))
    self.assertEqual(place.toInt(), 5)
    first = QJsonValueRef(array_, 0)
    self.assertEqual(QJsonValueRef(first).toInt(), 1)

  @unittest.skipIf(
      platform.machine() != 'x86_64' or sys.platform != 'linux',
      'the list of arguments is laid out for one system')
  def test_text_by_a_list_of_arguments(self) -> None:
    """A 'va_list' as the C of this system has it."""

    class Arguments(ctypes.Structure):
      """All of them on the stack: the registers are used up."""

      _fields_ = [('gp', ctypes.c_uint), ('fp', ctypes.c_uint),
                  ('stack', ctypes.c_void_p), ('saved', ctypes.c_void_p)]

    word = ctypes.create_string_buffer(b'red')
    stack = (ctypes.c_uint64 * 2)(5, ctypes.addressof(word))
    held = Arguments(48, 176, ctypes.addressof(stack), None)
    self.assertEqual(
        QString.vasprintf('%d and %s', ctypes.addressof(held)), '5 and red')

  def test_made_and_copied(self) -> None:
    """Small classes a program seldom makes: each is there."""
    link = QRangeModelDetails.ConnectionStorage.Connection
    self.assertTrue(link() == link(link()))
    same = q20.identity.is_transparent
    self.assertIsInstance(same(same()), same)
    call = ctypes.CFUNCTYPE(ctypes.c_void_p)(
        lambda: QMetaObject.staticMetaObject(QObject).uglySide.getAddress())
    for one in (
        QPropertyNotifier(), QPropertyObserver(), QContiguousCacheData(),
        QStringConverterBase(), QStringConverter(None), QStringDecoder(None),
        QStringEncoder(None),
        QTextStreamManipulator(qSetFieldWidth(5)),
        QMetaObject.SuperData(ctypes.cast(call, ctypes.c_void_p).value),
        QThreadStorageData(QThreadStorageData(None)),
        QTemporaryFile(QObject())):
      with self.subTest(kind=type(one).__name__):
        self.assertGreater(one.uglySide.getAddress(), 0)
    self.assertFalse(QStringDecoder(None).isValid())
    self.assertIsInstance(QNoDebug() << qSetFieldWidth(5), QNoDebug)
    for kind in (QCborArray.ConstIterator, QCborMap.ConstIterator,
                 QJsonArray.const_iterator, QJsonArray.iterator,
                 QJsonObject.const_iterator, QJsonObject.iterator):
      with self.subTest(kind=kind.__qualname__):
        self.assertGreater(kind()._getBareSide().getAddress(), 0)

    class Own(QFactoryInterface):
      """Makes one."""

      def keys(self) -> QStringList:
        """Its name."""
        return QStringList(['a'])

    self.assertGreater(Own().uglySide.getAddress(), 0)

  def test_let_go_of_at_the_end(self) -> None:
    """A semaphore that is released by an object that goes."""
    one = QSemaphore(0)
    held = QSemaphoreReleaser(one, 3)
    self.assertIs(held.semaphore(), one)
    self.assertEqual(one.available(), 0)
    del held
    self.assertEqual(one.available(), 3)

  def test_exception_of_a_thread(self) -> None:
    """What carries an exception of C++ out of a thread: empty here, as
    Python makes none of C++'s."""
    empty = (ctypes.c_char * 16)()
    one, other = [QUnhandledException._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_ZN19QUnhandledExceptionC1ENSt15__exception_ptr13'
        'exception_ptrE', ctypes.addressof(empty))) for _ in range(2)]
    one.swap(other)
    self.assertIsInstance(one.clone(), QUnhandledException)
    self.assertIsNone(one.exception())

  def test_counted_by_a_shared_pointer(self) -> None:
    """The count Qt keeps beside a QObject a shared pointer holds."""
    one = QObject()
    count = QtSharedPointer.ExternalRefCountData.getAndRef(one)
    self.assertIsNotNone(count)
    count.setQObjectShared(one, True)
    count.checkQObjectShared(one)

  def test_end_of_a_listing(self) -> None:
    """Where a listing ends."""
    one = QDirListing('.')
    end = QDirListing.sentinel()
    self.assertTrue(one.cend() == end)
    self.assertTrue(one.constEnd() == end)

  def test_address_as_a_text(self) -> None:
    """A stream of text writes where something lies."""
    held = QString()
    stream = QTextStream(held)
    stream << array.array('H', [1, 2])
    stream.flush()
    self.assertRegex(str(held), '^0x[0-9a-f]+$')
