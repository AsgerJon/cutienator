"""
The ledger's P204: the values of QtCore and their operators. What C++ writes
with a rectangle and margins, a 'char', the data members of a struct, a JSON
object of its values, a program writes as well.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import os
import sys
import unittest
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator import QtCore  # NOQA
from cutienator.QtCore import QBuffer, QByteArray, QByteArrayView  # NOQA
from cutienator.QtCore import QCborArray, QCborMap, QCborValue  # NOQA
from cutienator.QtCore import QChar, QCoreApplication  # NOQA
from cutienator.QtCore import QDeadlineTimer, QIODevice  # NOQA
from cutienator.QtCore import QJsonArray, QJsonDocument  # NOQA
from cutienator.QtCore import QJsonObject, QJsonValue, QMargins  # NOQA
from cutienator.QtCore import QMarginsF, QMetaType, QNativeIpcKey  # NOQA
from cutienator.QtCore import QPoint, QPointF, QProcess, QRect  # NOQA
from cutienator.QtCore import QRectF, QSize, QSizeF  # NOQA
from cutienator.QtCore import QStringConverter  # NOQA
from cutienator.QtCore import QStringConverterBase  # NOQA
from cutienator.QtCore import QStringDecoder, Qt, QUrl  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple


def sides(margins: Any) -> Tuple[Any, ...]:
  """The four numbers of margins."""
  return (margins.left(), margins.top(), margins.right(), margins.bottom())


def written(value: Any) -> bytes:
  """The JSON of an object or an array, with no space in it."""
  return bytes(QJsonDocument(value).toJson(QJsonDocument.JsonFormat.Compact))


def noted(value: Any) -> str:
  """The CBOR of a map or an array, as a person reads it."""
  return value.toCborValue().toDiagnosticNotation()


class TestOperators(unittest.TestCase):
  """The operators Qt writes outside of the class."""

  def test_margins_with_a_sign(self) -> None:
    """'-margins' and '+margins' give new margins."""
    for cls in (QMargins, QMarginsF):
      with self.subTest(cls=cls.__name__):
        given = cls(1, 2, 3, 4)
        turned, same = -given, +given
        self.assertIsInstance(turned, cls)
        self.assertEqual(sides(turned), (-1, -2, -3, -4))
        self.assertEqual(sides(same), (1, 2, 3, 4))
        same += cls(1, 1, 1, 1)
        self.assertEqual(sides(given), (1, 2, 3, 4))

  def test_margins_with_a_fraction(self) -> None:
    """'+', '-', '*', '/' and '|' of QMarginsF give new margins and leave
    both sides as they were."""
    one, two = QMarginsF(1.5, 2, 3, 4), QMarginsF(1, 5, 1, 5)
    for given, wanted in ((one + two, (2.5, 7, 4, 9)),
                          (one - two, (0.5, -3, 2, -1)),
                          (one + 1, (2.5, 3, 4, 5)),
                          (1 + one, (2.5, 3, 4, 5)),
                          (one - 0.5, (1, 1.5, 2.5, 3.5)),
                          (one * 2, (3, 4, 6, 8)),
                          (2 * one, (3, 4, 6, 8)),
                          (one / 2, (0.75, 1, 1.5, 2)),
                          (one | two, (1.5, 5, 3, 5))):
      with self.subTest(wanted=wanted):
        self.assertIsInstance(given, QMarginsF)
        self.assertEqual(sides(given), wanted)
    self.assertEqual(sides(one), (1.5, 2, 3, 4))
    self.assertEqual(sides(two), (1, 5, 1, 5))

  def test_margins_of_both_classes(self) -> None:
    """Whole margins on either side of ones with a fraction."""
    whole, broken = QMargins(1, 2, 3, 4), QMarginsF(0.5, 0.5, 0.5, 9)
    for given, wanted in ((broken + whole, (1.5, 2.5, 3.5, 13)),
                          (whole + broken, (1.5, 2.5, 3.5, 13)),
                          (broken - whole, (-0.5, -1.5, -2.5, 5)),
                          (whole - broken, (0.5, 1.5, 2.5, -5)),
                          (broken | whole, (1, 2, 3, 9)),
                          (whole | broken, (1, 2, 3, 9))):
      with self.subTest(wanted=wanted):
        self.assertIsInstance(given, QMarginsF)
        self.assertEqual(sides(given), wanted)

  def test_a_rectangle_and_margins(self) -> None:
    """A rectangle grows and shrinks by margins, and stays as it was."""
    for rect, margins in ((QRect(0, 0, 10, 10), QMargins(1, 2, 3, 4)),
                          (QRectF(0, 0, 9.5, 9), QMarginsF(1.5, 2, 3, 4)),
                          (QRectF(0, 0, 9.5, 9), QMargins(1, 2, 3, 4))):
      with self.subTest(rect=type(rect), margins=type(margins)):
        before = type(rect)(rect)
        self.assertEqual(rect - margins, rect.marginsRemoved(margins))
        self.assertEqual(rect + margins, rect.marginsAdded(margins))
        self.assertEqual(margins + rect, rect.marginsAdded(margins))
        self.assertIsInstance(rect - margins, type(rect))
        self.assertEqual(rect, before)
    self.assertEqual(
        QRect(0, 0, 10, 10) - QMargins(1, 2, 3, 4), QRect(1, 2, 6, 4))

  def test_what_no_operator_takes(self) -> None:
    """Python's own error, as for any two things that do not go together."""
    rect, margins = QRect(0, 0, 5, 5), QMargins(1, 1, 1, 1)
    for wrong in (lambda: margins - rect, lambda: rect - 1,
                  lambda: rect + 'x', lambda: rect * margins,
                  lambda: QMarginsF() * QMarginsF(),
                  lambda: 2 - QMarginsF(), lambda: 2 / QMarginsF(),
                  lambda: QMarginsF() | 2,
                  lambda: QMarginsF() * Qt.AlignmentFlag.AlignLeft,
                  lambda: QMarginsF() / Qt.AlignmentFlag.AlignLeft):
      with self.assertRaises(TypeError):
        wrong()

  def test_a_transform_and_a_number(self) -> None:
    """'*', '/', '+' and '-' with a number give a new transform; '*' with a
    transform goes on as it did."""
    from cutienator.QtGui import QTransform
    given = QTransform(1, 2, 3, 4, 5, 6)

    def of(transform: QTransform) -> List[float]:
      """Six of its numbers."""
      return [transform.m11(), transform.m12(), transform.m21(),
              transform.m22(), transform.dx(), transform.dy()]

    self.assertEqual(of(given * 2), [2, 4, 6, 8, 10, 12])
    self.assertEqual(of(given / 2), [0.5, 1, 1.5, 2, 2.5, 3])
    self.assertEqual(of(given + 1), [2, 3, 4, 5, 6, 7])
    self.assertEqual(of(given - 1), [0, 1, 2, 3, 4, 5])
    self.assertEqual(of(given), [1, 2, 3, 4, 5, 6])
    self.assertEqual(of(given * QTransform()), [1, 2, 3, 4, 5, 6])
    for wrong in (lambda: given + given, lambda: given / given,
                  lambda: given - 'x'):
      with self.assertRaises(TypeError):
        wrong()

  def test_a_shape_and_a_transform(self) -> None:
    """'point * transform' is the point mapped, and so with every shape Qt
    writes it for."""
    from cutienator.QtCore import QLine, QLineF
    from cutienator.QtGui import QPainterPath, QPolygon, QPolygonF
    from cutienator.QtGui import QRegion, QTransform
    given = QTransform.fromTranslate(10, 20)
    path = QPainterPath(QPointF(1, 2))
    path.lineTo(5, 5)
    for shape in (QPoint(1, 2), QPointF(1.5, 2), QLine(1, 2, 3, 4),
                  QLineF(1, 2, 3, 4.5), QPolygon([QPoint(1, 2)]),
                  QPolygonF([QPointF(1, 2)]), QRegion(0, 0, 5, 5), path):
      with self.subTest(shape=type(shape).__name__):
        moved = shape * given
        self.assertIsInstance(moved, type(shape))
        self.assertEqual(moved, given.map(shape))
        self.assertNotEqual(moved, shape)
    with self.assertRaises(TypeError):
      QSize(1, 2) * given

  def test_ranges_of_time(self) -> None:
    """'+' and '-' of two QMediaTimeRange, and of one and an interval."""
    try:
      from cutienator.QtMultimedia import QMediaTimeRange
      whole = QMediaTimeRange(0, 100)
      whole.isEmpty()
    except (ImportError, NotImplementedError) as missing:
      self.skipTest('QtMultimedia is not here: %s' % missing)

    def of(times: QMediaTimeRange) -> List[Tuple[int, int]]:
      """Where each interval begins and ends."""
      return [(one.start(), one.end()) for one in times.intervals()]

    piece = QMediaTimeRange(20, 30)
    inner = QMediaTimeRange.Interval(20, 30)
    for other in (piece, inner):
      with self.subTest(other=type(other).__name__):
        self.assertEqual(of(whole - other), [(0, 19), (31, 100)])
        self.assertEqual(of(whole + other), [(0, 100)])
    self.assertEqual(
        of(piece + QMediaTimeRange(50, 60)), [(20, 30), (50, 60)])
    self.assertEqual(of(inner + QMediaTimeRange(50, 60)),
                     [(20, 30), (50, 60)])
    self.assertEqual(of(inner - QMediaTimeRange(25, 60)), [(20, 24)])
    self.assertEqual(of(whole), [(0, 100)])
    with self.assertRaises(TypeError):
      whole - 5

  def test_a_number_beside_a_primitive_value(self) -> None:
    """What C++ makes a QJSPrimitiveValue of by itself stands on either side
    of an operator."""
    from cutienator.QtQml import QJSPrimitiveNull, QJSPrimitiveValue
    five = QJSPrimitiveValue(5)
    for given, wanted in ((five - 1, 4), (five + 1, 6), (five * 2, 10),
                          (five % 3, 2), (1 - five, -4), (1 + five, 6),
                          (2 * five, 10), (7 % five, 2), (five + True, 6),
                          (five + QJSPrimitiveNull(), 5)):
      with self.subTest(wanted=wanted):
        self.assertIsInstance(given, QJSPrimitiveValue)
        self.assertEqual(given.toInteger(), wanted)
    self.assertEqual((five / 2).toDouble(), 2.5)
    self.assertEqual((1 / five).toDouble(), 0.2)
    self.assertEqual((five + 'a').toString(), '5a')
    self.assertEqual(('a' + five).toString(), 'a5')
    self.assertTrue(five < 6 and five <= 5 and five > 4.5 and five >= 5)
    self.assertFalse(five < 5 or five > '6')
    self.assertTrue(6 > five)
    value = QJSPrimitiveValue(5)
    value -= 1
    self.assertEqual(value.toInteger(), 4)

  def test_what_stands_beside_other_values(self) -> None:
    """The same for the other classes of which C++ makes one by itself; a
    member of an enumerating class is no number here."""
    self.assertEqual(QPointF(1, 2) + QPoint(5, 5), QPointF(6, 7))
    self.assertEqual(QSizeF(1, 2) - QSize(1, 1), QSizeF(0, 1))
    self.assertEqual(QPoint(5, 5) + QPointF(1, 2), QPointF(6, 7))
    self.assertEqual(QPoint(5, 5) - QPointF(1, 2), QPointF(4, 3))
    self.assertEqual(QSize(5, 5) + QSizeF(1, 2), QSizeF(6, 7))
    self.assertEqual(QSize(5, 5) - QSizeF(1, 2), QSizeF(4, 3))
    point = QPointF(1, 2)
    point += QPoint(1, 1)
    self.assertEqual(point, QPointF(2, 3))
    self.assertTrue(QUrl('a') < 'b')
    self.assertFalse(QUrl('b') < 'a')
    forever = QDeadlineTimer.ForeverConstant.Forever
    self.assertTrue(QDeadlineTimer(5) < forever)
    for wrong in (lambda: QPoint(1, 2) * Qt.AlignmentFlag.AlignLeft,
                  lambda: QPointF(1, 2) + 1, lambda: QPointF(1, 2) < 'x',
                  lambda: QUrl('a') < 5, lambda: QUrl('a') < None):
      with self.assertRaises(TypeError):
        wrong()

  def test_equal_converts_nothing(self) -> None:
    """'==' and '!=' are as they were: what is no object of the class is not
    equal to one."""
    from cutienator.QtQml import QJSPrimitiveValue
    self.assertFalse(QJSPrimitiveValue(5) == 5)
    self.assertTrue(QJSPrimitiveValue(5) != 5)
    self.assertFalse(QCborValue(5) == 5)
    self.assertFalse(QCborValue(b'x') == b'x')
    self.assertFalse(QUrl('a') == 'a')

  def test_a_class_of_a_program(self) -> None:
    """A class built on a cute one takes part, and its own operator goes
    first."""

    class Spot(QPointF):
      """A point that counts how often it was added to."""

      added = 0

      def __radd__(self, other: Any) -> Any:
        """Counts, and adds."""
        self.added += 1
        return QPointF(self) + other

    spot = Spot(1, 1)
    self.assertEqual(spot + QPoint(1, 1), QPointF(2, 2))
    self.assertEqual(QPointF(1, 1) + spot, QPointF(2, 2))
    self.assertEqual(spot.added, 1)


class TestChar(unittest.TestCase):
  """One 'char' of C++: a letter, a number or a byte."""

  def test_a_class_that_writes_insert(self) -> None:
    """A program's own 'insert' and 'remove' are not called by the function
    of Qt it asks: 'super().insert(0, 65)' would never end."""

    class Data(QByteArray):
      """Has an 'insert' and a 'remove' of its own."""

      def insert(self, i: int, c: int) -> Any:
        """Asks Qt's."""
        return super().insert(i, c)

      def remove(self, *args: Any) -> None:
        """Never called here."""
        raise RuntimeError('remove')

    data = Data(b'bc')
    data.insert(0, 65)
    self.assertEqual(bytes(data), b'Abc')
    self.assertEqual(data.erase(1), 1)
    self.assertEqual(bytes(data), b'Ac')

  def test_a_number_is_a_char(self) -> None:
    """Every function of QByteArray with a 'char' takes a number, a letter
    of Latin-1 and one byte, those above 127 too."""
    for number in (0, 65, 200, 255):
      byte = bytes((number,))
      text = b'x' + byte + b'y' + byte
      for given in (number, chr(number), byte, bytearray(byte),
                    memoryview(byte)):
        with self.subTest(number=number, given=type(given).__name__):
          data = QByteArray(text)
          self.assertEqual(data.indexOf(given), 1)
          self.assertEqual(data.indexOf(given, 2), 3)
          self.assertEqual(data.lastIndexOf(given), 3)
          self.assertEqual(data.lastIndexOf(given, 2), 1)
          self.assertEqual(data.count(given), 2)
          self.assertTrue(data.contains(given))
          self.assertTrue(data.endsWith(given))
          self.assertFalse(data.startsWith(given))
          self.assertEqual(
              [bytes(one) for one in data.split(given)], [b'x', b'y', b''])
          self.assertEqual(bytes(QByteArray(3, given)), byte * 3)
          self.assertEqual(bytes(QByteArray(b'ab').fill(given)), byte * 2)
          self.assertEqual(bytes(QByteArray().fill(given, 3)), byte * 3)
          self.assertEqual(bytes(QByteArray().assign(2, given)), byte * 2)
          self.assertEqual(
              bytes(QByteArray(b'ab').leftJustified(4, given)),
              b'ab' + byte * 2)
          self.assertEqual(
              bytes(QByteArray(b'ab').rightJustified(4, given, True)),
              byte * 2 + b'ab')
          self.assertEqual(
              bytes(QByteArray(text).replace(given, b'--')), b'x--y--')
          self.assertEqual(
              bytes(QByteArray(text).replace(given, 0x2E)), b'x.y.')
          data.resize(6, given)
          self.assertEqual(bytes(data), text + byte * 2)

  def test_a_char_is_added(self) -> None:
    """Where a longer text is added as well, a number is one byte."""
    for given in (200, chr(200), b'\xc8'):
      with self.subTest(given=given):
        data = QByteArray(b'ab')
        data.append(given)
        data.prepend(given)
        data.push_back(given)
        data.push_front(given)
        self.assertEqual(bytes(data), b'\xc8\xc8ab\xc8\xc8')
        data = QByteArray(b'ab')
        data.append(2, given)
        data.prepend(1, given)
        data.insert(1, 2, given)
        self.assertEqual(bytes(data), b'\xc8' * 3 + b'ab\xc8\xc8')
    for given in (200, b'\xc8'):
      data = QByteArray(b'ab')
      data.insert(1, given)
      self.assertEqual(bytes(data), b'a\xc8b')

  def test_a_byte_array_is_a_char(self) -> None:
    """A QByteArray of one byte is taken, one above 127 too; one of two is
    looked for whole, and is no 'char' where Qt takes that alone."""
    for raw in (b'n', b'\xff'):
      with self.subTest(raw=raw):
        one, data = QByteArray(raw), QByteArray(b'a' + raw + b'b')
        self.assertEqual([bytes(i) for i in data.split(one)], [b'a', b'b'])
        self.assertEqual(data.indexOf(one), 1)
        self.assertEqual(bytes(data.leftJustified(4, one)), b'a%sb%s' % (
            raw, raw))
        self.assertEqual(bytes(QByteArray(2, one)), raw * 2)
        self.assertEqual(bytes(QByteArray(b'x').append(one)), b'x' + raw)
    percent = QByteArray(b'_')
    self.assertEqual(
        bytes(QByteArray(b'a_20b').percentDecoded(percent)), b'a b')
    self.assertEqual(QByteArray(b'abc').indexOf(QByteArray(b'bc')), 1)
    for wrong in (QByteArray(b'ab'), QByteArray()):
      with self.assertRaises(TypeError):
        QByteArray(b'abc').split(wrong)

  def test_a_base_is_no_letter(self) -> None:
    """A number beside a float alone stays the base of a whole number, and
    is the letter of the form only where a precision follows."""
    self.assertEqual(bytes(QByteArray.number(255.0, 16)), b'ff')
    self.assertEqual(bytes(QByteArray().setNum(255.0, 16)), b'ff')
    self.assertEqual(bytes(QByteArray.number(255.0, 'f', 1)), b'255.0')
    self.assertEqual(bytes(QByteArray.number(255.0, ord('f'), 1)), b'255.0')
    for call in (QByteArray.number, QByteArray().setNum):
      with self.assertRaises(TypeError):
        call(2.5, 16)

  def test_a_char_of_a_written_form(self) -> None:
    """The mark between the digits, the mark of a percent encoding, and the
    letter a number is written by."""
    self.assertEqual(bytes(QByteArray(b'ab').toHex(58)), b'61:62')
    self.assertEqual(bytes(QByteArray(b'ab').toHex(b':')), b'61:62')
    self.assertEqual(bytes(QByteArray(b'ab').toHex(0)), b'6162')
    nothing = QByteArray()
    self.assertEqual(bytes(QByteArray(b'a b').toPercentEncoding(
        nothing, nothing, ord('_'))), b'a_20b')
    self.assertEqual(
        bytes(QByteArray(b'a_20b').percentDecoded(ord('_'))), b'a b')
    self.assertEqual(bytes(QByteArray.fromPercentEncoding(
        QByteArray(b'a_20b'), ord('_'))), b'a b')
    self.assertEqual(bytes(QByteArray.number(2.5, ord('f'), 2)), b'2.50')
    self.assertEqual(bytes(QByteArray().setNum(2.5, b'f', 1)), b'2.5')
    self.assertEqual(bytes(QByteArray.number(10, 2)), b'1010')

  def test_a_view_and_a_device(self) -> None:
    """The functions of a QByteArrayView, and 'putChar' and 'ungetChar'."""
    for given in (200, chr(200), b'\xc8'):
      with self.subTest(given=given):
        view = QByteArrayView(b'a\xc8b\xc8')
        self.assertEqual(view.indexOf(given), 1)
        self.assertEqual(view.lastIndexOf(given), 3)
        self.assertEqual(view.count(given), 2)
        self.assertTrue(view.contains(given))
        self.assertTrue(view.endsWith(given))
        self.assertFalse(view.startsWith(given))
        buffer = QBuffer()
        buffer.open(QIODevice.OpenModeFlag.ReadWrite)
        self.assertTrue(buffer.putChar(given))
        self.assertEqual(bytes(buffer.data()), b'\xc8')
        buffer.seek(1)
        buffer.ungetChar(given)
        self.assertEqual(bytes(buffer.data()), b'\xc8')

  def test_what_is_no_char(self) -> None:
    """A number that is no byte, a letter past Latin-1 and a longer text are
    wrong values; a bool, two bytes and None no 'char' at all."""
    data = QByteArray(b'abc')
    device = QBuffer()
    device.open(QIODevice.OpenModeFlag.ReadWrite)
    for call in (data.fill, data.split, data.toHex, data.indexOf,
                 device.putChar):
      for wrong in (256, -1, 2 ** 40, chr(0x20AC), 'ab', ''):
        with self.subTest(call=call, wrong=wrong):
          with self.assertRaises(ValueError):
            call(wrong)
    for call in (data.fill, data.split, data.count, device.putChar):
      for wrong in (True, None, 2.5, [65]):
        with self.subTest(call=call, wrong=wrong):
          with self.assertRaises(TypeError):
            call(wrong)
    for call in (data.fill, data.split, data.toHex, device.putChar):
      with self.assertRaises((TypeError, ValueError)):
        call(b'ab')
    self.assertEqual(bytes(data), b'abc')
    self.assertEqual(data.indexOf(b'bc'), 1)


class TestCbor(unittest.TestCase):
  """Bytes are a key of a QCborMap, and stay bytes."""

  def test_bytes_are_a_key(self) -> None:
    """Looked up, asked for, found, taken and removed, bytes that are a text
    in UTF-8 and bytes that are none."""
    for raw, key in ((raw, kind(raw)) for raw in (b'x', b'a\xff\x00z')
                     for kind in (bytes, bytearray, memoryview, QByteArray)):
      with self.subTest(raw=raw, key=type(key).__name__):
        held = QCborMap()
        held.insert(QCborValue(QByteArray(raw)), QCborValue(7))
        self.assertEqual(held.value(key).toInteger(), 7)
        self.assertEqual(held[key].toInteger(), 7)
        self.assertTrue(held.contains(key))
        self.assertEqual(held.constFind(key).value().toInteger(), 7)
        self.assertEqual(held.find(key).value().toInteger(), 7)
        self.assertEqual(held.take(key).toInteger(), 7)
        self.assertEqual(held.size(), 0)
        held.insert(key, QCborValue(8))
        self.assertEqual(held.keys()[0].type(), QCborValue.Type.ByteArray)
        self.assertEqual(bytes(held.keys()[0].toByteArray()), raw)
        held.remove(key)
        self.assertEqual(held.size(), 0)

  def test_bytes_and_text_are_two_keys(self) -> None:
    """Also where the value has to be made a QCborValue too."""
    held = QCborMap()
    held.insert(b'x', 1)
    held.insert('x', 2)
    held.insert(b'y', b'\xff')
    self.assertEqual(held.size(), 3)
    self.assertEqual(held.value(b'x').toInteger(), 1)
    self.assertEqual(held.value('x').toInteger(), 2)
    self.assertFalse(held.contains('y'))
    self.assertEqual(bytes(held.value(b'y').toByteArray()), b'\xff')

  def test_made_of_values(self) -> None:
    """A QCborMap of a dict, its keys of every sort, and a QCborArray of a
    list or tuple, with None as null and more of them inside."""
    given = {'a': 1, 2: b'\xff', b'k': None, 'more': [True, {'b': 2.5}]}
    self.assertEqual(
        noted(QCborMap(given)),
        '{"a": 1, 2: h\'ff\', h\'6b\': null, "more": [true, {"b": 2.5}]}')
    self.assertEqual(
        noted(QCborArray([1, 'a', None, (2, b'\x01'), {3: []}])),
        '[1, "a", null, [2, h\'01\'], {3: []}]')
    self.assertEqual(QCborArray(()).size(), 0)
    self.assertEqual(QCborMap({}).size(), 0)
    self.assertEqual(noted(QCborMap({(1, 2): 3})), '{[1, 2]: 3}')
    for wrong in ({'a': QPoint(1, 2)}, {'a': [object()]}, {1j: 3}):
      with self.assertRaises(TypeError):
        QCborMap(wrong)
    with self.assertRaises(TypeError):
      QCborArray([1, {2}])

  def test_written_with_brackets(self) -> None:
    """'map[key] = value', a new key and an old one, and
    'array[place] = value'."""
    held = QCborMap()
    held['a'] = 1
    held[5] = 'five'
    held[b'x'] = None
    held['a'] = [1, 2]
    self.assertEqual(noted(held), '{"a": [1, 2], 5: "five", h\'78\': null}')
    row = QCborArray([1, 2, 3])
    row[0] = 'x'
    row[-1] = {'k': b'v'}
    self.assertEqual(noted(row), '["x", 2, {"k": h\'76\'}]')
    for place in (3, -4, 2 ** 40):
      with self.assertRaises(IndexError):
        row[place] = 1
    with self.assertRaises(TypeError):
      held['a'] = object()


class TestJson(unittest.TestCase):
  """A QJsonObject is a dict of its values, and a QJsonArray a list."""

  GIVEN = {'a': 1, 'b': None, 'c': [1.5, {'d': 'x'}], 'e': True}
  TEXT = b'{"a":1,"b":null,"c":[1.5,{"d":"x"}],"e":true}'

  def test_made_of_values(self) -> None:
    """In one call, with others inside."""
    self.assertEqual(written(QJsonObject(self.GIVEN)), self.TEXT)
    self.assertEqual(
        written(QJsonArray([1, 'a', None, (2, 3), self.GIVEN])),
        b'[1,"a",null,[2,3],%s]' % self.TEXT)
    inner = QJsonObject({'n': QJsonValue(5), 'o': QJsonArray([1])})
    self.assertEqual(written(inner), b'{"n":5,"o":[1]}')
    self.assertEqual(written(QJsonObject({'o': inner})),
                     b'{"o":{"n":5,"o":[1]}}')
    self.assertEqual(QJsonObject({}).size(), 0)
    self.assertEqual(QJsonArray([]).size(), 0)
    self.assertEqual(
        QJsonObject({'n': 2 ** 53 + 1}).value('n').toInteger(), 2 ** 53 + 1)

  def test_a_class_of_a_program_is_made_of_values(self) -> None:
    """One that writes 'append' or 'insert' itself is filled by Qt's, as in
    C++, before its own '__init__' goes on."""

    class Row(QJsonArray):
      """Refuses to be added to."""

      def append(self, *args: Any) -> None:
        """Never called here."""
        raise RuntimeError('append')

    class Names(QJsonObject):
      """Refuses to be added to."""

      def insert(self, *args: Any) -> None:
        """Never called here."""
        raise RuntimeError('insert')

    row, names = Row([1, 2]), Names({'a': 1})
    self.assertEqual(written(row), b'[1,2]')
    self.assertEqual(written(names), b'{"a":1}')
    row[0], names['a'] = 5, None
    self.assertEqual(written(row), b'[5,2]')
    self.assertEqual(written(names), b'{"a":null}')

  def test_what_json_has_not(self) -> None:
    """A value JSON has no word for is refused, never written as null, and
    so is a key that is no text."""
    for wrong in ({'a': QPoint(1, 2)}, {'a': object()}, {1: 2},
                  {'a': {'b': {3}}}, {'a': [b'x']}, {'a': 1j}):
      with self.subTest(wrong=str(wrong)[:20]):
        with self.assertRaises(TypeError):
          QJsonObject(wrong)
        with self.assertRaises(TypeError):
          QJsonArray([wrong])
    with self.assertRaises(TypeError):
      QJsonArray('abc')
    with self.assertRaises(OverflowError):
      QJsonArray([2 ** 70])

  def test_taken_where_one_is_taken(self) -> None:
    """A function taking a QJsonObject or a QJsonArray takes a dict or a
    list."""
    self.assertEqual(written(self.GIVEN), self.TEXT)
    self.assertEqual(written([1, 2]), b'[1,2]')
    self.assertEqual(QJsonValue({'a': 1}).type(), QJsonValue.Type.Object)
    document = QJsonDocument()
    document.setObject({'k': [1]})
    self.assertEqual(document.object().value('k').type(),
                     QJsonValue.Type.Array)
    self.assertEqual(
        QCborMap.fromJsonObject({'a': 1}).value('a').toInteger(), 1)

  def test_written_with_brackets(self) -> None:
    """'object[key] = value', and 'array[place] = value' at a place there
    is, counted from the end where it is below 0."""
    held = QJsonObject()
    held['name'] = 'Hero'
    held['level'] = 1
    held['level'] = 2
    held['tags'] = ['a', {'b': None}]
    held['none'] = None
    self.assertEqual(
        written(held),
        b'{"level":2,"name":"Hero","none":null,"tags":["a",{"b":null}]}')
    row = QJsonArray([1, 2, 3])
    row[0] = 'x'
    row[-1] = held
    self.assertEqual(row[0].toString(), 'x')
    self.assertEqual(row.at(2).toObject(), held)
    self.assertEqual(row.size(), 3)
    for place in (3, -4, 2 ** 40):
      with self.assertRaises(IndexError):
        row[place] = 1
    for wrong in (object(), QPoint(1, 2), b'x'):
      with self.assertRaises(TypeError):
        row[0] = wrong
      with self.assertRaises(TypeError):
        held['name'] = wrong
    with self.assertRaises(TypeError):
      held[5] = 1

  def test_a_message_of_a_channel(self) -> None:
    """A transport of QWebChannel hands over a dict, and the channel
    answers."""
    try:
      from cutienator.QtWebChannel import QWebChannel
      from cutienator.QtWebChannel import QWebChannelAbstractTransport
      channel = QWebChannel()
    except (ImportError, NotImplementedError) as missing:
      self.skipTest('QtWebChannel is not here: %s' % missing)
    got = []

    class Transport(QWebChannelAbstractTransport):
      """Notes what the channel sends."""

      def sendMessage(self, message: Any) -> None:
        """Notes it."""
        got.append(written(message))

    transport = Transport()
    channel.connectTo(transport)
    transport.messageReceived.emit({'type': 3, 'id': 1}, transport)
    self.assertEqual(len(got), 1)
    self.assertIn(b'"id":1', got[0])


class TestMembersAndMemory(unittest.TestCase):
  """The data members of three structs, and what Qt reads and writes."""

  @classmethod
  def setUpClass(cls) -> None:
    """A QProcess wants an application."""
    cls.app = QCoreApplication.instance() or QCoreApplication(['p204'])

  def test_the_flags_of_a_process(self) -> None:
    """Written into the struct, read from it, and handed to Qt with it."""
    flag = QProcess.UnixProcessFlag
    held = QProcess.UnixProcessParameters()
    self.assertEqual(held.flags, QProcess.UnixProcessFlags(0))
    held.flags = flag.CreateNewSession
    self.assertEqual(held.flags, flag.CreateNewSession)
    held.flags = flag.CreateNewSession | flag.CloseFileDescriptors
    self.assertEqual(
        QProcess.UnixProcessParameters(held).flags,
        flag.CreateNewSession | flag.CloseFileDescriptors)
    for wrong in ('x', 5.5, None, Qt.AlignmentFlag.AlignLeft):
      with self.assertRaises(TypeError):
        held.flags = wrong
    self.assertEqual(
        held.flags, flag.CreateNewSession | flag.CloseFileDescriptors)

  @unittest.skipUnless(sys.platform.startswith('linux'), 'a session of Unix')
  def test_a_process_of_a_session_of_its_own(self) -> None:
    """The child begins a new session, as the flag says."""
    held = QProcess.UnixProcessParameters()
    held.flags = QProcess.UnixProcessFlag.CreateNewSession
    process = QProcess()
    process.setUnixProcessParameters(held)
    process.start(sys.executable, [
        '-S', '-c', 'import os; print(os.getsid(0) == os.getpid())'])
    self.assertTrue(process.waitForFinished(20000))
    self.assertEqual(
        bytes(process.readAllStandardOutput()).strip(), b'True')

  def test_why_base64_was_refused(self) -> None:
    """'decodingStatus' says what was wrong."""
    status = QByteArray.Base64DecodingStatus
    strict = QByteArray.Base64Option.AbortOnBase64DecodingErrors
    for text, wanted in ((b'YWJj', status.Ok), (b'YW#j',
                                                status.IllegalCharacter),
                         (b'YWJj=', status.IllegalInputLength),
                         (b'YWJj=AAA', status.IllegalPadding)):
      with self.subTest(text=text):
        found = QByteArray.fromBase64Encoding(QByteArray(text), strict)
        self.assertEqual(found.decodingStatus, wanted)
        self.assertIs(bool(found), wanted == status.Ok)
    held = QByteArray.FromBase64Result()
    held.decodingStatus = status.IllegalPadding
    self.assertEqual(held.decodingStatus, status.IllegalPadding)
    self.assertFalse(held)
    for wrong in ('x', None, QByteArray.Base64Option.OmitTrailingEquals):
      with self.assertRaises(TypeError):
        held.decodingStatus = wrong

  def test_the_flags_of_a_converter(self) -> None:
    """The State of a converter keeps what it was made with."""
    flag = QStringConverterBase.Flag
    held = QStringConverterBase.State(flag.Stateless)
    self.assertEqual(held.flags, flag.Stateless)
    held.flags = flag.Stateless | flag.WriteBom
    self.assertEqual(held.flags, flag.Stateless | flag.WriteBom)
    with self.assertRaises(TypeError):
      held.flags = Qt.AlignmentFlag.AlignLeft

  def test_a_decoder_writes_into_memory(self) -> None:
    """'appendToBuffer' writes letters of UTF-16 into memory as large as
    'requiredSpace' says, and nowhere else."""
    decoder = QStringDecoder(QStringConverter.Encoding.Utf8)
    raw = 'ab\u00e6\u20ac'.encode('utf-8')
    room = array.array('H', [7] * decoder.requiredSpace(len(raw)))
    begin, _ = room.buffer_info()
    after = decoder.appendToBuffer(room, raw)
    self.assertEqual((after - begin) // 2, 4)
    self.assertEqual(room[:4].tobytes().decode('utf-16-le'),
                     'ab\u00e6\u20ac')
    held = bytearray(2 * decoder.requiredSpace(1))
    decoder.appendToBuffer(held, QByteArray(b'x'))
    self.assertEqual(held[:2], b'x\x00')
    with self.assertRaises(ValueError):
      decoder.appendToBuffer(array.array('H', [0, 0]), b'abcd')
    with self.assertRaises(ValueError):
      decoder.appendToBuffer(None, b'abcd')
    for wrong in (QChar('x'), b'12345678901234567890', 'x' * 40, 12345):
      with self.subTest(wrong=type(wrong).__name__):
        with self.assertRaises(TypeError):
          decoder.appendToBuffer(wrong, b'ab')

  def test_a_byte_is_erased_by_its_place(self) -> None:
    """'erase(place)' and 'erase(first, last)' take places and give the
    place after what went."""
    data = QByteArray(b'abcdef')
    self.assertEqual(data.erase(0), 0)
    self.assertEqual(bytes(data), b'bcdef')
    self.assertEqual(data.erase(4), 4)
    self.assertEqual(bytes(data), b'bcde')
    self.assertEqual(data.erase(1, 3), 1)
    self.assertEqual(bytes(data), b'be')
    self.assertEqual(data.erase(2, 2), 2)
    self.assertEqual(bytes(data), b'be')
    for wrong in ((2,), (-1,), (0, 3), (1, 0), (-1, 1), (2 ** 40,)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(IndexError):
          data.erase(*wrong)
    for wrong in ((b'e',), ('e',), (None,), ('b', 'e'), (0, None)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          data.erase(*wrong)
    self.assertEqual(bytes(data), b'be')

  def test_raw_data_of_any_bytes(self) -> None:
    """'setRawData' reads bytes that are no text, and keeps them."""
    raw = b'a\xff\x00z'
    data = QByteArray()
    for given in (raw, QByteArray(raw)):
      with self.subTest(given=type(given).__name__):
        self.assertEqual(bytes(data.setRawData(given, 4)), raw)
        self.assertEqual(bytes(data.setRawData(given, 2)), raw[:2])
    self.assertEqual(bytes(data.setRawData('abc', 3)), b'abc')
    data.setRawData(None, 3)
    self.assertEqual(bytes(data), b'')
    changed = bytearray(raw)
    data.setRawData(changed, 4)
    changed[0] = 0x62
    del changed
    self.assertEqual(bytes(data), raw)
    for wrong, many in ((raw, 5), (raw, -1), (QByteArray(raw), 5)):
      with self.assertRaises(ValueError):
        data.setRawData(wrong, many)

  def test_a_primitive_value_of_a_type(self) -> None:
    """'QJSPrimitiveValue(type, value)' takes the value itself, or memory
    that holds one; a number is never an address."""
    from cutienator.QtQml import QJSPrimitiveValue
    of = QMetaType.Type
    kind = QJSPrimitiveValue.Type
    for type_, given, wanted in (
        (of.Int, 5, kind.Integer), (of.Bool, True, kind.Boolean),
        (of.Double, 2.5, kind.Double), (of.QString, 'ab', kind.String)):
      with self.subTest(type=type_):
        made = QJSPrimitiveValue(QMetaType(type_), given)
        self.assertEqual(made.type(), wanted)
        self.assertEqual(made.toVariant().value(), given)
    held = QJSPrimitiveValue(QMetaType(of.Int), ctypes.c_int(7))
    self.assertEqual(held.toInteger(), 7)
    self.assertEqual(
        QJSPrimitiveValue(QMetaType(of.Double), 3).toDouble(), 3.0)
    for type_, wrong in ((of.QString, 5), (of.Double, 'x'), (of.Bool, 5),
                         (of.Int, True), (of.Int, 'x'), (of.Bool, None),
                         (of.QString, bytearray(64))):
      with self.subTest(type=type_, wrong=wrong):
        with self.assertRaises((TypeError, ValueError)):
          QJSPrimitiveValue(QMetaType(type_), wrong)
    with self.assertRaises(OverflowError):
      QJSPrimitiveValue(QMetaType(of.Int), 2 ** 40)


class TestNames(unittest.TestCase):
  """Names of QtCore that were not there."""

  def test_a_text_marked_for_later(self) -> None:
    """The five markers give back the text they are handed, the last with
    its comment."""
    self.assertEqual(QtCore.QT_TR_NOOP('Open'), 'Open')
    self.assertEqual(QtCore.QT_TR_NOOP_UTF8('Open'), 'Open')
    self.assertEqual(QtCore.QT_TRANSLATE_NOOP('Menu', 'Open'), 'Open')
    self.assertEqual(QtCore.QT_TRANSLATE_NOOP_UTF8('Menu', 'Open'), 'Open')
    self.assertEqual(
        QtCore.QT_TRANSLATE_NOOP3('Menu', 'Open', 'a file'),
        ('Open', 'a file'))
    self.assertEqual(QCoreApplication.translate(
        'Menu', QtCore.QT_TRANSLATE_NOOP('Menu', 'Open')), 'Open')
    for wrong in (lambda: QtCore.QT_TR_NOOP(5), lambda: QtCore.QT_TR_NOOP(),
                  lambda: QtCore.QT_TRANSLATE_NOOP('Menu', None)):
      with self.assertRaises(TypeError):
        wrong()

  def test_the_type_of_an_ipc_key(self) -> None:
    """'QNativeIpcKey.DefaultTypeForOs' is the type a new key has."""
    self.assertEqual(
        QNativeIpcKey.DefaultTypeForOs, QNativeIpcKey('name').type())
    self.assertIsInstance(
        QNativeIpcKey.DefaultTypeForOs, QNativeIpcKey.Type)


if __name__ == '__main__':
  unittest.main()
