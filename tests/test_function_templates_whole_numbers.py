"""
TestFunctionTemplatesWholeNumbers tests the templates of Qt that take
their type from an argument, a whole number or a buffer of them, written
by hand on 2026-12-06: the type is that of what is given, as C++'s
'QTypeRevision::fromMajorVersion(quint8(6))' is
'QTypeRevision.fromMajorVersion(quint8(6))'. They run against the real
target files. Where a check stands on a ritual the target files here do
not have, it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestFunctionTemplatesWholeNumbers(BaseTest):
  """The type taken from the argument, as C++ takes it."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_valid_segments(self) -> None:
    """Qt's test of a segment, for each type of whole number."""
    from cutienator.cute import qint16, qint64, quint8, quint32, quint64
    from cutienator.QtCore import QTypeRevision, Qt
    valid = QTypeRevision.isValidSegment
    self.assertTrue(self._orSkip(lambda: valid(0)))
    self.assertTrue(valid(254))
    self.assertFalse(valid(255))
    self.assertFalse(valid(-1))
    self.assertTrue(valid(True))
    self.assertTrue(valid(False))
    self.assertTrue(valid(quint8(254)))
    self.assertFalse(valid(quint8(255)))
    self.assertFalse(valid(qint16(-3)))
    #  Numbers C++'s 'int' cannot hold, of the wider types and of Python.
    self.assertFalse(valid(quint32(2 ** 32 - 1)))
    self.assertFalse(valid(qint64(-2 ** 63)))
    self.assertFalse(valid(quint64(2 ** 64 - 1)))
    self.assertFalse(valid(2 ** 40))
    self.assertFalse(valid(-2 ** 31 - 1))
    #  C++ takes no enum here, so neither does Python.
    with self.assertRaises(TypeError):
      valid(Qt.AlignLeft)
    #  A float is C++'s 'double', a whole one too, and Qt takes none.
    for number in (2.0, 2.5, 3 + 0j):
      with self.assertRaises(TypeError):
        valid(number)

  def test_revisions_of_versions(self) -> None:
    """A revision of a major and a minor version, or of one alone."""
    from cutienator.cute import qint64, quint8
    from cutienator.QtCore import QTypeRevision, Qt
    both = self._orSkip(lambda: QTypeRevision.fromVersion(3, 4))
    self.assertTrue(both == QTypeRevision(3, 4))
    sized = QTypeRevision.fromVersion(quint8(6), qint64(12))
    self.assertEqual((sized.majorVersion(), sized.minorVersion()), (6, 12))
    bools = QTypeRevision.fromVersion(True, False)
    self.assertEqual((bools.majorVersion(), bools.minorVersion()), (1, 0))
    major = QTypeRevision.fromMajorVersion(254)
    self.assertEqual(major.majorVersion(), 254)
    self.assertFalse(major.hasMinorVersion())
    minor = QTypeRevision.fromMinorVersion(quint8(12))
    self.assertEqual(minor.minorVersion(), 12)
    self.assertFalse(minor.hasMajorVersion())
    #  What Qt asks not to be given never reaches C++.
    for call in (lambda: QTypeRevision.fromVersion(300, 2),
                 lambda: QTypeRevision.fromVersion(1, 255),
                 lambda: QTypeRevision.fromMajorVersion(-1),
                 lambda: QTypeRevision.fromMinorVersion(2 ** 40)):
      with self.assertRaises(ValueError):
        call()
    with self.assertRaises(TypeError):
      QTypeRevision.fromMajorVersion(Qt.AlignLeft)
    #  Nor does a whole float pass for the whole number it equals.
    for call in (lambda: QTypeRevision.fromVersion(6.0, 12),
                 lambda: QTypeRevision.fromVersion(6, 12.0),
                 lambda: QTypeRevision.fromVersion(6.0, 12.0),
                 lambda: QTypeRevision.fromVersion(True, 3 + 0j),
                 lambda: QTypeRevision.fromMajorVersion(6.0),
                 lambda: QTypeRevision.fromMinorVersion(12.0)):
      with self.assertRaises(TypeError):
        call()

  def test_revisions_of_encoded_numbers(self) -> None:
    """A revision of its one number; the types Qt refuses."""
    from cutienator.cute import qint16, quint8, quint16, quint64
    from cutienator.QtCore import QTypeRevision
    revision = self._orSkip(lambda: QTypeRevision.fromEncodedVersion(258))
    self.assertTrue(revision == QTypeRevision(1, 2))
    encoded = QTypeRevision(12, 6).toEncodedVersion(quint16)
    back = QTypeRevision.fromEncodedVersion(encoded)
    self.assertTrue(back == QTypeRevision(12, 6))
    self.assertFalse(
        QTypeRevision.fromEncodedVersion(quint64(0xffff)).isValid())
    for number in (quint8(5), qint16(5), True):
      with self.assertRaises(TypeError):
        QTypeRevision.fromEncodedVersion(number)
    for number in (65536, -1, 2 ** 40):
      with self.assertRaises(ValueError):
        QTypeRevision.fromEncodedVersion(number)
    with self.assertRaises(TypeError):
      QTypeRevision.fromEncodedVersion(258.0)

  def test_arg_of_whole_numbers(self) -> None:
    """Qt writes an int and a bool by the template of each, a sized
    number with a sign or without one."""
    from cutienator.cute import qint16, qint64, quint8, quint64
    from cutienator.QtCore import QChar, QString
    text = QString('<%1>')
    self.assertEqual(self._orSkip(lambda: text.arg(5)), '<5>')
    self.assertEqual(text.arg(-5, 6), '<    -5>')
    self.assertEqual(text.arg(255, 0, 16), '<ff>')
    self.assertEqual(text.arg(7, 4, 10, QChar(48, 0)), '<0007>')
    self.assertEqual(text.arg(True), '<1>')
    self.assertEqual(text.arg(False, 3), '<  0>')
    self.assertEqual(text.arg(quint8(255), 0, 2), '<11111111>')
    self.assertEqual(text.arg(qint16(-1)), '<-1>')
    self.assertEqual(text.arg(qint64(-2 ** 63)), '<-9223372036854775808>')
    self.assertEqual(text.arg(quint64(2 ** 64 - 1), 0, 16),
                     '<ffffffffffffffff>')
    #  An int C++'s 'int' cannot hold is the wider number with a sign.
    self.assertEqual(text.arg(5000000000), '<5000000000>')
    self.assertEqual(text.arg(-2 ** 63), '<-9223372036854775808>')
    with self.assertRaises(OverflowError):
      text.arg(2 ** 63)
    self.assertEqual(QString(QString('%1 of %2').arg(3)).arg(9), '3 of 9')
    self.assertEqual(text.arg(35, 0, 36), '<z>')
    #  Qt asks for a base from 2 to 36: with 0 or 1 it ends the program.
    for base in (0, 1, True, 37, -1):
      with self.assertRaises(ValueError):
        text.arg(255, 0, base)
    #  A complex number is no whole number of C++, a whole one too.
    with self.assertRaises(TypeError):
      text.arg(3 + 0j)

  def test_arg_of_enum_members(self) -> None:
    """A member of an enum is written as its number; a scoped enum is
    refused, as by C++."""
    from cutienator.QtCore import QString, Qt
    text = QString('<%1>')
    self.assertEqual(self._orSkip(lambda: text.arg(Qt.AlignRight)), '<2>')
    self.assertEqual(text.arg(Qt.Key.Key_A, 0, 16), '<41>')
    self.assertEqual(text.arg(Qt.AlignLeft | Qt.AlignTop), '<33>')
    #  A join is a plain number in C++, an 'int'.
    self.assertEqual(
        text.arg(Qt.AlignLeft | Qt.TextFlag.TextWordWrap), '<4097>')
    with self.assertRaises(TypeError):
      text.arg(Qt.ColorScheme.Dark)
    #  A number 64 bits do not hold is not cut to fit.
    with self.assertRaises(OverflowError):
      text.arg(Qt.Key(2 ** 64))

  def test_arg_of_other_types_waits(self) -> None:
    """Qt's other templates of 'arg' have no cute function yet, and a
    whole 'float' is not written as a whole number meanwhile."""
    from cutienator.QtCore import QString
    text = QString('<%1>')
    for given in ((2.0,), (2.5,), (2.0, 5, 10), ('x',), ('x', 5)):
      with self.assertRaises(NotImplementedError):
        text.arg(*given)

  def test_fill_range(self) -> None:
    """The buffer says the type: 32 bits or 64, without a sign."""
    from cutienator.QtCore import QRandomGenerator
    filled = (ctypes.c_uint32 * 6)()
    self._orSkip(lambda: QRandomGenerator(7).fillRange(filled))
    same = QRandomGenerator(7)
    self.assertEqual(list(filled), [same.generate() for _ in range(6)])
    wide = (ctypes.c_uint64 * 3)()
    QRandomGenerator(11).fillRange(wide, 2)
    same = QRandomGenerator(11)
    self.assertEqual(list(wide[:2]), [same.generate64() for _ in range(2)])
    self.assertEqual(wide[2], 0)
    row = array.array('Q', [0, 0, 0])
    QRandomGenerator(11).fillRange(row)
    self.assertEqual(list(row[:2]), list(wide[:2]))
    cast = memoryview(bytearray(16)).cast('I')
    QRandomGenerator(7).fillRange(cast)
    self.assertEqual(list(cast), list(filled[:4]))
    QRandomGenerator(7).fillRange((ctypes.c_uint32 * 0)())
    sizes = memoryview(bytearray(2 * ctypes.sizeof(ctypes.c_size_t)))
    sizes = sizes.cast('N')
    QRandomGenerator(7).fillRange(sizes)
    self.assertTrue(all(sizes))
    #  Asked for no number, Qt is left out: nothing is written, and the
    #  generator gives next what it would have given first.
    one = (ctypes.c_uint32 * 1)()
    generator = QRandomGenerator(7)
    generator.fillRange(one, 0)
    self.assertEqual(one[0], 0)
    self.assertEqual(generator.generate(), filled[0])

  def test_fill_range_refusals(self) -> None:
    """What Qt's template refuses, and what the buffer has no room for."""
    from cutienator.QtCore import QRandomGenerator
    generator = QRandomGenerator(7)
    refused = (
        (ctypes.c_int32 * 2)(), (ctypes.c_uint16 * 2)(), bytearray(8),
        array.array('q', [0, 0]), array.array('d', [0.0]),
        ((ctypes.c_uint32 * 2) * 2)(), [0, 0], None, 12345,
        memoryview(bytes(8)).cast('I'),
    )
    for buffer in refused:
      with self.assertRaises(TypeError):
        generator.fillRange(buffer)
    row = array.array('I', [0, 0])
    for count in (3, -1):
      with self.assertRaises(ValueError):
        generator.fillRange(row, count)
    self.assertEqual(list(row), [0, 0])
    #  Memory that does not begin at a multiple of 4 bytes, which Qt asks.
    crooked = memoryview(bytearray(17))[1:].cast('I')
    with self.assertRaises(ValueError):
      generator.fillRange(crooked)
    self.assertEqual(list(crooked), [0, 0, 0, 0])

  def test_encode_type(self) -> None:
    """The number of a view of the text, as Qt itself keeps it."""
    from cutienator.QtCore import QAnyStringView, QByteArray
    encode = QAnyStringView.encodeType
    ofText = self._orSkip(lambda: QAnyStringView('héllo').m_size)
    self.assertEqual(encode('héllo', 5), ofText)
    held = QByteArray(b'hello!')
    self.assertEqual(encode(b'hello!', 6), QAnyStringView(held).m_size)
    self.assertEqual(encode('', 0), QAnyStringView('').m_size)
    #  A view Qt makes of the number reads the size and the tag back.
    letters = 'wide'.encode('utf-16-le')
    view = QAnyStringView(letters, 4, encode('wide', 4))
    self.assertEqual((view.size(), view.isUtf16()), (4, True))
    self.assertEqual(view.toString(), 'wide')
    view = QAnyStringView(b'ab\x00cd', 5, encode(b'ab\x00cd', 5))
    self.assertEqual((view.size(), view.isUtf8()), (5, True))
    for size in (-1, 2 ** 63):
      with self.assertRaises(ValueError):
        encode('abc', size)
    #  The type is that of the text as it is given, also where the size
    #  is one worktoy has to convert.
    self.assertEqual(encode('wide', 4.0), encode('wide', 4))
    self.assertEqual(encode(b'wide', 4.0), encode(b'wide', 4))
    self.assertEqual(encode(bytearray(b'wide'), 4), encode(b'wide', 4))
    for given in (None, 5, held):
      with self.assertRaises(TypeError):
        encode(given, 1)

  def test_is_null(self) -> None:
    """The id that stands for nothing, in each of Qt's four enums."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers
    from cutienator.QtQuick3DUtils import QSSGCameraId, QSSGExtensionId
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    isNull = QQuick3DExtensionHelpers.isNull
    self.assertTrue(self._orSkip(lambda: isNull(QSSGNodeId.Invalid)))
    for cls in (QSSGNodeId, QSSGResourceId, QSSGCameraId, QSSGExtensionId):
      self.assertTrue(isNull(cls.Invalid))
      self.assertTrue(isNull(cls(0)))
      self.assertFalse(isNull(cls(5)))
      self.assertFalse(isNull(cls(2 ** 64 - 1)))
      #  A number 64 bits do not hold is not cut to fit, which would make
      #  'Invalid' of this one.
      with self.assertRaises(OverflowError):
        isNull(cls(2 ** 64))
