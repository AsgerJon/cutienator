"""
TestLedgerP138Streams tests that a program reads out of a stream what it
wrote into it: 'number = stream >> quint16' for 'stream << quint16(5)', for a
QDataStream, a QTextStream and a QDBusArgument. Before 2026-12-17 no number,
no text and no object could be read from a QDataStream, and 68 of the 94
classes Qt writes into one could not be written (the ledger's P138). With it
the functions asking for a tag C++ fills in by itself (P140), and those that
read a name nothing gave them (P141).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import builtins
import enum
import symtable
import sys
import tempfile
import time
import unittest
from pathlib import Path
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

import cutienator
from cutienator.cute import qint8, qint16, qint32, qint64, quint8, quint16
from cutienator.cute import quint32, quint64, Slot
from cutienator.QtCore import QByteArray, QChar, QCoreApplication
from cutienator.QtCore import QDataStream, QDate, QDir, QIODevice, QList
from cutienator.QtCore import QMetaSequence, QMetaType, QObject, QPoint
from cutienator.QtCore import QSet, QString, QStringList, Qt, QTextStream
from cutienator.QtCore import QUuid, QVariant, QVariantList, qfloat16
from cutienator.QtDBus import QDBusArgument, QDBusConnection, QDBusMessage
from cutienator.QtDBus import QDBusObjectPath, QDBusServer, QDBusVariant
from cutienator.QtGui import QColor, QFont, QImage, QPainter, QPicture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator

WRITE = QIODevice.OpenModeFlag.WriteOnly
OK = QDataStream.Status.Ok
PAST = QDataStream.Status.ReadPastEnd
CORRUPT = QDataStream.Status.ReadCorruptData


class Shade(enum.IntEnum):
  """Numbers of a program."""

  DARK = 3


class Tint(QColor):
  """A color of a program."""


class Device(QIODevice):
  """A device of a program, which may raise."""

  held = b''
  fails = False

  def readData(self, data: memoryview, size: int) -> int:
    """Gives some of its bytes."""
    if self.fails:
      raise ValueError('no more of this')
    given, self.held = self.held[:size], self.held[size:]
    data[:len(given)] = given
    return len(given)


class Ear(QObject):
  """Keeps the messages of D-Bus it hears."""

  heard = None

  @Slot(QDBusMessage)
  def hear(self, message: QDBusMessage) -> None:
    """Notes one."""
    self.heard.append(message)


class TestLedgerP138Streams(BaseTest):
  """Tests reading out of a stream by the type that was written."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QCoreApplication(sys.argv[:1])

  @staticmethod
  def _bytesOf(*values: Any) -> bytes:
    """What a QDataStream writes of the values."""
    data = QByteArray()
    stream = QDataStream(data, WRITE)
    for value in values:
      stream << value
    return bytes(data)

  @staticmethod
  def _streamOn(data: bytes) -> QDataStream:
    """A QDataStream reading some bytes."""
    return QDataStream(QByteArray(data))

  @staticmethod
  def _textOn(text: str) -> QTextStream:
    """A QTextStream reading a text."""
    return QTextStream(QByteArray(text.encode()))

  @staticmethod
  def _unknownNames(path: Path) -> Iterator[str]:
    """Each name a function of a file reads that nothing gives it."""
    top = symtable.symtable(path.read_text('utf-8'), str(path), 'exec')
    known = {symbol.get_name() for symbol in top.get_symbols()
             if symbol.is_assigned() or symbol.is_imported()
             or symbol.is_namespace()}
    known |= {*dir(builtins), '__file__', '__name__', '__class__',
              '__package__', '__spec__', '__path__'}
    tables = [*top.get_children()]
    for table in tables:
      tables.extend(table.get_children())
      if table.get_type() == 'annotation':
        continue
      for symbol in table.get_symbols():
        #  A parameter is never global; a function called 'top' is told
        #  wrongly by 'symtable', which takes it for the file.
        if table.get_name() == 'top' or not symbol.is_referenced():
          continue
        if symbol.is_global() and symbol.get_name() not in known:
          yield '%s:%d %s' % (path, table.get_lineno(), symbol.get_name())

  #@ TESTS

  def test_number_comes_back(self) -> None:
    """Every size of a number is read as it was written, of its type."""
    for value, size in (
        (qint8(-5), 1), (quint8(251), 1), (qint16(-5), 2),
        (quint16(65531), 2), (qint32(-5), 4), (quint32(2 ** 32 - 5), 4),
        (qint64(-5), 8), (quint64(2 ** 64 - 5), 8), (-5, 4), (True, 1),
        (False, 1), (0.1, 8)):
      data = self._bytesOf(value)
      self.assertEqual(len(data), size, value)
      stream = self._streamOn(data)
      got = stream >> type(value)
      self.assertIs(type(got), type(value))
      self.assertEqual(got, value)
      self.assertTrue(stream.atEnd())

  def test_text_and_bytes_come_back(self) -> None:
    """A str is C's text and bytes are a QByteArray, a zero too."""
    stream = self._streamOn(self._bytesOf(
        'bør', b'a\0b', '', b'', None, bytearray(b'xy')))
    self.assertEqual(stream >> str, 'bør')
    self.assertEqual(stream >> bytes, b'a\0b')
    self.assertEqual(stream >> str, '')
    self.assertEqual(stream >> bytes, b'')
    self.assertIsNone(stream >> str)
    self.assertEqual(stream >> bytes, b'xy')
    self.assertIs(stream.status(), OK)
    self.assertEqual(self._bytesOf(b'a\0b'), self._bytesOf(
        QByteArray(b'a\0b')))

  def test_object_of_qt_comes_back(self) -> None:
    """A class of Qt after '>>' gives a new object of it."""
    image = QImage(4, 4, QImage.Format.Format_RGB32)
    image.fill(Qt.GlobalColor.red)
    for value in (QPoint(3, 4), QDate(2026, 12, 17), QColor(1, 2, 3),
                  QUuid('{67c8770b-44f1-410a-ab9a-f9b5446f13ee}'),
                  QVariant(QPoint(5, 6)), QChar('y'), image,
                  QFont('Mono', 12)):
      got = self._streamOn(self._bytesOf(value)) >> type(value)
      self.assertIs(type(got), type(value))
      self.assertEqual(got, value)
    stream = self._streamOn(self._bytesOf(
        QString('xæ'), QStringList(['a', 'b']), QList[int]([1, 2]),
        QColor('red')))
    self.assertEqual(str(stream >> QString), 'xæ')
    self.assertEqual(list(stream >> QStringList), ['a', 'b'])
    self.assertEqual(list(stream >> QList[int]), [1, 2])
    tint = stream >> Tint
    self.assertIs(type(tint), Tint)
    self.assertEqual(tint.red(), 255)

  def test_member_comes_back(self) -> None:
    """A member of an enumerating class, and a number of a program."""
    for value in (Qt.GlobalColor.red, Qt.AlignmentFlag.AlignLeft,
                  QFont.Weight.Bold, Shade.DARK):
      data = self._bytesOf(value)
      self.assertEqual(len(data), 4)
      self.assertEqual(self._streamOn(data) >> type(value), value)
    both = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
    got = self._streamOn(self._bytesOf(both)) >> type(both)
    self.assertIs(got, both)

  def test_object_is_filled(self) -> None:
    """An object after '>>' is filled and the stream comes back."""
    stream = self._streamOn(self._bytesOf(
        QPoint(3, 4), QString('a'), QDate(2026, 1, 2), QList[int]([7])))
    point, text, date, numbers = QPoint(), QString(), QDate(), QList[int]()
    self.assertIs(stream >> point >> text >> date >> numbers, stream)
    self.assertEqual((point.y(), str(text), date.year()), (4, 'a', 2026))
    self.assertEqual(list(numbers), [7])

  def test_end_and_corrupt_data(self) -> None:
    """A stream that has run out gives what C++ leaves, and says so."""
    for kind, left in ((int, 0), (quint8, 0), (float, 0.0), (str, None),
                       (bytes, b''), (bool, False)):
      stream = self._streamOn(b'')
      self.assertEqual(stream >> kind, left)
      self.assertIs(stream.status(), PAST)
    stream = self._streamOn(b'')
    self.assertTrue((stream >> QPoint).isNull())
    self.assertIs(stream.status(), PAST)
    stream = self._streamOn(b'\xff\xff\xff\x0f\x01')
    self.assertEqual(str(stream >> QString), '')
    self.assertIs(stream.status(), CORRUPT)
    with self.assertRaises(UnicodeDecodeError):
      self._streamOn(self._bytesOf(b'\xff\xfe')) >> str

  def test_data_stream_refuses(self) -> None:
    """What Qt does not read is refused, and nothing is read."""
    data = self._bytesOf(5)
    for kind in (complex, list, dict, object, QObject, QDir, QPainter):
      stream = self._streamOn(data)
      with self.assertRaises(TypeError) as context:
        stream >> kind
      self.assertIn("reads no '%s'" % kind.__name__, str(context.exception))
      self.assertEqual(stream >> int, 5)
    for target in (5, 0.5, 'abc', b'abc', None, [], QObject(), Shade.DARK):
      stream = self._streamOn(data)
      with self.assertRaises(TypeError) as context:
        stream >> target
      self.assertIn('stream >> quint16', str(context.exception))
      self.assertEqual(stream >> int, 5)
    for value in ([1], {}, QObject(), object(), 1j, QDir()):
      with self.assertRaises(TypeError):
        self._bytesOf(value)

  def test_picture_being_painted(self) -> None:
    """A picture a painter is at work on is not read into: C++ ends the
    program at the painter's next line."""
    small = QImage(4, 4, QImage.Format.Format_RGB32)
    small.fill(Qt.GlobalColor.red)
    target = QImage(64, 64, QImage.Format.Format_RGB32)
    painter = QPainter(target)
    stream = self._streamOn(self._bytesOf(small))
    with self.assertRaises(RuntimeError):
      stream >> target
    painter.fillRect(0, 0, 64, 64, Qt.GlobalColor.green)
    painter.end()
    stream >> target
    self.assertEqual(target.width(), 4)

  def test_device_of_a_program(self) -> None:
    """Values come from a device of Python, and so does what it raises."""
    device = Device()
    device.held = self._bytesOf(QPoint(3, 4), b'xy')
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    stream = QDataStream(device)
    self.assertEqual((stream >> QPoint).y(), 4)
    self.assertEqual(stream >> bytes, b'xy')
    device.fails = True
    for kind in (QPoint, int, str):
      with self.assertRaises(ValueError):
        stream >> kind

  def test_text_stream_reads_types(self) -> None:
    """Words and numbers are read out of a text by their type."""
    stream = self._textOn('3 70 -5 1.5 one two 2.5 0x1f z')
    self.assertEqual(stream >> int, 3)
    number = stream >> quint8
    self.assertIs(type(number), quint8)
    self.assertEqual((number, stream >> qint8), (70, -5))
    self.assertEqual(stream >> float, 1.5)
    self.assertEqual((stream >> str, stream >> bytes), ('one', b'two'))
    self.assertEqual(float(stream >> qfloat16), 2.5)
    self.assertEqual(stream >> int, 31)
    self.assertEqual(str(stream >> QString), 'z')
    self.assertIs(stream.status(), QTextStream.Status.Ok)
    self.assertEqual(stream >> int, 0)
    self.assertIs(stream.status(), QTextStream.Status.ReadPastEnd)
    stream = self._textOn('abc')
    self.assertEqual(stream >> int, 0)
    self.assertIs(stream.status(), QTextStream.Status.ReadCorruptData)
    self.assertEqual(stream >> str, 'abc')

  def test_text_stream_number_too_large(self) -> None:
    """A number the size cannot hold raises: C++ cuts it down."""
    for text, kind in (('70000', quint16), ('-5', quint8), ('200', qint8)):
      with self.assertRaises(OverflowError):
        self._textOn(text) >> kind
    self.assertEqual(self._textOn(str(2 ** 63)) >> quint64, 2 ** 63)

  def test_text_stream_fills(self) -> None:
    """Objects and memory are filled; a number is not an address."""
    stream = self._textOn('one two three 4')
    first, second, room = QString(), QString(), bytearray(6)
    self.assertIs(stream >> first >> second >> room, stream)
    self.assertEqual((str(first), str(second)), ('one', 'two'))
    self.assertEqual(room, b'three\0')
    for target in (5, 0, None, 0.5, 'abc', b'abc', QPoint(), []):
      with self.assertRaises(TypeError):
        stream >> target
    self.assertEqual(stream >> int, 4)
    stream, room = self._textOn('three'), bytearray(b'xyz')
    with self.assertRaises(ValueError):
      stream >> room
    self.assertEqual(room, b'xyz')
    for kind in (bool, complex, list, QPoint, object):
      with self.assertRaises(TypeError):
        self._textOn('5') >> kind

  def test_list_of_a_sized_number(self) -> None:
    """The class of a sized number names the list, as its name does."""
    for kind in (qint8, quint8, quint16, quint32, qint64, quint64):
      self.assertIs(QList[kind], QList[kind.__name__])
      self.assertIs(QSet[kind], QSet[kind.__name__])
    self.assertIs(QList[bool], QList['bool'])
    numbers = QList[quint16]([1, 65535])
    data = self._bytesOf(numbers)
    self.assertEqual(len(data), 8)
    self.assertEqual(
        list(self._streamOn(data) >> QList[quint16]), [1, 65535])

  def test_tag_is_left_out(self) -> None:
    """Functions whose tag C++ fills in by itself are called without."""
    from cutienator.QtSql import QSqlQueryModel
    self.assertTrue(QUuid().isNull())
    self.assertFalse(QUuid.createUuid().isNull())
    self.assertIs(QUuid.createUuid().version(), QUuid.Version.Random)
    self.assertIs(QUuid.createUuid().variant(), QUuid.Variant.DCE)
    self.assertFalse(QMetaType().isValid())
    self.assertTrue(QMetaType.fromType(int).isRegistered())
    with tempfile.TemporaryDirectory() as folder:
      Path(folder, 'one').touch()
      self.assertEqual(QDir(folder).count(), 3)
    self.assertFalse(QSqlQueryModel().query().isActive())

  def test_no_unknown_name(self) -> None:
    """No function of a class file reads a name nothing gives it."""
    root = Path(cutienator.__file__).parent
    found = []
    for path in sorted(root.rglob('*.py')):
      found.extend(self._unknownNames(path))
    self.assertEqual(found, [])

  def test_functions_that_lacked_a_name(self) -> None:
    """Functions that raised NameError at the first use."""
    self.assertTrue(QMetaSequence() == QMetaSequence())
    self.assertFalse(QMetaSequence() != QMetaSequence())
    data = QByteArray()
    stream = QDataStream(data, WRITE)
    self.assertIs(QPicture().__rlshift__(stream), stream)
    self.assertEqual(data.size(), 4)


@unittest.skipUnless(sys.platform == 'linux', 'D-Bus is of Linux')
class TestLedgerP138DBus(BaseTest):
  """Tests reading out of a QDBusArgument: two ends of one connection in
  this program, on a socket in a folder of its own."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """Opens the connection."""
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QCoreApplication(sys.argv[:1])
    cls.folder = tempfile.TemporaryDirectory()
    cls.server = QDBusServer('unix:dir=%s' % cls.folder.name)
    if not cls.server.isConnected():
      raise unittest.SkipTest('no D-Bus here')
    cls.server.setAnonymousAuthenticationAllowed(True)
    cls.ends = []
    cls.server.newConnection.connect(cls.ends.append)
    cls.near = QDBusConnection.connectToPeer(
        cls.server.address(), 'p138 near')
    cls._wait(lambda: cls.ends)
    cls.ear = Ear()
    cls.heard = cls.ear.heard = []
    cls.near.connect('', '/here', 'own.Talk', 'Said', cls.ear.hear)

  @classmethod
  def tearDownClass(cls) -> None:
    """Closes it."""
    QDBusConnection.disconnectFromPeer('p138 near')
    cls.folder.cleanup()

  @classmethod
  def _wait(cls, found: Any) -> None:
    """Runs Qt's loop until something is there."""
    end = time.monotonic() + 10
    while not found():
      if time.monotonic() > end:
        raise AssertionError('nothing came')
      cls.app.processEvents()

  def _say(self, argument: Any) -> Any:
    """Sends an argument and gives it as it came, begun."""
    del self.heard[:]
    message = QDBusMessage.createSignal('/here', 'own.Talk', 'Said')
    message << QVariant(argument)
    self.assertTrue(self.ends[0].send(message))
    self._wait(lambda: self.heard)
    #  'arguments' gives values of Python: the argument itself is asked of
    #  Qt's own list.
    values = QVariantList._cuteOwning(self.heard[0].uglySide.call(
        'ritual_ZNK12QDBusMessage9argumentsEv'))
    held = values.at(0)
    raw = QDBusArgument._cuteInside(held.constData(), held)
    raw.beginStructure()
    return raw

  #@ TESTS

  def test_values_come_back(self) -> None:
    """Every basic type of D-Bus is read by its type of Python."""
    out = QDBusArgument()
    out.beginStructure()
    out << 5 << quint8(6) << qint16(-7) << quint64(2 ** 63) << True << 0.5
    out << 'text' << QDBusObjectPath('/a/b') << QDBusVariant(QVariant(9))
    out << QByteArray(b'a\0b') << QStringList(['x', 'y']) << quint32(70000)
    out << 'last'
    out.endStructure()
    raw = self._say(out)
    self.assertEqual((raw >> int, raw >> int), (5, 6))
    self.assertEqual((raw >> qint16, raw >> quint64), (-7, 2 ** 63))
    with self.assertRaises(TypeError):
      raw >> int
    self.assertIs(raw >> bool, True)
    self.assertEqual(raw >> float, 0.5)
    text, path = QString(), QDBusObjectPath()
    self.assertIs(raw >> text >> path, raw)
    self.assertEqual((str(text), path.path()), ('text', '/a/b'))
    self.assertEqual((raw >> QDBusVariant).variant().value(), 9)
    self.assertEqual(raw >> bytes, b'a\0b')
    self.assertEqual(list(raw >> QStringList), ['x', 'y'])
    with self.assertRaises(OverflowError):
      raw >> quint16
    for target in (5, 'abc', None, QPoint()):
      with self.assertRaises(TypeError):
        raw >> target
    self.assertEqual(raw >> str, 'last')
    with self.assertRaises(TypeError):
      raw >> str
    self.assertTrue(raw.atEnd())

  def test_arrays_and_maps_are_entered(self) -> None:
    """An array, a map and a structure are begun and ended in an argument
    being read, by Qt's forms for that."""
    out = QDBusArgument()
    out.beginStructure()
    out.beginArray(QMetaType.fromName(b'qlonglong'))
    out << 1 << 2 << 3
    out.endArray()
    out.beginMap(QMetaType.fromType(str), QMetaType.fromType(float))
    for key, value in (('a', 0.5), ('b', 1.5)):
      out.beginMapEntry()
      out << key << value
      out.endMapEntry()
    out.endMap()
    out.beginStructure()
    out << 7 << 'passed over'
    out.endStructure()
    out << 'end'
    out.endStructure()
    self.assertEqual(out.currentSignature(), '(axa{sd}(xs)s)')
    raw = self._say(out)
    for begin in (raw.beginMap, raw.beginStructure):
      with self.assertRaises(TypeError):
        begin()
    raw.beginArray()
    numbers = []
    while not raw.atEnd():
      numbers.append(raw >> int)
    raw.endArray()
    self.assertEqual(numbers, [1, 2, 3])
    raw.beginMap()
    held = {}
    while not raw.atEnd():
      raw.beginMapEntry()
      key = raw >> str
      held[key] = raw >> float
      raw.endMapEntry()
    raw.endMap()
    self.assertEqual(held, {'a': 0.5, 'b': 1.5})
    raw.beginStructure()
    self.assertEqual(raw >> int, 7)
    raw.endStructure()
    self.assertEqual(raw >> str, 'end')
