"""
TestFunctionTemplatesRestTextBytes tests the templates of Qt's classes of
text and bytes, written by hand on 2026-12-06: a predicate is any callable
of Python ('QString.removeIf', 'QByteArray.removeIf'), a pair of iterators
is one iterable ('QString.assign_helper_char8'), any number of flags are
arguments in either order ('QString.tokenize', whose tokenizer is an
iterator of Python), an array of a size C++ knows as it compiles is memory
of Python and its length ('QByteArrayView.fromArray'), and what Qt gives
as a struct template with no cute class is the value C++ takes it as
('QStringDecoder.decode', 'QStringEncoder.encode') or a tuple of its
members ('QBitArray.bitLocation'). They run against the real target
files. What is refused is refused before C++ and is checked everywhere.
Where a check stands on a ritual written by hand on 2026-12-06 that the
target files here do not have yet, it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterator


class TestFunctionTemplatesRestTextBytes(BaseTest):
  """Qt's templates of text and bytes, called as Python calls them."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_remove_if_refuses_what_is_no_callable(self) -> None:
    """What cannot be called is refused before C++, and nothing goes."""
    from cutienator.QtCore import QByteArray, QString
    text = QString('a1b2')
    data = QByteArray(b'a1b2')
    for wrong in (5, None, 'isDigit', [len]):
      with self.assertRaises(TypeException):
        text.removeIf(wrong)
      with self.assertRaises(TypeException):
        text.removeIf_helper(wrong)
      with self.assertRaises(TypeException):
        data.removeIf(wrong)
      with self.assertRaises(TypeException):
        data.removeIf_helper(wrong)
    with self.assertRaises(TypeError):
      text.removeIf()
    self.assertEqual(text.size(), 4)
    self.assertEqual(bytes(data), b'a1b2')

  def test_remove_if_of_text(self) -> None:
    """Qt asks the callable about each QChar, in order, and removes
    where it says yes."""
    from cutienator.QtCore import QChar, QString
    text = QString('a1b22c333')
    left = self._orSkip(lambda: text.removeIf(lambda c: c.isDigit()))
    self.assertEqual(left, 'abc')
    self.assertEqual(text.size(), 3)
    text = QString('a1b22c333')
    self.assertEqual(text.removeIf_helper(lambda c: c.isDigit()), 6)
    self.assertEqual(text.removeIf_helper(lambda c: False), 0)
    self.assertEqual(text.left(9), 'abc')
    self.assertEqual(text.removeIf_helper(lambda c: True), 3)
    self.assertTrue(text.isEmpty())
    self.assertEqual(QString().removeIf_helper(lambda c: True), 0)
    #  Every element once, from the first to the last, as a QChar of its
    #  own; a letter beyond U+FFFF is two elements, as in C++.
    seen = []
    text = QString('h\u00e9\U0001d11e')
    self.assertEqual(text.removeIf(seen.append), 'h\u00e9\U0001d11e')
    self.assertTrue(all(isinstance(c, QChar) for c in seen))
    gc.collect()
    self.assertEqual(
        [c.unicode() for c in seen], [0x68, 0xe9, 0xd834, 0xdd1e])
    #  What comes back counts as 'bool' has it.
    text = QString('a\u20acb')
    yes = text.removeIf(lambda c: 'yes' if c.unicode() > 0xff else '')
    self.assertEqual(yes, 'ab')

  def test_remove_if_of_text_keeps_what_is_raised(self) -> None:
    """What the callable raises is raised by the call; it is asked no
    more, and the text stays whole."""
    from cutienator.QtCore import QString
    asked = []

    def refuseB(c: Any) -> bool:
      """Removes every letter and raises at 'b'."""
      asked.append(c.unicode())
      if c.unicode() == ord('b'):
        raise ValueError('no b')
      return True

    text = QString('aabcc')
    self._orSkip(lambda: QString('x').removeIf_helper(lambda c: False))
    with self.assertRaises(ValueError) as caught:
      text.removeIf(refuseB)
    self.assertEqual(str(caught.exception), 'no b')
    self.assertEqual(asked, [ord('a'), ord('a'), ord('b')])
    self.assertEqual(text.left(9), 'aabcc')
    with self.assertRaises(KeyboardInterrupt):
      text.removeIf_helper(lambda c: (_ for _ in ()).throw(
          KeyboardInterrupt()))
    self.assertEqual(text.left(9), 'aabcc')
    #  A callable that changes the very text it is asked about ends
    #  nothing: the text is what Qt made of the letters it began with.
    text = QString('a1b2c3')

    def meddle(c: Any) -> bool:
      """Empties the text, then answers."""
      text.clear()
      return c.isDigit()

    self.assertEqual(text.removeIf(meddle), 'abc')

  def test_remove_if_of_bytes(self) -> None:
    """Qt asks the callable about each byte, a str of one letter as 'at'
    gives it."""
    from cutienator.QtCore import QByteArray
    data = QByteArray(b'a1 b2\x00\xff')
    back = self._orSkip(lambda: data.removeIf(lambda c: c.isdigit()))
    self.assertIs(back, data)
    self.assertEqual(bytes(data), b'a b\x00\xff')
    seen = []
    self.assertEqual(data.removeIf_helper(seen.append), 0)
    self.assertEqual(seen, ['a', ' ', 'b', '\x00', '\xff'])
    self.assertEqual(data.removeIf_helper(lambda c: c in ' \x00\xff'), 3)
    self.assertEqual(bytes(data), b'ab')
    self.assertEqual(QByteArray().removeIf_helper(lambda c: True), 0)
    self.assertEqual(data.removeIf_helper(lambda c: True), 2)
    self.assertTrue(data.isEmpty())
    #  What it raises is raised by the call, and the array stays whole.
    data = QByteArray(b'aabcc')
    asked = []

    def refuseB(c: str) -> bool:
      """Removes every byte and raises at 'b'."""
      asked.append(c)
      if c == 'b':
        raise ValueError('no b')
      return True

    with self.assertRaises(ValueError):
      data.removeIf(refuseB)
    self.assertEqual(asked, ['a', 'a', 'b'])
    self.assertEqual(bytes(data), b'aabcc')

  def test_tokenize_refuses_what_qt_refuses(self) -> None:
    """Two flags of one type, a third flag, and a needle of no type Qt
    takes are refused before C++."""
    from cutienator.QtCore import QString, Qt
    text = QString('a,b')
    skip = Qt.SplitBehavior.SkipEmptyParts
    case = Qt.CaseSensitivity.CaseInsensitive
    for wrong in ((), (5,), (None,), (2.5,), (QString(','),),
                  (',', skip, skip), (',', case, case),
                  (',', skip, case, skip), (skip, ',')):
      with self.assertRaises(DispatchException):
        text.tokenize(*wrong)

  def test_tokenize(self) -> None:
    """The tokens of each type of needle, with the flags in either
    order."""
    from cutienator.QtCore import QChar, QLatin1Char, QLatin1String
    from cutienator.QtCore import QString, Qt
    skip = Qt.SplitBehavior.SkipEmptyParts
    keep = Qt.SplitBehavior.KeepEmptyParts
    noCase = Qt.CaseSensitivity.CaseInsensitive
    text = QString('a,b,,c')
    tokens = self._orSkip(lambda: text.tokenize(','))
    self.assertEqual([*tokens], ['a', 'b', '', 'c'])
    self.assertEqual([*text.tokenize(',', skip)], ['a', 'b', 'c'])
    self.assertEqual(
        [*text.tokenize(QChar.fromUcs2(44))], ['a', 'b', '', 'c'])
    self.assertEqual(
        [*text.tokenize(QChar.fromUcs2(44), skip)], ['a', 'b', 'c'])
    self.assertEqual(
        [*text.tokenize(QLatin1Char(','), skip)], ['a', 'b', 'c'])
    self.assertEqual(
        [*text.tokenize(QLatin1String(b','))], ['a', 'b', '', 'c'])
    text = QString('aXbxxc')
    self.assertEqual([*text.tokenize('x')], ['aXb', '', 'c'])
    self.assertEqual([*text.tokenize('x', noCase)], ['a', 'b', '', 'c'])
    self.assertEqual([*text.tokenize('x', noCase, skip)], ['a', 'b', 'c'])
    self.assertEqual([*text.tokenize('x', skip, noCase)], ['a', 'b', 'c'])
    self.assertEqual(
        [*text.tokenize('X', keep, noCase)], ['a', 'b', '', 'c'])
    self.assertEqual(
        [*text.tokenize(QLatin1String(b'X'), noCase, skip)],
        ['a', 'b', 'c'])
    self.assertEqual(
        [*text.tokenize(QChar.fromUcs2(88), skip, noCase)],
        ['a', 'b', 'c'])
    #  Edge values, as Qt's tokenizer has them.
    self.assertEqual([*QString('a--b').tokenize('--')], ['a', 'b'])
    self.assertEqual([*QString('ab').tokenize('')], ['', 'a', 'b', ''])
    self.assertEqual([*QString('').tokenize(',')], [''])
    self.assertEqual([*QString('').tokenize(',', skip)], [])
    self.assertEqual([*QString('abc').tokenize(',')], ['abc'])
    self.assertEqual([*QString(',a,').tokenize(',')], ['', 'a', ''])
    self.assertEqual(
        [*QString('\u00e9\u20ac\U0001d11e\u20acx').tokenize('\u20ac')],
        ['\u00e9', '\U0001d11e', 'x'])

  def test_tokenize_finds_each_token_when_asked(self) -> None:
    """The iterator holds the text it began with: the QString may change
    and go while its tokens are gone through."""
    from cutienator.QtCore import QLatin1String, QString
    text = QString('one two three')
    tokens = self._orSkip(lambda: text.tokenize(' '))  # type: Iterator
    self.assertIs(iter(tokens), tokens)
    self.assertEqual(next(tokens), 'one')
    text.clear()
    text.append('zzz zzz zzz zzz')
    self.assertEqual(next(tokens), 'two')
    del text
    gc.collect()
    self.assertEqual(next(tokens), 'three')
    with self.assertRaises(StopIteration):
      next(tokens)
    with self.assertRaises(StopIteration):
      next(tokens)
    #  One never begun, one left half way, and a needle of Latin-1 the
    #  program lets go of: each ends without harm.
    unused = QString('a b').tokenize(' ')
    del unused
    half = QString('a b c').tokenize(' ')
    self.assertEqual(next(half), 'a')
    half.close()
    del half
    needle = QLatin1String(b' ')
    walk = QString('p q r').tokenize(needle)
    del needle
    gc.collect()
    self.assertEqual([*walk], ['p', 'q', 'r'])

  def test_assign_helper_char8_refuses_what_is_no_byte(self) -> None:
    """What is no iterable of single bytes is refused before C++, and
    the text stays as it was."""
    from cutienator.cute import quint16
    from cutienator.QtCore import QString, Qt
    text = QString('keep')
    with self.assertRaises(TypeException):
      text.assign_helper_char8(5)
    with self.assertRaises(TypeException):
      text.assign_helper_char8(None)
    wrongs = ('abc', [True], [1.0], [b'a'], [None], [quint16(5)],
              [Qt.CaseSensitivity.CaseInsensitive], [[97]])
    for wrong in wrongs:
      with self.assertRaises(TypeError):
        text.assign_helper_char8(wrong)
    for wrong in ([97, 256], [-1], iter([2 ** 40])):
      with self.assertRaises(OverflowError):
        text.assign_helper_char8(wrong)
    for wrong in (['ab'], [''], ['\u20ac'], ['a', '\u0100']):
      with self.assertRaises(ValueError):
        text.assign_helper_char8(wrong)

    def broken() -> Iterator[int]:
      """Gives one byte and raises."""
      yield 97
      raise RuntimeError('broken')

    with self.assertRaises(RuntimeError):
      text.assign_helper_char8(broken())
    self.assertEqual(text.left(9), 'keep')

  def test_assign_helper_char8(self) -> None:
    """Single bytes of every form Python has, read by Qt as UTF-8."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QByteArray, QString
    text = QString('before')
    self._orSkip(lambda: text.assign_helper_char8(b'abc'))
    self.assertEqual(text.left(9), 'abc')
    whole = 'h\u00e9\u20ac\U0001d11e'
    self.assertIsNone(text.assign_helper_char8(whole.encode()))
    self.assertEqual(text.left(9), whole)
    self.assertEqual(text.size(), 5)
    text.assign_helper_char8([104, 105])
    self.assertEqual(text.left(9), 'hi')
    text.assign_helper_char8(b for b in bytearray(b'gen'))
    self.assertEqual(text.left(9), 'gen')
    text.assign_helper_char8([quint8(0xc3), quint8(0xa9)])
    self.assertEqual(text.left(9), '\u00e9')
    text.assign_helper_char8(['\xc3', '\xa9', 'x'])
    self.assertEqual(text.left(9), '\u00e9x')
    text.assign_helper_char8(QByteArray('\u00e9t\u00e9'.encode()))
    self.assertEqual(text.left(9), '\u00e9t\u00e9')
    #  Edge values: nothing, a zero byte, bytes that are no UTF-8, a
    #  letter cut short, and more than the text had room for.
    text.assign_helper_char8(b'')
    self.assertTrue(text.isEmpty())
    text.assign_helper_char8(b'a\x00b')
    self.assertEqual(text.size(), 3)
    self.assertEqual(text.left(9), 'a\x00b')
    text.assign_helper_char8(b'a\xffb')
    self.assertEqual(text.left(9), 'a\ufffdb')
    text.assign_helper_char8(b'a\xe2\x82')
    self.assertEqual(text.left(9), 'a')
    long = '\u20ac' * 5000 + 'x' * 5000
    text.assign_helper_char8(long.encode())
    self.assertEqual(text.size(), 10000)
    self.assertEqual(text.left(10000), long)
    #  The text ends in a zero, as Qt's 'assign' leaves it, and grows on.
    text.assign_helper_char8(b'ab')
    self.assertEqual(text.append('c'), 'abc')

  def test_from_array(self) -> None:
    """A view of every byte of memory of Python, which it holds."""
    from cutienator.QtCore import QByteArray, QByteArrayView
    fromArray = QByteArrayView.fromArray
    view = fromArray(b'ab\x00c')
    self.assertIsInstance(view, QByteArrayView)
    self.assertEqual(view.size(), 4)
    self.assertEqual(bytes(view.toByteArray()), b'ab\x00c')
    #  Memory that can be written is seen, not copied, and cannot change
    #  its length while the view lives.
    memory = bytearray(b'xyz')
    view = fromArray(memory)
    memory[0] = ord('Q')
    self.assertEqual(bytes(view.toByteArray()), b'Qyz')
    with self.assertRaises(BufferError):
      memory.append(1)
    del view
    gc.collect()
    memory.append(1)
    for given, expected in (
        (array.array('B', [1, 2, 3]), b'\x01\x02\x03'),
        (array.array('b', [-1, 2]), b'\xff\x02'),
        ((ctypes.c_char * 3)(b'a', b'b', b'c'), b'abc'),
        ((ctypes.c_ubyte * 2)(7, 8), b'\x07\x08'),
        (memoryview(b'hello')[1:4], b'ell'),
    ):
      self.assertEqual(bytes(fromArray(given).toByteArray()), expected)
    #  An empty array is an empty view that is not null.
    for empty in (b'', bytearray()):
      view = fromArray(empty)
      self.assertEqual(view.size(), 0)
      self.assertFalse(view.isNull())
    #  The view holds bytes nothing else holds.
    view = fromArray(('temp' * 1000).encode())
    gc.collect()
    self.assertEqual(view.size(), 4000)
    self.assertEqual(bytes(view.last(4).toByteArray()), b'temp')
    #  What Qt's template refuses, and what is no array of bytes.
    wrongs = ('abc', [1, 2], (1, 2), 5, None, 2.5, QByteArray(b'ab'),
              array.array('i', [1]), (ctypes.c_bool * 2)(),
              memoryview(b'abcd').cast('B', (2, 2)))
    for wrong in wrongs:
      with self.assertRaises(TypeError):
        fromArray(wrong)
    with self.assertRaises(ValueError):
      fromArray(memoryview(b'abcdef')[::2])

  def test_length_helper_container(self) -> None:
    """The size of a container, as each type says it."""
    from cutienator.QtCore import QByteArray, QByteArrayView, QChar
    from cutienator.QtCore import QSize, QString, QStringList
    size = QByteArrayView.lengthHelperContainer
    self.assertEqual(size(b'abc'), 3)
    self.assertEqual(size(b''), 0)
    self.assertEqual(size(bytearray(4)), 4)
    self.assertEqual(size([1, 2]), 2)
    self.assertEqual(size(()), 0)
    self.assertEqual(size({1: 2}), 1)
    self.assertEqual(size(QByteArray(b'12345')), 5)
    self.assertEqual(size(QByteArrayView.fromArray(b'ab\x00')), 3)
    self.assertEqual(size(QStringList()), 0)
    #  Text is Qt's QString: its size is that of UTF-16.
    self.assertEqual(size('a\u20ac\U0001d11e'), 4)
    self.assertEqual(size(QString('a\u20ac\U0001d11e')), 4)
    self.assertEqual(size(''), 0)
    for wrong in (5, None, 2.5, QSize(1, 2), QChar.fromUcs2(65), len):
      with self.assertRaises(TypeError):
        size(wrong)

  def test_bit_location(self) -> None:
    """The byte of a bit in place, and its mask."""
    import copy
    from cutienator.QtCore import QBitArray
    bits = QBitArray(10)
    bits.setBit(3)
    byte, mask = QBitArray.bitLocation(bits, 3)
    self.assertIsInstance(byte, ctypes.c_ubyte)
    self.assertEqual((byte.value, mask), (8, 8))
    self.assertTrue(byte.value & mask)
    #  As Qt's 'setBit' and 'clearBit' use it.
    byte, mask = QBitArray.bitLocation(bits, 9)
    self.assertEqual((byte.value, mask), (0, 2))
    byte.value |= mask
    self.assertTrue(bits.testBit(9))
    self.assertEqual(bits.count(True), 2)
    byte, mask = QBitArray.bitLocation(bits, 3)
    byte.value &= ~mask & 0xff
    self.assertFalse(bits.testBit(3))
    self.assertEqual(
        [QBitArray.bitLocation(bits, i)[1] for i in range(10)],
        [1, 2, 4, 8, 16, 32, 64, 128, 1, 2])
    #  The bytes are made the array's own first: a copy keeps its bits.
    other = copy.copy(bits)
    byte, mask = QBitArray.bitLocation(other, 0)
    byte.value |= mask
    self.assertTrue(other.testBit(0))
    self.assertFalse(bits.testBit(0))
    #  The byte holds its array.
    byte, mask = QBitArray.bitLocation(QBitArray(16, True), 8)
    gc.collect()
    self.assertEqual((byte.value, mask), (255, 1))
    for wrong in (10, -1, 2 ** 40):
      with self.assertRaises(IndexError):
        QBitArray.bitLocation(bits, wrong)
    with self.assertRaises(IndexError):
      QBitArray.bitLocation(QBitArray(), 0)
    with self.assertRaises(DispatchException):
      QBitArray.bitLocation(5, 0)
    with self.assertRaises(DispatchException):
      QBitArray.bitLocation(bits)

  def test_decode(self) -> None:
    """Bytes of each form into text, as C++ takes Qt's result."""
    from cutienator.QtCore import QByteArray, QByteArrayView
    from cutienator.QtCore import QStringConverter, QStringDecoder
    decoder = QStringDecoder(QStringConverter.Encoding.Utf8)
    whole = 'h\u00e9\u20ac\U0001d11e'
    self.assertEqual(decoder.decode(whole.encode()), whole)
    self.assertEqual(decoder.decode(QByteArray(whole.encode())), whole)
    view = QByteArrayView.fromArray(whole.encode())
    self.assertEqual(decoder.decode(view), whole)
    self.assertEqual(decoder.decode(b''), '')
    self.assertEqual(decoder.decode(QByteArray()), '')
    self.assertEqual(decoder.decode(b'a\x00b'), 'a\x00b')
    #  The decoder keeps a letter cut short for the next call, as in C++.
    self.assertEqual(decoder.decode(b'a\xe2\x82'), 'a')
    self.assertEqual(decoder.decode(b'\xacb'), '\u20acb')
    utf16 = QStringDecoder(QStringConverter.Encoding.Utf16LE)
    self.assertEqual(utf16.decode('h\u00e9'.encode('utf-16-le')), 'h\u00e9')
    latin1 = QStringDecoder(QStringConverter.Encoding.Latin1)
    self.assertEqual(latin1.decode(b'\xe9t\xe9'), '\u00e9t\u00e9')
    #  A decoder of no encoding gives no text, as Qt has it.
    unknown = QStringDecoder('no-such-encoding')
    self.assertFalse(unknown.isValid())
    self.assertEqual(unknown.decode(b'abc'), '')
    with self.assertRaises(TypeError):
      decoder.decode('abc')
    for wrong in (5, None, 2.5, [97]):
      with self.assertRaises(DispatchException):
        decoder.decode(wrong)
    with self.assertRaises(DispatchException):
      decoder.decode()

  def test_encode(self) -> None:
    """Text into bytes, as C++ takes Qt's result."""
    from cutienator.QtCore import QByteArray, QStringConverter
    from cutienator.QtCore import QStringDecoder, QStringEncoder
    encoder = QStringEncoder(QStringConverter.Encoding.Utf8)
    whole = 'h\u00e9\u20ac\U0001d11e'
    made = encoder.encode(whole)
    self.assertIsInstance(made, QByteArray)
    self.assertEqual(bytes(made), whole.encode())
    self.assertEqual(bytes(encoder.encode('')), b'')
    self.assertEqual(bytes(encoder.encode('a\x00b')), b'a\x00b')
    latin1 = QStringEncoder(QStringConverter.Encoding.Latin1)
    self.assertEqual(bytes(latin1.encode('\u00e9t\u00e9')), b'\xe9t\xe9')
    utf16 = QStringEncoder(QStringConverter.Encoding.Utf16LE)
    self.assertEqual(bytes(utf16.encode('a')), b'a\x00')
    decoder = QStringDecoder(QStringConverter.Encoding.Utf8)
    self.assertEqual(decoder.decode(encoder.encode(whole)), whole)
    for wrong in (b'abc', bytearray(b'abc')):
      with self.assertRaises(TypeError):
        encoder.encode(wrong)
    for wrong in (5, None, 2.5):
      with self.assertRaises(DispatchException):
        encoder.encode(wrong)
    with self.assertRaises(DispatchException):
      encoder.encode()
