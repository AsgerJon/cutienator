"""
TestInnerParts asks the small parts QtCore is built of, which a program meets
seldom: operators written beside a class, heads of plugins, memory lent by
address, what is kept for each thread. By hand: most take memory or a
function, which Charon has not.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import threading
from typing import Any, List

from cutienator.QtCore import QAnyStringView, QArrayData, QBitArray, QBuffer
from cutienator.QtCore import QByteArray, QByteArrayMatcher, QCborMap
from cutienator.QtCore import QCborValue, QCoreApplication
from cutienator.QtCore import QCryptographicHash, QDataStream, QDate
from cutienator.QtCore import QDateTime, QDebug, QEasingCurve
from cutienator.QtCore import QFactoryInterface, QGenericArgument, QHash
from cutienator.QtCore import QIODevice, QJsonArray, QJsonObject, QJsonValue
from cutienator.QtCore import QLibraryInfo, QMessageAuthenticationCode
from cutienator.QtCore import QMetaObject, QMetaType, QNoDebug
from cutienator.QtCore import QPersistentModelIndex, QPluginLoader
from cutienator.QtCore import QPluginMetaData, QPropertyNotifier
from cutienator.QtCore import QPropertyObserver, QRangeModel
from cutienator.QtCore import QScopedPointerPodDeleter, QStaticPlugin
from cutienator.QtCore import QStringList, QStringListModel
from cutienator.QtCore import QStringTokenizerBaseBase, QSysInfo
from cutienator.QtCore import QThreadStorageData, QTime, QTimeZone, QVariant
from cutienator.QtCore import QVLABaseBase, QVariantConstPointer, qfloat16
from cutienator.QtCore import Qt

from tests.kept_test import KeptTest

WRITE = QIODevice.OpenModeFlag.WriteOnly


class TestInnerParts(KeptTest):
  """Many small classes of QtCore."""

  @classmethod
  def setUpClass(cls) -> None:
    """A model tells of itself by an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_operators_beside_a_class(self) -> None:
    """'debug << value' and 'stream << value' ask the one side; the value
    itself, asked first, writes the same."""
    model = QStringListModel(QStringList(['a']))
    place = QPersistentModelIndex(model.index(0, 0))
    when = QDateTime(QDate(2020, 2, 3), QTime(4, 5, 6), QTimeZone.utc())
    for value in (
        when, QTimeZone.utc(), QEasingCurve(QEasingCurve.Type.InQuad),
        QMetaType.fromType(QDate), QJsonValue(5), QJsonArray([1, 'b']),
        QJsonObject({'a': 1}), place):
      with self.subTest(value=type(value).__name__):
        texts = []
        for how in (lambda debug, one: debug << one,
                    lambda debug, one: one.__rlshift__(debug)):
          held = QByteArray()
          buffer = QBuffer(held)
          buffer.open(WRITE)
          debug = QDebug(buffer)
          how(debug, value)
          del debug
          texts.append(bytes(held))
        self.assertEqual(texts[0].strip(), texts[1].strip())
        self.assertNotEqual(texts[0].strip(), b'')
    bits = QBitArray(5)
    bits.setBit(3)
    for value in (when, when.date(), when.time(), QTimeZone.utc(), bits,
                  QEasingCurve(QEasingCurve.Type.InQuad), qfloat16(1.5),
                  QJsonValue('x')):
      with self.subTest(stream=type(value).__name__):
        datas = []
        for how in (lambda stream, one: stream << one,
                    lambda stream, one: one.__rlshift__(stream)):
          held = QByteArray()
          stream = QDataStream(held, WRITE)
          how(stream, value)
          datas.append(bytes(held))
        self.assertEqual(datas[0], datas[1])
        self.assertNotEqual(datas[0], b'')

  def test_kept_for_each_thread(self) -> None:
    """Each thread has a value of its own; the one before is removed by the
    function of the program."""
    gone = []  # type: List[int]
    call = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(gone.append)
    one = QThreadStorageData(ctypes.cast(call, ctypes.c_void_p).value)
    self.assertIsNone(one.get())
    place = one.set(4096)
    self.assertEqual(place, one.get())
    self.assertEqual(ctypes.c_void_p.from_address(place).value, 4096)
    elsewhere = []  # type: List[Any]
    other = threading.Thread(target=lambda: elsewhere.append(one.get()))
    other.start()
    other.join(20)
    self.assertEqual(elsewhere, [None])
    one.set(8192)
    self.assertEqual(gone, [4096])
    one.set(None)
    self.assertEqual(gone, [4096, 8192])

  def test_plugin_by_its_functions(self) -> None:
    """A plugin that is linked in is two functions; those of one on the disk
    say the same of it as its loader does."""
    folder = QLibraryInfo.path(QLibraryInfo.LibraryPath.PluginsPath)
    path = os.path.join(folder, 'imageformats', 'libqgif.so')
    if not os.path.exists(path):
      self.skipTest('there is no such plugin here')
    library = ctypes.CDLL(path)
    ask, make = [ctypes.cast(function, ctypes.c_void_p).value for function
                 in (library.qt_plugin_query_metadata_v2,
                     library.qt_plugin_instance)]
    one = QStaticPlugin(make, ask)
    data = one.metaData()
    self.assertEqual(
        data.value('className').toString(), 'QGifPlugin')
    self.assertEqual(data, QPluginLoader(path).metaData())
    self.assertEqual(QStaticPlugin(one).metaData(), data)

  def test_heads_of_plugins(self) -> None:
    """What stands before the data of a plugin: made, and copied."""
    for kind, given in (
        (QPluginMetaData.Header, ()), (QPluginMetaData.MagicHeader, ()),
        (QPluginMetaData.ElfNoteHeader, (32,)), (QMetaObject.Data, ()),
        (QMetaObject.SuperData, ()), (QSysInfo, ()),
        (QStringTokenizerBaseBase.tokenizer_state, ()),
        (QVLABaseBase.free_deleter, ()), (QScopedPointerPodDeleter, ())):
      with self.subTest(kind=kind.__qualname__):
        one = kind(*given)
        again = kind(one)
        self.assertIsInstance(again, kind)
        self.assertNotEqual(
            one.uglySide.getAddress(), again.uglySide.getAddress())
    state = QStringTokenizerBaseBase.tokenizer_state
    self.assertTrue(state() == state())
    self.assertFalse(state() != state())

  def test_memory_by_its_address(self) -> None:
    """Memory of C is given back by the two that do that for a pointer."""
    if os.name == 'nt':
      self.skipTest('the C library of Python is not that of Qt there')
    malloc = ctypes.CDLL(None).malloc
    malloc.restype, malloc.argtypes = ctypes.c_void_p, [ctypes.c_size_t]
    for free in (QScopedPointerPodDeleter.cleanup,
                 QScopedPointerPodDeleter(), QVLABaseBase.free_deleter()):
      self.assertIsNone(free(malloc(64)))
      self.assertIsNone(free(None))

  def test_room_for_a_list(self) -> None:
    """The head of a list and its room, as Qt's containers ask for them."""
    for make, size in (
        (lambda room: QArrayData.allocate(room, 8, 8, 5), 8),
        (lambda room: QArrayData.allocate1(room, 5), 1),
        (lambda room: QArrayData.allocate2(room, 5), 2)):
      with self.subTest(size=size):
        room = (ctypes.c_void_p * 1)()
        begin = make(room)
        self.assertGreater(begin, room[0])
        head = QArrayData._cuteAt(room[0])
        self.assertEqual(head.constAllocatedCapacity(), 5)
        self.assertFalse(head.isShared())
        ctypes.memset(begin, 0, 5 * size)
        QArrayData.deallocate(head, size, 8)

  def test_shared_room_of_a_variant(self) -> None:
    """A QVariant keeps a large value behind a head that counts."""
    kind = QVariant.PrivateShared
    whole = kind.computeAllocationSize(100, 8)
    self.assertGreaterEqual(whole, 100)
    one = kind.create(100, 8)
    self.assertEqual(
        one.data() - one.uglySide.getAddress(), kind.computeOffset(one, 8))
    ctypes.memset(one.data(), 0, 100)
    kind.free(one)
    inside = QVariant.Private()
    self.assertFalse(inside.type().isValid())
    self.assertFalse(QVariant.Private(inside).type().isValid())

  def test_said_to_nobody(self) -> None:
    """A QNoDebug takes everything, and says nothing."""
    one = QNoDebug()
    for value in (Qt.hex, Qt.endl, 5, 1.5, 'a', None, [1], QDate(), self):
      self.assertIsInstance(one << value, QNoDebug)
    self.assertIsInstance(one << 'a' << 5 << QTime(), QNoDebug)

  def test_text_and_bytes_by_length(self) -> None:
    """The forms of C with a length after the bytes: Python hands over how
    many there are, a zero among them too."""
    kind = QCryptographicHash.Algorithm.Sha256
    one, other = QCryptographicHash(kind), QCryptographicHash(kind)
    one.addData(b'a\0b')
    other.addData(QByteArray(b'a\0b'))
    self.assertEqual(one.result(), other.result())
    one = QMessageAuthenticationCode(kind, QByteArray(b'key'))
    other = QMessageAuthenticationCode(kind, QByteArray(b'key'))
    one.addData(b'a\0b')
    other.addData(QByteArray(b'a\0b'))
    self.assertEqual(one.result(), other.result())
    found = QByteArrayMatcher(b'\0d')
    self.assertEqual(found.indexIn(b'abc\0d'), 3)
    view = QAnyStringView('word')
    self.assertIsNotNone(view.data())
    argument = QGenericArgument('int', ctypes.addressof(ctypes.c_int(5)))
    self.assertEqual(argument.name(), 'int')
    self.assertIsNotNone(argument.data())

  def test_maps_of_values(self) -> None:
    """A map of CBOR from a hash of values, and one beside a value in an
    array."""
    one = QCborMap.fromVariantHash(QHash[str, QVariant]({'a': 1}))
    self.assertEqual(one.toVariantMap(), {'a': 1})
    held = QCborValue(one).toArray()
    self.assertTrue(held.isEmpty())
    value = QVariantConstPointer(QVariant(5))
    self.assertIsNotNone(value)
    QVLABaseBase().verify()

  def test_watchers_that_watch_nothing(self) -> None:
    """Made, and gone."""
    for kind in (QPropertyNotifier, QPropertyObserver):
      with self.subTest(kind=kind.__name__):
        self.assertIsInstance(kind(), kind)

  def test_keys_of_a_factory(self) -> None:
    """A factory of a program says what it can make."""

    class Own(QFactoryInterface):
      """Makes two."""

      def keys(self) -> QStringList:
        """Their names."""
        return QStringList(['a', 'b'])

    self.assertEqual([*Own().keys()], ['a', 'b'])
    with self.assertRaises(TypeError):
      QFactoryInterface()

  def test_settings_of_a_range_told(self) -> None:
    """Each signal of a QRangeModel, as a class built on it tells it."""
    one = QRangeModel([['a']])
    role, action = Qt.ItemDataRole.UserRole, Qt.DropAction.CopyAction
    for name, given in (
        ('roleNamesChanged', ()), ('sortRoleChanged', (role.value,)),
        ('autoConnectPolicyChanged', (
            QRangeModel.AutoConnectPolicy.Full,)),
        ('supportedDragActionsChanged', (action,)),
        ('supportedDropActionsChanged', (action,)),
        ('sortCollatorChanged', (one.sortCollator(),))):
      with self.subTest(name=name):
        told = []  # type: List[Any]
        getattr(one, name).connect(lambda *args: told.append(args))
        getattr(one, name).emit(*given)
        self.assertEqual(len(told), 1)
        self.assertEqual(len(told[0]), len(given))
        if name != 'sortCollatorChanged':
          self.assertEqual(told[0], given)
